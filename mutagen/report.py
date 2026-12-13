"""Markdown reports, built only from the run store."""

from __future__ import annotations

import json
from collections import Counter

from mutagen.store import Store

SUITE_LABEL = {
    "existing": "Existing",
    "single_shot": "Single-shot LLM",
    "coverage": "Coverage-guided",
    "mutagen": "MutaGen",
}
SUITE_ORDER = ["existing", "single_shot", "coverage", "mutagen"]
REJECT_ORDER = ["build", "fail", "flaky", "useless", "redundant"]


def _pct(a, b) -> str:
    return f"{100 * a / b:.1f}%" if b else "–"


def run_report(store: Store, run_id: int) -> str:
    run = store.query("SELECT * FROM runs WHERE id = ?", (run_id,))[0]
    tests = store.query("SELECT * FROM tests WHERE run_id = ? ORDER BY id", (run_id,))
    calls = store.query("SELECT * FROM llm_calls WHERE run_id = ?", (run_id,))
    survivors = store.query(
        "SELECT * FROM mutants WHERE run_id = ? AND status_after IN ('survived', 'no_coverage') ORDER BY line, col",
        (run_id,))
    total = run["total_mutants"] or 0
    out = [f"# MutaGen report: {run['target']} `{run['module']}`", ""]
    out.append(f"- Suite: **{SUITE_LABEL.get(run['suite'], run['suite'])}**"
               + (f" · model `{run['model']}` ({run['provider']})" if run["model"] else ""))
    out.append(f"- Mutants: {total} · Rounds: {run['rounds'] or 0} · Stop: {run['stop_reason'] or '–'}")
    out.append(f"- Wall time: {run['wall_time'] or 0:.0f} s")
    excluded = json.loads(run["excluded_tests"] or "[]")
    if excluded:
        out.append(f"- Existing tests excluded because they fail on the original code: {len(excluded)}"
                   f" (`{'`, `'.join(excluded[:5])}`{' ...' if len(excluded) > 5 else ''})")
    out += ["", "## Score", "", "| | Before | After |", "|---|---|---|",
            f"| Mutation score | {_pct(run['killed_before'], total)} ({run['killed_before']}/{total}) |"
            f" {_pct(run['killed_after'], total)} ({run['killed_after']}/{total}) |",
            f"| Line coverage | {_pct(run['covered_before'], run['statements'])} |"
            f" {_pct(run['covered_after'], run['statements'])} |"]
    if run["possibly_equivalent"]:
        out.append(f"\n{run['possibly_equivalent']} surviving mutants were targeted "
                   f"the maximum number of times and are reported as possibly equivalent (not proven).")
    if calls:
        p = sum(c["prompt_tokens"] for c in calls)
        c_ = sum(c["completion_tokens"] for c in calls)
        cached = sum(c["cached"] for c in calls)
        errors = sum(1 for c in calls if c["error"])
        out += ["", "## LLM usage", "",
                f"{len(calls)} calls ({cached} from cache, {errors} errors) · {p} prompt + {c_} completion tokens"]
    verdicts = Counter(t["verdict"] for t in tests if not t["superseded"])
    if tests:
        out += ["", "## Generated tests", "",
                "| Verdict | Count |", "|---|---|"] + [f"| {v} | {verdicts[v]} |" for v in ["accepted", *REJECT_ORDER]
                                                         if verdicts[v]]
        acc = [t for t in tests if t["verdict"] == "accepted"]
        if acc:
            out += ["", "### Accepted", ""]
            for t in acc:
                killed = json.loads(t["killed"] or "[]")
                out.append(f"- `{t['name']}` (round {t['round']}, {t['origin']}"
                           f"{', repaired' if t['repaired'] else ''}): kills {len(killed)} mutant(s)")
        rej = [t for t in tests if t["verdict"] != "accepted"]  # incl. pre-repair attempts
        if rej:
            out += ["", "### Rejected", "", "| Test | Round | Reason | Detail |", "|---|---|---|---|"]
            for t in rej:
                detail = " ".join((t["detail"] or "").split())[:160].replace("|", "\\|")
                note = " (repaired next)" if t["superseded"] else ""
                out.append(f"| `{t['name']}` | {t['round']} | {t['verdict']}{note} | {detail} |")
    if survivors:
        out += ["", f"## Surviving mutants ({len(survivors)})", "", "| Line | Operator | Original | Mutated | Note |",
                "|---|---|---|---|---|"]
        for m in survivors[:200]:
            o = " ".join(m["original"].split())[:70].replace("|", "\\|")
            n = " ".join(m["mutated"].split())[:70].replace("|", "\\|")
            note = "possibly equivalent" if m["possibly_equivalent"] else (
                "not executed by any test" if m["status_after"] == "no_coverage" else "")
            out.append(f"| {m['line']} | {m['operator']} | `{o}` | `{n}` | {note} |")
    return "\n".join(out) + "\n"


def eval_table(store: Store, eval_id: str) -> str:
    """The evaluation table from the design doc, one row per (module, suite)."""
    runs = store.query("SELECT * FROM runs WHERE eval_id = ? AND status = 'done' ORDER BY target, id", (eval_id,))
    latest = {}
    for r in runs:
        latest[(r["target"], r["suite"])] = r
    targets = sorted({k[0] for k in latest})
    head = ("| Library | Suite | Mutation score | Line coverage | Tests generated | Tests accepted |"
            " Rejected: build / fail / flaky / useless / redundant | LLM tokens | Wall time |")
    out = [head, "|" + "---|" * 9]
    for t in targets:
        for suite in SUITE_ORDER:
            r = latest.get((t, suite))
            if r is None:
                continue
            total = r["total_mutants"]
            score = _pct(r["killed_after"], total)
            cov = _pct(r["covered_after"], r["statements"])
            if suite == "existing":
                out.append(f"| {t} | {SUITE_LABEL[suite]} | {score} | {cov} | – | – | – | – | {r['wall_time']:.0f} s |")
                continue
            # Final verdict per generated test: a repaired test's pre-repair row is superseded.
            vs = Counter(x["verdict"] for x in store.query(
                "SELECT verdict FROM tests WHERE run_id = ? AND name != '<generation>' AND superseded = 0",
                (r["id"],)))
            generated = sum(vs.values())
            rejected = " / ".join(str(vs.get(k, 0)) for k in REJECT_ORDER)
            if suite == "single_shot":
                rejected = f"{vs.get('build', 0)} / {vs.get('fail', 0)} / – / – / –"
            out.append(f"| {t} | {SUITE_LABEL[suite]} | {score} | {cov} | {generated} | {vs.get('accepted', 0)} |"
                       f" {rejected} | {store.tokens(r['id'])} | {r['wall_time']:.0f} s |")
    return "\n".join(out) + "\n"
