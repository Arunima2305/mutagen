"""The evaluation: four suites, same libraries, same mutants, same model.

Each module gets one MutationSession (so all suites see identical mutants and
the same baseline), then one run per suite is recorded in the store under a
shared ``eval_id``. The results table is a query over the store.
"""

from __future__ import annotations

import logging
import time
from pathlib import Path

from mutagen.config import Target, load_targets
from mutagen.generator import Generator
from mutagen.llm import Provider
from mutagen.loop import LoopConfig, improve, score_existing, single_shot
from mutagen.report import eval_table, run_report
from mutagen.sandbox import Runner
from mutagen.session import BaselineError, MutationSession
from mutagen.store import Store

log = logging.getLogger("mutagen")

ALL_SUITES = ["existing", "single_shot", "coverage", "mutagen"]


def make_generator(store: Store, run_id: int, provider: Provider) -> Generator:
    gen = Generator(provider)
    gen.on_call = lambda kind, reply, error: store.record_call(
        run_id, gen.round, kind, provider.name, provider.model, reply, error)
    return gen


def run_suite(suite: str, session: MutationSession, store: Store, provider: Provider | None,
              cfg: LoopConfig, eval_id: str = "", params: dict | None = None):
    run_id = store.start_run(session.target, suite, provider.name if provider and suite != "existing" else "",
                             provider.model if provider and suite != "existing" else "", params, eval_id)
    try:
        if suite == "existing":
            return score_existing(session, store, run_id)[1]
        assert provider is not None
        gen = make_generator(store, run_id, provider)
        if suite == "single_shot":
            return single_shot(session, gen, store, run_id, cfg)
        feedback = "coverage" if suite == "coverage" else "mutation"
        return improve(session, gen, store, run_id, LoopConfig(**{**cfg.__dict__, "feedback": feedback}))
    except Exception as e:
        store.update_run(run_id, status="error", error=f"{type(e).__name__}: {e}")
        raise


def run_eval(targets_file: Path, root: Path, store: Store, runner: Runner, provider: Provider | None,
             cfg: LoopConfig, eval_id: str, suites: list[str] | None = None, only: list[str] | None = None,
             workers: int = 4, max_mutants: int = 200, seed: int = 0, results_dir: Path | None = None) -> str:
    suites = suites or ALL_SUITES
    if provider is None:
        skipped = [s for s in suites if s != "existing"]
        if skipped:
            log.warning("no LLM provider configured: running only the existing suite (skipping %s)", ", ".join(skipped))
        suites = [s for s in suites if s == "existing"]
    params = {"max_mutants": max_mutants, "seed": seed, **cfg.__dict__}
    targets: list[Target] = []
    for spec in load_targets(targets_file):
        for t in spec.targets(root):
            if only and spec.name not in only and t.name not in only:
                continue
            targets.append(t)
    for t in targets:
        log.info("== %s (%s)", t.name, t.module)
        start = time.perf_counter()
        with MutationSession(t, runner, workers=workers, max_mutants=max_mutants, seed=seed) as session:
            try:
                session.run_baseline()
            except BaselineError as e:
                log.error("skipping %s: %s", t.name, e)
                rid = store.start_run(t, "existing", params=params, eval_id=eval_id)
                store.update_run(rid, status="error", error=str(e))
                continue
            for suite in suites:
                res = run_suite(suite, session, store, provider, cfg, eval_id, params)
                log.info("   %-12s %5.1f%% -> %5.1f%%  (%d mutants, %d accepted)", suite,
                         100 * res.score_before, 100 * res.score_after, res.total, len(res.accepted))
                if results_dir is not None:
                    out = Path(results_dir) / eval_id / t.name.replace(":", "__") / suite
                    out.mkdir(parents=True, exist_ok=True)
                    (out / "report.md").write_text(run_report(store, res.run_id), encoding="utf-8")
                    if res.final_code:
                        (out / Path(t.output_test_path).name).write_text(res.final_code, encoding="utf-8")
        log.info("   done in %.0f s", time.perf_counter() - start)
    table = eval_table(store, eval_id)
    if results_dir is not None:
        Path(results_dir, eval_id).mkdir(parents=True, exist_ok=True)
        Path(results_dir, eval_id, "results.md").write_text(table, encoding="utf-8")
    return table
