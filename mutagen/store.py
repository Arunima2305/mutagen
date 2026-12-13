"""Run store: SQLite tables for runs, mutants, generated tests, verdicts and LLM usage.

Every number in reports and in the evaluation table is a query over this store.
"""

from __future__ import annotations

import json
import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY,
    eval_id TEXT,
    created TEXT,
    target TEXT,
    repo TEXT,
    module TEXT,
    suite TEXT,            -- existing | single_shot | coverage | mutagen
    provider TEXT,
    model TEXT,
    params TEXT,           -- JSON
    status TEXT,           -- running | done | error
    error TEXT,
    total_mutants INTEGER,
    killed_before INTEGER,
    killed_after INTEGER,
    possibly_equivalent INTEGER,
    statements INTEGER,
    covered_before INTEGER,
    covered_after INTEGER,
    excluded_tests TEXT,   -- JSON: existing tests failing on the original code
    rounds INTEGER,
    stop_reason TEXT,
    output_file TEXT,
    wall_time REAL
);
CREATE TABLE IF NOT EXISTS mutants (
    run_id INTEGER,
    mutant_id TEXT,
    line INTEGER,
    col INTEGER,
    operator TEXT,
    original TEXT,
    mutated TEXT,
    status_before TEXT,    -- killed | timeout | survived | no_coverage
    status_after TEXT,
    killed_by TEXT,
    tries INTEGER DEFAULT 0,
    possibly_equivalent INTEGER DEFAULT 0,
    PRIMARY KEY (run_id, mutant_id)
);
CREATE TABLE IF NOT EXISTS tests (
    id INTEGER PRIMARY KEY,
    run_id INTEGER,
    round INTEGER,
    origin TEXT,           -- initial | target | coverage | repair | single_shot
    name TEXT,
    code TEXT,
    verdict TEXT,          -- accepted | build | fail | flaky | useless | redundant
    detail TEXT,
    killed TEXT,           -- JSON list of mutant ids
    covered_lines TEXT,    -- JSON list of module lines
    repaired INTEGER DEFAULT 0,   -- this row is the result of a repair
    superseded INTEGER DEFAULT 0  -- a repaired version of this test was recorded after it
);
CREATE TABLE IF NOT EXISTS llm_calls (
    id INTEGER PRIMARY KEY,
    run_id INTEGER,
    round INTEGER,
    kind TEXT,
    provider TEXT,
    model TEXT,
    prompt_hash TEXT,
    cached INTEGER,
    prompt_tokens INTEGER,
    completion_tokens INTEGER,
    latency REAL,
    error TEXT
);
"""


class Store:
    def __init__(self, path: Path | str = ".mutagen/runs.sqlite"):
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)
        self._migrate()
        self.lock = threading.Lock()

    def _migrate(self) -> None:
        """Add columns introduced after a store was created."""
        cols = {r["name"] for r in self.db.execute("PRAGMA table_info(tests)")}
        if "superseded" not in cols:
            self.db.execute("ALTER TABLE tests ADD COLUMN superseded INTEGER DEFAULT 0")
            self.db.commit()

    def _exec(self, sql: str, args=()) -> sqlite3.Cursor:
        with self.lock:
            cur = self.db.execute(sql, args)
            self.db.commit()
            return cur

    def query(self, sql: str, args=()) -> list[sqlite3.Row]:
        with self.lock:
            return list(self.db.execute(sql, args))

    # -- runs ----------------------------------------------------------------
    def start_run(self, target, suite: str, provider: str = "", model: str = "", params: dict | None = None,
                  eval_id: str = "") -> int:
        cur = self._exec(
            "INSERT INTO runs (eval_id, created, target, repo, module, suite, provider, model, params, status)"
            " VALUES (?,?,?,?,?,?,?,?,?, 'running')",
            (eval_id, datetime.now(timezone.utc).isoformat(timespec="seconds"), target.name, str(target.repo),
             target.module, suite, provider, model, json.dumps(params or {})),
        )
        return int(cur.lastrowid)

    def update_run(self, run_id: int, **fields) -> None:
        if not fields:
            return
        for k, v in list(fields.items()):
            if isinstance(v, (list, dict, set)):
                fields[k] = json.dumps(sorted(v) if isinstance(v, set) else v)
        cols = ", ".join(f"{k} = ?" for k in fields)
        self._exec(f"UPDATE runs SET {cols} WHERE id = ?", (*fields.values(), run_id))

    # -- mutants -------------------------------------------------------------
    def record_mutants(self, run_id: int, mutants, outcomes) -> None:
        with self.lock:
            self.db.executemany(
                "INSERT OR REPLACE INTO mutants (run_id, mutant_id, line, col, operator, original, mutated,"
                " status_before, status_after, killed_by) VALUES (?,?,?,?,?,?,?,?,?,?)",
                [(run_id, m.id, m.line, m.col, m.operator, m.original, m.mutated, outcomes[m.id].status,
                  outcomes[m.id].status, outcomes[m.id].killed_by) for m in mutants],
            )
            self.db.commit()

    def mutant_killed(self, run_id: int, mutant_id: str, by: str) -> None:
        self._exec("UPDATE mutants SET status_after = 'killed', killed_by = ? WHERE run_id = ? AND mutant_id = ?",
                   (by, run_id, mutant_id))

    def mutant_status(self, run_id: int, mutant_id: str, status: str, by: str = "") -> None:
        self._exec("UPDATE mutants SET status_after = ?, killed_by = ? WHERE run_id = ? AND mutant_id = ?",
                   (status, by, run_id, mutant_id))

    def mutant_tries(self, run_id: int, tries: dict[str, int], possibly_equivalent: set[str]) -> None:
        with self.lock:
            self.db.executemany(
                "UPDATE mutants SET tries = ?, possibly_equivalent = ? WHERE run_id = ? AND mutant_id = ?",
                [(n, int(mid in possibly_equivalent), run_id, mid) for mid, n in tries.items()],
            )
            self.db.commit()

    # -- tests and LLM calls -------------------------------------------------
    def record_test(self, run_id: int, round_: int, cand, verdict, repaired: bool = False) -> int:
        cur = self._exec(
            "INSERT INTO tests (run_id, round, origin, name, code, verdict, detail, killed, covered_lines, repaired)"
            " VALUES (?,?,?,?,?,?,?,?,?,?)",
            (run_id, round_, cand.origin, cand.name, cand.code, verdict.reason, verdict.detail[:4000],
             json.dumps(sorted(verdict.killed)), json.dumps(sorted(verdict.covered_lines)), int(repaired)),
        )
        return int(cur.lastrowid)

    def supersede_test(self, test_id: int) -> None:
        self._exec("UPDATE tests SET superseded = 1 WHERE id = ?", (test_id,))

    def record_call(self, run_id: int, round_: int, kind: str, provider: str, model: str, reply, error: str) -> None:
        self._exec(
            "INSERT INTO llm_calls (run_id, round, kind, provider, model, prompt_hash, cached, prompt_tokens,"
            " completion_tokens, latency, error) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (run_id, round_, kind, provider, model, getattr(reply, "prompt_hash", ""),
             int(getattr(reply, "cached", False)), getattr(reply, "prompt_tokens", 0),
             getattr(reply, "completion_tokens", 0), getattr(reply, "latency", 0.0), error),
        )

    def tokens(self, run_id: int) -> int:
        row = self.query("SELECT COALESCE(SUM(prompt_tokens + completion_tokens), 0) AS t FROM llm_calls"
                         " WHERE run_id = ?", (run_id,))
        return int(row[0]["t"])
