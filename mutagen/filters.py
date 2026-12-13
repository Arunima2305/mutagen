"""Acceptance filters, applied in order; the first failure discards the test.

1. builds         imports and collects without error
2. passes         passes on the original, unmutated code
3. stable         passes N out of N runs (default 5), with shuffled test order
4. useful         kills at least one mutant the current suite misses
5. not redundant  kills a mutant no already-accepted test kills
"""

from __future__ import annotations

from dataclasses import dataclass, field

from mutagen.mutation import Mutant
from mutagen.session import MutationSession

_BUILD_ERRORS = "ImportError: cannot import name"

REASONS = ("accepted", "build", "fail", "flaky", "useless", "redundant")


@dataclass
class Verdict:
    reason: str
    detail: str = ""
    killed: set[str] = field(default_factory=set)  # target mutants this test kills
    covered_lines: set[int] = field(default_factory=set)  # module lines it executes
    duration: float = 0.0

    @property
    def accepted(self) -> bool:
        return self.reason == "accepted"

    @property
    def retryable(self) -> bool:
        """Broken or failing tests get one repair attempt."""
        return self.reason in ("build", "fail")


class Filters:
    def __init__(self, session: MutationSession, stable_runs: int = 5, test_timeout: float = 60.0):
        self.session = session
        self.stable_runs = stable_runs
        self.test_timeout = test_timeout
        self.rel = session.target.candidate_test_path

    def check(
        self,
        code: str,
        survived: list[Mutant],
        killed_by_accepted: dict[str, str] | None = None,
        all_mutants: list[Mutant] | None = None,
        require_useful: bool = True,
    ) -> Verdict:
        killed_by_accepted = killed_by_accepted or {}
        ws = self.session.main
        ws.write(self.rel, code)
        try:
            # 1 + 2: builds and passes (this run also records coverage)
            res, cov = ws.pytest([self.rel], self.test_timeout, coverage=True)
            if res.timed_out:
                return Verdict("fail", f"timed out after {self.test_timeout:.0f}s on the original code")
            errors = [c for c in res.cases if c.outcome == "error"]
            if res.collection_error or errors or res.returncode in (2, 3, 4, 5) or not res.cases:
                return Verdict("build", res.first_error() if (errors or res.failed) else res.output_tail[-3000:])
            if any(_BUILD_ERRORS in c.message or c.message.startswith(("ImportError", "ModuleNotFoundError"))
                   for c in res.failed):
                return Verdict("build", res.first_error())  # hallucinated import inside a test body
            if res.failed:
                return Verdict("fail", res.first_error())
            if not res.passed:
                return Verdict("useless", "every test was skipped")
            covered = _candidate_lines(cov)
            # 3: stable
            durations = []
            for seed in range(1, self.stable_runs):
                again, _ = ws.pytest([self.rel], self.test_timeout, shuffle=seed)
                durations.append(again.duration)
                if not again.all_passed:
                    return Verdict("flaky", f"run {seed + 1}/{self.stable_runs} failed: {again.first_error()}",
                                   covered_lines=covered)
        finally:
            ws.remove(self.rel)
        duration = min(durations) if durations else res.duration
        if not require_useful:
            return Verdict("accepted", "", covered_lines=covered, duration=duration)

        # 4: useful -- run against the surviving mutants whose statement it executes
        timeout = max(10.0, 3 * duration)
        relevant = [m for m in survived if _touches(m, cov)]
        outcomes = self.session.run_file_on_mutants(self.rel, code, relevant, timeout)
        killed = {mid for mid, o in outcomes.items() if o.killed}
        if killed:
            return Verdict("accepted", f"kills {len(killed)} surviving mutant(s)", killed, covered, duration)

        # 5: redundant or useless -- does it only re-kill what accepted tests already kill?
        by_id = {m.id: m for m in (all_mutants or [])}
        already = [by_id[mid] for mid in killed_by_accepted if mid in by_id and _touches(by_id[mid], cov)]
        re_killed = self.session.run_file_on_mutants(self.rel, code, already, timeout)
        dup = {mid for mid, o in re_killed.items() if o.killed}
        if dup:
            owners = sorted({killed_by_accepted[mid] for mid in dup})
            return Verdict("redundant", f"only kills mutants already killed by {', '.join(owners)}",
                           dup, covered, duration)
        return Verdict("useless", f"kills none of the {len(relevant)} surviving mutants it executes",
                       set(), covered, duration)


def _candidate_lines(cov: dict | None) -> set[int]:
    if not cov:
        return set()
    return {int(ln) for ln, ctxs in cov.get("lines", {}).items() if any(c for c in ctxs)}


def _touches(m: Mutant, cov: dict | None) -> bool:
    """Does the candidate execute the mutated statement (or is it import-time code)?"""
    if not cov:
        return True
    lines = cov.get("lines", {})
    for ln in range(m.stmt_line or m.line, m.end_line + 1):
        ctxs = lines.get(str(ln))
        if ctxs:  # executed inside a test, or at import time ("") which every test observes
            return True
    return False
