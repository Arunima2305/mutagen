"""Command line interface.

    mutagen score   <repo> --module <path>    mutation score of the existing suite
    mutagen improve <repo> --module <path>    run the loop, write tests/test_<module>_mutagen.py
    mutagen eval    [--only lib ...]          the four-suite evaluation over targets.toml
    mutagen table   --eval-id ID              print the results table from the store
    mutagen report  --run N                   Markdown report of one run
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import datetime
from pathlib import Path

from mutagen.config import detect_target
from mutagen.evaluate import ALL_SUITES, run_eval, run_suite
from mutagen.llm import LLMError, make_provider, provider_from_env
from mutagen.loop import LoopConfig
from mutagen.report import eval_table, run_report
from mutagen.sandbox import make_runner
from mutagen.session import BaselineError, MutationSession
from mutagen.store import Store

CACHE_DIR = Path(".mutagen/llm_cache")


def _common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--db", default=".mutagen/runs.sqlite", help="run store (SQLite)")
    p.add_argument("--sandbox", choices=["auto", "docker", "subprocess"], default="auto")
    p.add_argument("--docker-image", default="mutagen-sandbox:latest")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--max-mutants", type=int, default=200, help="sample cap per module (0 = no cap)")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("-v", "--verbose", action="store_true")


def _target_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("repo", type=Path)
    p.add_argument("--module", required=True, help="module path relative to the repo")
    p.add_argument("--import-root", help="directory put on PYTHONPATH (default: src or .)")
    p.add_argument("--test-dir", help="test directory (default: tests/ or test/)")
    p.add_argument("--test-file", help="existing test file for the module (default: test_<module>.py)")
    p.add_argument("--suite", nargs="+", help="paths pytest collects for the suite (default: test dir)")
    p.add_argument("--pytest-arg", action="append", default=[], help="extra pytest arg for suite runs")


def _llm_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--provider", choices=["gemini", "openai"], help="default: from env keys")
    p.add_argument("--model", help="model name; freeze it for evaluations")
    p.add_argument("--base-url", help="OpenAI-compatible endpoint")
    p.add_argument("--no-cache", action="store_true", help="do not use the LLM reply cache")
    p.add_argument("--max-rounds", type=int, default=5)
    p.add_argument("--max-tries", type=int, default=3, help="tries per mutant before 'possibly equivalent'")
    p.add_argument("--stable-runs", type=int, default=5)
    p.add_argument("--token-budget", type=int, default=400_000)


def _provider(args):
    cache = None if args.no_cache else CACHE_DIR
    if args.provider:
        return make_provider(args.provider, args.model, args.base_url, cache)
    return provider_from_env(args.model, cache)


def _cfg(args) -> LoopConfig:
    return LoopConfig(max_rounds=args.max_rounds, max_tries_per_mutant=args.max_tries,
                      stable_runs=args.stable_runs, token_budget=args.token_budget)


def _target(args):
    return detect_target(args.repo, args.module, import_root=args.import_root, test_dir=args.test_dir,
                         test_file=args.test_file, suite=args.suite, pytest_args=args.pytest_arg or None)


def cmd_score(args) -> int:
    target = _target(args)
    store = Store(args.db)
    runner = make_runner(args.sandbox, args.docker_image)
    with MutationSession(target, runner, args.workers, args.max_mutants or None, args.seed) as session:
        b = session.run_baseline()
        print(f"sandbox: {runner.name} · suite: {len(b.result.passed)} tests in {b.wall:.1f}s · "
              f"{len(session.mutants)} mutants")
        if b.excluded:
            print(f"excluded {len(b.excluded)} existing test(s) that fail on the original code")
        res = run_suite("existing", session, store, None, LoopConfig())
    print(run_report(store, res.run_id))
    return 0


def cmd_improve(args) -> int:
    target = _target(args)
    provider = _provider(args)
    if provider is None:
        print("No LLM configured. Set GEMINI_API_KEY, or MUTAGEN_API_KEY (+ MUTAGEN_BASE_URL) "
              "for an OpenAI-compatible provider, or pass --provider.", file=sys.stderr)
        return 2
    store = Store(args.db)
    runner = make_runner(args.sandbox, args.docker_image)
    suite = "coverage" if args.feedback == "coverage" else "mutagen"
    with MutationSession(target, runner, args.workers, args.max_mutants or None, args.seed) as session:
        session.run_baseline()
        res = run_suite(suite, session, store, provider, _cfg(args))
    if res.final_code:
        out = target.repo / target.output_test_path
        if out.exists() and not args.overwrite:
            out = out.with_name(out.stem + f"_{datetime.now():%Y%m%d%H%M%S}.py")
        out.write_text(res.final_code, encoding="utf-8")
        store.update_run(res.run_id, output_file=str(out))
        print(f"wrote {len(res.accepted)} accepted test(s) to {out}")
    report = run_report(store, res.run_id)
    report_path = Path(args.report_dir) / f"run_{res.run_id}.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding="utf-8")
    print(report)
    print(f"report: {report_path}")
    return 0


def cmd_eval(args) -> int:
    provider = _provider(args)
    store = Store(args.db)
    runner = make_runner(args.sandbox, args.docker_image)
    eval_id = args.eval_id or datetime.now().strftime("eval-%Y%m%d-%H%M%S")
    print(f"eval id: {eval_id} · sandbox: {runner.name} · llm: "
          f"{f'{provider.name}/{provider.model}' if provider else 'none (existing suite only)'}")
    table = run_eval(Path(args.targets), Path(args.root), store, runner, provider, _cfg(args), eval_id,
                     suites=args.suites, only=args.only, workers=args.workers,
                     max_mutants=args.max_mutants or None, seed=args.seed, results_dir=Path(args.results))
    print(table)
    print(f"results: {Path(args.results) / eval_id}")
    return 0


def cmd_table(args) -> int:
    store = Store(args.db)
    eval_id = args.eval_id
    if not eval_id:
        rows = store.query("SELECT eval_id FROM runs WHERE eval_id != '' ORDER BY id DESC LIMIT 1")
        if not rows:
            print("no evaluation in the store", file=sys.stderr)
            return 1
        eval_id = rows[0]["eval_id"]
    print(f"eval id: {eval_id}\n")
    print(eval_table(store, eval_id))
    return 0


def cmd_report(args) -> int:
    print(run_report(Store(args.db), args.run))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mutagen", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("score", help="mutation score of the existing suite")
    _target_args(p)
    _common(p)
    p.set_defaults(fn=cmd_score)

    p = sub.add_parser("improve", help="generate tests and keep those that kill mutants")
    _target_args(p)
    _common(p)
    _llm_args(p)
    p.add_argument("--feedback", choices=["mutation", "coverage"], default="mutation")
    p.add_argument("--overwrite", action="store_true", help="overwrite an existing output test file")
    p.add_argument("--report-dir", default=".mutagen/reports")
    p.set_defaults(fn=cmd_improve)

    p = sub.add_parser("eval", help="run the four-suite evaluation over targets.toml")
    _common(p)
    _llm_args(p)
    p.add_argument("--targets", default="targets.toml")
    p.add_argument("--root", default="targets", help="where fetch_targets.py cloned the libraries")
    p.add_argument("--only", nargs="+", help="library names (or lib:module) to run")
    p.add_argument("--suites", nargs="+", choices=ALL_SUITES)
    p.add_argument("--eval-id")
    p.add_argument("--results", default="results")
    p.set_defaults(fn=cmd_eval)

    p = sub.add_parser("table", help="print the evaluation table")
    p.add_argument("--db", default=".mutagen/runs.sqlite")
    p.add_argument("--eval-id")
    p.set_defaults(fn=cmd_table)

    p = sub.add_parser("report", help="Markdown report of one run")
    p.add_argument("--db", default=".mutagen/runs.sqlite")
    p.add_argument("--run", type=int, required=True)
    p.set_defaults(fn=cmd_report)

    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")  # Windows consoles default to a legacy code page
    logging.basicConfig(level=logging.DEBUG if getattr(args, "verbose", False) else logging.INFO,
                        format="%(asctime)s %(message)s", datefmt="%H:%M:%S")
    try:
        return args.fn(args)
    except (BaselineError, LLMError, FileNotFoundError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
