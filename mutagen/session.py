"""Mutation session: workspaces, baseline coverage map and mutant execution."""

from __future__ import annotations

import queue
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from mutagen.config import Target
from mutagen.mutation import Mutant, generate_mutants
from mutagen.sandbox import PytestResult, Runner
from mutagen.workspace import Workspace

KILLED_STATUSES = ("killed", "timeout")


class BaselineError(RuntimeError):
    pass


@dataclass
class CoverageMap:
    """line -> node ids of tests that executed it ("" = import/collection time)."""

    lines: dict[int, set[str]]
    statements: list[int]

    @classmethod
    def from_json(cls, data: dict) -> "CoverageMap":
        return cls({int(k): set(v) for k, v in data.get("lines", {}).items()}, list(data.get("statements", [])))

    def tests_for(self, mutant: Mutant) -> set[str] | None:
        """Tests that execute the mutated statement.

        Returns ``None`` when the statement runs at import time (module-level
        code, default arguments, class bodies): then every test may observe it.
        """
        ctxs: set[str] = set()
        for line in range(mutant.stmt_line or mutant.line, mutant.end_line + 1):
            ctxs |= self.lines.get(line, set())
        if "" in ctxs:
            return None
        return ctxs

    def covered_lines(self) -> set[int]:
        """Statement lines executed by the suite (import-time lines count)."""
        stmts = set(self.statements)
        return {ln for ln, ctx in self.lines.items() if ctx and ln in stmts}

    def test_lines(self) -> set[int]:
        """Lines executed inside a test (not only at import time)."""
        return {ln for ln, ctx in self.lines.items() if ctx - {""}}


@dataclass
class MutantOutcome:
    mutant_id: str
    status: str  # killed | timeout | survived | no_coverage
    killed_by: str = ""
    duration: float = 0.0

    @property
    def killed(self) -> bool:
        return self.status in KILLED_STATUSES


@dataclass
class Baseline:
    result: PytestResult
    coverage: CoverageMap
    excluded: list[str] = field(default_factory=list)  # tests failing on the original code
    wall: float = 0.0


class MutationSession:
    """Owns ``workers`` workspaces (one per parallel worker) for one target."""

    def __init__(self, target: Target, runner: Runner, workers: int = 4, max_mutants: int | None = 200,
                 seed: int = 0, operators=None, base_dir: Path | None = None):
        self.target = target
        self.runner = runner
        self.workers = max(1, workers)
        self.max_mutants = max_mutants
        self.seed = seed
        self.operators = operators
        self.base_dir = base_dir
        self.workspaces: list[Workspace] = []
        self._pool: queue.Queue[Workspace] = queue.Queue()
        self.baseline: Baseline | None = None
        self.mutants: list[Mutant] = []
        self.suite_timeout = 10.0
        self._suite_outcomes: dict[str, MutantOutcome] | None = None

    # -- lifecycle -------------------------------------------------------
    def __enter__(self) -> "MutationSession":
        self.open()
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    def open(self) -> None:
        for _ in range(self.workers):
            ws = Workspace(self.target, self.runner, self.base_dir)
            self.workspaces.append(ws)
            self._pool.put(ws)
        self.mutants = generate_mutants(
            self.workspaces[0].original_source, self.target.module, self.operators, self.max_mutants, self.seed
        )

    def close(self) -> None:
        for ws in self.workspaces:
            ws.cleanup()
        self.workspaces.clear()

    @property
    def main(self) -> Workspace:
        return self.workspaces[0]

    # -- baseline ----------------------------------------------------------
    def suite_args(self) -> list[str]:
        return [*self.target.suite, *self.target.pytest_args]

    def run_baseline(self, timeout: float = 600) -> Baseline:
        """Run the existing suite once with the per-test coverage map.

        Tests that fail on the original code are excluded from the suite (and
        reported), because a red test would 'kill' every mutant.
        """
        result, cov = self.main.pytest(self.suite_args(), timeout, coverage=True)
        if result.timed_out:
            raise BaselineError("existing suite timed out on the original code")
        excluded = sorted({case_to_nodeid(c.name, self.main.root) for c in result.failed})
        if result.collection_error or (result.returncode not in (0, 1) and not result.passed):
            raise BaselineError(f"existing suite does not run: {result.first_error()}")
        if excluded:
            result, cov = self.main.pytest(self.suite_args(), timeout, coverage=True, exclude=excluded)
        if cov is None or not cov.get("statements"):
            raise BaselineError("no coverage data for the module; is it importable from the workspace?")
        cmap = CoverageMap.from_json(cov)
        if not cmap.lines:
            raise BaselineError(
                "the suite never executed the module copy. Is the library installed in site-packages "
                "(it would shadow the mutated copy)? Check --import-root."
            )
        # A plain run (no coverage tracer) gives the timing used for mutant timeouts.
        plain, _ = self.main.pytest(self.suite_args(), timeout, exclude=excluded)
        self.suite_timeout = max(10.0, 3 * plain.duration)
        self.baseline = Baseline(result, cmap, excluded, plain.duration)
        return self.baseline

    # -- mutant execution --------------------------------------------------
    def _map(self, fn, items):
        def job(item):
            ws = self._pool.get()
            try:
                return fn(ws, item)
            finally:
                ws.restore()
                self._pool.put(ws)

        with ThreadPoolExecutor(max_workers=self.workers) as ex:
            return list(ex.map(job, items))

    def run_suite_on_mutants(self, mutants: list[Mutant] | None = None) -> dict[str, MutantOutcome]:
        """Mutant score of the existing suite: only tests covering the mutated line run."""
        assert self.baseline is not None, "run_baseline() first"
        if mutants is None:
            if self._suite_outcomes is None:  # all suites of an evaluation share this result
                self._suite_outcomes = self.run_suite_on_mutants(self.mutants)
            return dict(self._suite_outcomes)
        cmap, excluded = self.baseline.coverage, self.baseline.excluded

        def one(ws: Workspace, m: Mutant) -> MutantOutcome:
            tests = cmap.tests_for(m)
            if tests is not None:
                tests -= set(excluded)
                if not tests:
                    return MutantOutcome(m.id, "no_coverage")
            ws.apply(m)
            if tests is None:
                args, select = self.suite_args(), None
            else:
                files = sorted({t.split("::")[0] for t in tests})
                args, select = [*files, *self.target.pytest_args], sorted(tests)
            res, _ = ws.pytest(["-x", *args], self.suite_timeout, select=select, exclude=excluded)
            return _outcome(m, res)

        return {o.mutant_id: o for o in self._map(one, mutants)}

    def run_file_on_mutants(self, rel_path: str, code: str, mutants: list[Mutant], timeout: float) -> dict[str, MutantOutcome]:
        """Run one test file (a candidate, or the accepted tests) against each mutant."""
        if not mutants:
            return {}
        for ws in self.workspaces:
            ws.write(rel_path, code)
        try:
            def one(ws: Workspace, m: Mutant) -> MutantOutcome:
                ws.apply(m)
                res, _ = ws.pytest(["-x", rel_path], timeout)
                return _outcome(m, res)

            return {o.mutant_id: o for o in self._map(one, mutants)}
        finally:
            for ws in self.workspaces:
                ws.remove(rel_path)


def _outcome(m: Mutant, res: PytestResult) -> MutantOutcome:
    if res.timed_out:
        return MutantOutcome(m.id, "timeout", "timeout", res.duration)
    if res.failed:
        return MutantOutcome(m.id, "killed", res.failed[0].name, res.duration)
    if res.returncode == 0 or res.returncode == 5:
        return MutantOutcome(m.id, "survived", "", res.duration)
    # pytest crashed or could not import the mutated module: the mutant is detected.
    return MutantOutcome(m.id, "killed", f"pytest exit {res.returncode}", res.duration)


def case_to_nodeid(name: str, root: Path) -> str:
    """Convert a JUnit "<classname>::<name>" into a pytest node id.

    JUnit classnames are dotted ("tests.test_x.TestA"); node ids are paths
    ("tests/test_x.py::TestA::test_b"). The longest dotted prefix that is an
    existing file under ``root`` is the path part.
    """
    classname, _, test = name.partition("::")
    parts = classname.split(".")
    for i in range(len(parts), 0, -1):
        path = "/".join(parts[:i]) + ".py"
        if (Path(root) / path).is_file():
            return "::".join([path, *parts[i:], test])
    return name


def score(outcomes: dict[str, MutantOutcome]) -> tuple[int, int]:
    killed = sum(1 for o in outcomes.values() if o.killed)
    return killed, len(outcomes)


def timed(fn, *a, **kw):
    start = time.perf_counter()
    out = fn(*a, **kw)
    return out, time.perf_counter() - start
