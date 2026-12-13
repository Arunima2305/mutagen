"""Loop controller: generate -> verify -> feed back, until a stopping rule fires.

Also holds the other suites of the evaluation, which share the same session
and therefore exactly the same mutants:

* ``score_existing``  the library's own tests
* ``single_shot``     one prompt, no feedback, every test that runs is kept
* ``improve``         the loop, with mutation feedback (MutaGen) or
                      uncovered-line feedback (coverage-guided ablation)
"""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field

from mutagen.assemble import assemble
from mutagen.context import build_context
from mutagen.filters import Filters, Verdict
from mutagen.generator import Candidate, Generator, split_into_tests
from mutagen.mutation import Mutant
from mutagen.session import MutantOutcome, MutationSession
from mutagen.store import Store

log = logging.getLogger("mutagen")


@dataclass
class LoopConfig:
    max_rounds: int = 5
    max_tries_per_mutant: int = 3
    max_targets: int = 10
    stall_rounds: int = 2
    stable_runs: int = 5
    context_budget: int = 12000
    token_budget: int = 400_000  # per module
    max_repairs_per_round: int = 5
    feedback: str = "mutation"  # mutation | coverage


@dataclass
class RunResult:
    run_id: int
    suite: str
    total: int
    killed_before: int
    killed_after: int
    accepted: list[Candidate] = field(default_factory=list)
    survivors: list[Mutant] = field(default_factory=list)
    possibly_equivalent: list[Mutant] = field(default_factory=list)
    final_code: str = ""
    stop_reason: str = ""
    statements: int = 0
    covered_before: int = 0
    covered_after: int = 0

    @property
    def score_before(self) -> float:
        return self.killed_before / self.total if self.total else 0.0

    @property
    def score_after(self) -> float:
        return self.killed_after / self.total if self.total else 0.0


def score_existing(session: MutationSession, store: Store, run_id: int) -> tuple[dict[str, MutantOutcome], RunResult]:
    """Baseline mutation score of the existing suite (session.run_baseline() must have run)."""
    start = time.perf_counter()
    outcomes = session.run_suite_on_mutants()
    store.record_mutants(run_id, session.mutants, outcomes)
    killed = sum(o.killed for o in outcomes.values())
    cmap = session.baseline.coverage
    covered = len(cmap.covered_lines())
    res = RunResult(run_id, "existing", len(outcomes), killed, killed,
                    survivors=[m for m in session.mutants if not outcomes[m.id].killed],
                    statements=len(cmap.statements), covered_before=covered, covered_after=covered)
    store.update_run(run_id, total_mutants=res.total, killed_before=killed, killed_after=killed,
                     statements=res.statements, covered_before=covered, covered_after=covered,
                     excluded_tests=session.baseline.excluded, status="done",
                     wall_time=time.perf_counter() - start)
    return outcomes, res


def _finish(session: MutationSession, store: Store, res: RunResult, survived_at_start: list[Mutant],
            accepted: list[Candidate], covered_lines: set[int]) -> RunResult:
    """Assemble the accepted tests into one file and measure it for real.

    The file runs once on the original code, then against every mutant that
    survived the existing suite; ``killed_after`` comes from these runs.
    """
    res.accepted = accepted
    stmts = set(session.baseline.coverage.statements)
    res.covered_after = len((set(session.baseline.coverage.covered_lines()) | covered_lines) & stmts)
    if not accepted:
        res.killed_after = res.killed_before
        res.survivors = list(survived_at_start)
        return res
    code = assemble([c.code for c in accepted])
    res.final_code = code
    rel = session.target.output_test_path.replace(".py", "_verify.py")
    ws = session.main
    ws.write(rel, code)
    check, _ = ws.pytest([rel], 120)
    ws.remove(rel)
    if not check.all_passed:
        res.stop_reason += f"; assembled file fails on original code: {check.first_error(500)}"
        log.warning("assembled test file does not pass on the original code")
    timeout = max(10.0, 3 * check.duration)
    outcomes = session.run_file_on_mutants(rel, code, survived_at_start, timeout) if check.all_passed else {}
    killed_now = {mid for mid, o in outcomes.items() if o.killed}
    for m in survived_at_start:
        if m.id in killed_now:
            store.mutant_status(res.run_id, m.id, outcomes[m.id].status, outcomes[m.id].killed_by)
        else:
            store.mutant_status(res.run_id, m.id, "survived", "")
    res.killed_after = res.killed_before + len(killed_now)
    res.survivors = [m for m in survived_at_start if m.id not in killed_now]
    return res


def improve(session: MutationSession, generator: Generator, store: Store, run_id: int,
            cfg: LoopConfig | None = None) -> RunResult:
    cfg = cfg or LoopConfig()
    start = time.perf_counter()
    outcomes, base = score_existing(session, store, run_id)
    store.update_run(run_id, status="running")
    target, source = session.target, session.main.original_source
    source_lines = source.splitlines()
    filters = Filters(session, stable_runs=cfg.stable_runs)
    all_mutants = session.mutants
    survived = [m for m in all_mutants if not outcomes[m.id].killed]
    survived_at_start = list(survived)
    tries = {m.id: 0 for m in survived}
    covered: set[int] = set(session.baseline.coverage.covered_lines())
    line_tries: dict[int, int] = {}
    accepted: list[Candidate] = []
    accepted_lines: set[int] = set()
    killed_by_accepted: dict[str, str] = {}
    history: list[int] = []
    stop_reason = f"reached {cfg.max_rounds} rounds"
    round_ = 0
    completed = 0  # rounds that actually called the LLM
    generator.round = 0

    for round_ in range(1, cfg.max_rounds + 1):
        generator.round = round_
        if store.tokens(run_id) >= cfg.token_budget:
            stop_reason = f"token budget of {cfg.token_budget} reached"
            break
        extra = [c.code for c in accepted]
        if cfg.feedback == "mutation":
            targets = [m for m in survived if tries[m.id] < cfg.max_tries_per_mutant][: cfg.max_targets]
            if not targets:
                stop_reason = "no surviving mutant left to target"
                break
            ctx = build_context(target, source, extra, mutants=targets, budget=cfg.context_budget,
                                max_targets=cfg.max_targets)
            mode = "target"
        else:
            stmts = session.baseline.coverage.statements
            lines = [ln for ln in stmts if ln not in covered and line_tries.get(ln, 0) < cfg.max_tries_per_mutant]
            lines = lines[: cfg.max_targets]
            if not lines:
                stop_reason = "no uncovered line left to target"
                break
            ctx = build_context(target, source, extra, lines=[(ln, source_lines[ln - 1]) for ln in lines],
                                budget=cfg.context_budget, max_targets=cfg.max_targets)
            mode = "coverage"

        code, raw = generator.generate(ctx, mode)
        if code is None and raw:
            code = generator.repair(ctx, raw[:6000], "The reply did not contain a Python code block that parses.")
        candidates = split_into_tests(code, mode) if code else []
        if not candidates:
            store.record_test(run_id, round_, Candidate("<generation>", code or raw[:4000], mode),
                              Verdict("build", "no parseable test functions in the reply"))
        round_accepted, repairs = 0, 0
        for cand in candidates:
            verdict = filters.check(cand.code, survived, killed_by_accepted, all_mutants)
            repaired = False
            if verdict.retryable and repairs < cfg.max_repairs_per_round:
                repairs += 1
                first_id = store.record_test(run_id, round_, cand, verdict)
                fixed = generator.repair(ctx, cand.code, verdict.detail)
                fixed_cands = split_into_tests(fixed, "repair") if fixed else []
                if not fixed_cands:
                    continue
                store.supersede_test(first_id)
                cand = Candidate(cand.name, fixed, "repair")
                verdict = filters.check(cand.code, survived, killed_by_accepted, all_mutants)
                repaired = True
            store.record_test(run_id, round_, cand, verdict, repaired)
            if verdict.accepted:
                accepted.append(cand)
                accepted_lines |= verdict.covered_lines
                covered |= verdict.covered_lines
                round_accepted += 1
                for mid in verdict.killed:
                    killed_by_accepted[mid] = cand.name
                survived = [m for m in survived if m.id not in verdict.killed]
            log.info("round %d %s: %s %s", round_, cand.name, verdict.reason, verdict.detail[:120])

        if cfg.feedback == "mutation":
            for m in targets:
                tries[m.id] += 1
        else:
            for ln in lines:
                line_tries[ln] = line_tries.get(ln, 0) + 1
        history.append(round_accepted)
        completed = round_
        if len(history) >= cfg.stall_rounds and sum(history[-cfg.stall_rounds:]) == 0:
            stop_reason = f"no new mutant killed in {cfg.stall_rounds} rounds"
            break

    possibly_eq = [m for m in survived if tries.get(m.id, 0) >= cfg.max_tries_per_mutant]
    store.mutant_tries(run_id, tries, {m.id for m in possibly_eq})
    res = RunResult(run_id, "mutagen" if cfg.feedback == "mutation" else "coverage", base.total,
                    base.killed_before, base.killed_before, possibly_equivalent=possibly_eq,
                    stop_reason=stop_reason, statements=base.statements, covered_before=base.covered_before)
    res = _finish(session, store, res, survived_at_start, accepted, accepted_lines)
    store.update_run(run_id, killed_after=res.killed_after, covered_after=res.covered_after, rounds=completed,
                     possibly_equivalent=len(possibly_eq), stop_reason=res.stop_reason, status="done",
                     wall_time=time.perf_counter() - start)
    return res


def single_shot(session: MutationSession, generator: Generator, store: Store, run_id: int,
                cfg: LoopConfig | None = None) -> RunResult:
    """One prompt, no feedback and no quality filters.

    Every generated test is kept unless it cannot be measured at all: a test
    that does not build or fails on the original code would 'kill' every
    mutant, so those are dropped (and counted as rejected build/fail).
    """
    cfg = cfg or LoopConfig()
    start = time.perf_counter()
    outcomes, base = score_existing(session, store, run_id)
    store.update_run(run_id, status="running")
    survived = [m for m in session.mutants if not outcomes[m.id].killed]
    generator.round = 1
    ctx = build_context(session.target, session.main.original_source, budget=cfg.context_budget)
    code, raw = generator.generate(ctx, "single_shot")
    candidates = split_into_tests(code, "single_shot") if code else []
    if not candidates:
        store.record_test(run_id, 1, Candidate("<generation>", code or raw[:4000], "single_shot"),
                          Verdict("build", "no parseable test functions in the reply"))
    filters = Filters(session, stable_runs=1)
    kept, lines = [], set()
    for cand in candidates:
        verdict = filters.check(cand.code, survived, require_useful=False)
        store.record_test(run_id, 1, cand, verdict)
        if verdict.accepted:
            kept.append(cand)
            lines |= verdict.covered_lines
    res = RunResult(run_id, "single_shot", base.total, base.killed_before, base.killed_before,
                    stop_reason="single prompt", statements=base.statements, covered_before=base.covered_before)
    res = _finish(session, store, res, survived, kept, lines)
    store.update_run(run_id, killed_after=res.killed_after, covered_after=res.covered_after, rounds=1,
                     stop_reason=res.stop_reason, status="done", wall_time=time.perf_counter() - start)
    return res
