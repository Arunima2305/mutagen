# MutaGen

**MutaGen uses an LLM to write pytest unit tests and keeps only the tests that are
proven to catch bugs.**

LLMs write tests quickly, but many of those tests assert very little: they run the
code, check something trivial and pass. Line coverage rewards them anyway. MutaGen
measures a test by whether it catches bugs instead. It plants small bugs (*mutants*)
in the code under test, asks the LLM for tests that catch the ones the existing suite
misses, and runs every candidate test against those bugs. A test is kept only if it
builds, passes on the real code, passes 5 out of 5 times, and catches a bug that
nothing else catches.

```
module ──► mutation engine ──► mutants ──► existing suite ──► surviving mutants
                                                                   │
            ┌──────────────── feedback: "line 12: > became >= and nothing failed"
            ▼
   context builder ──► LLM ──► candidate tests ──► filters ──► accepted tests
                                                  builds · passes · stable 5/5
                                                  kills a new mutant · not redundant
```

## Results at a glance

On 11 modules from 7 open-source libraries (1,631 mutants), with Gemini 2.5 Flash:

| Suite | Mutation score | Survivors killed (of 222) | LLM tokens |
|---|---|---|---|
| Existing tests | 86.4% | – | – |
| Single-shot LLM | 88.5% | 34 (15%) | 113k |
| Coverage-guided loop | 88.8% | 39 (18%) | 352k |
| **MutaGen** | **92.9%** | **106 (48%)** | 813k |

MutaGen caught about three times as many of the missed bugs as either other way of
using the same LLM. The full results, per module, are in [Evaluation](#evaluation).

## Contents

- [Install](#install)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Command reference](#command-reference)
- [LLM providers](#llm-providers)
- [Sandbox](#sandbox)
- [Evaluation](#evaluation)
- [Measurement notes](#measurement-notes)
- [Limitations](#limitations)
- [Troubleshooting](#troubleshooting)
- [Project layout](#project-layout)
- [Testing MutaGen itself](#testing-mutagen-itself)

## Install

Python 3.10 or newer. MutaGen's own runtime dependencies are pytest and coverage.py;
HTTP calls to the LLM use only the standard library.

```bash
python -m venv .venv
. .venv/bin/activate              # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e .
```

This installs the `mutagen` command. `python -m mutagen` works too.

## Quick start

**1. Measure how good the existing tests are.** No LLM is needed.

```bash
mutagen score path/to/repo --module src/pkg/core.py
```

This prints the mutation score, line coverage, and every mutant that survived, as a
diff with its line number.

**2. Generate tests for the survivors.**

```bash
export GEMINI_API_KEY=...         # PowerShell: $env:GEMINI_API_KEY = "..."
mutagen improve path/to/repo --module src/pkg/core.py
```

This writes `tests/test_core_mutagen.py` with only the accepted tests, plus a Markdown
report in `.mutagen/reports/`. Read the generated tests before committing them:
MutaGen guarantees that each one catches a bug, but not that its name or comments are
good.

MutaGen guesses the repository layout (a `src/` layout or not, `tests/` or `test/`,
`test_<module>.py`). If it guesses wrong, override it with `--import-root`,
`--test-dir`, `--test-file`, `--suite` and `--pytest-arg`.

MutaGen never edits the code under test. Mutants are applied only in throwaway copies
of the repository, and `improve` adds exactly one file: the new test file. If that file
already exists, a timestamped one is written instead, unless you pass `--overwrite`.

> **Do not `pip install` the target library** into the environment MutaGen runs tests
> in. The installed copy would be imported instead of the mutated copy, and every
> mutant would appear to survive. MutaGen detects this (the baseline run records no
> coverage of the module) and stops with an error.

### What an accepted test looks like

The existing validators suite never checked that `url()` accepts `ftps://`,
`git://`, `irc://` and similar schemes, so replacing any of those scheme names with
an empty string went unnoticed. MutaGen showed the LLM those surviving mutants, and
the LLM wrote this test, which kills 7 of them:

```python
@pytest.mark.parametrize("scheme", ["ftps", "git", "irc", "rtmp", "rtmps", "rtsp", "sftp"])
def test_url_accepts_specific_schemes(scheme: str):
    assert url(f"{scheme}://example.com/foo") is True
```

## How it works

### The loop

1. **Mutate.** The mutation engine parses the module and generates up to 200 mutants
   (a deterministic sample when there are more).
2. **Baseline.** The existing suite runs once on the original code, recording which
   tests execute which lines. Existing tests that fail on the original code are
   excluded and listed in the report.
3. **Score.** Each mutant runs against only the existing tests that execute its line.
   A mutant is *killed* if a test fails or the run times out; otherwise it *survives*.
   Mutants on lines no test executes are reported as *no coverage*.
4. **Generate.** The surviving mutants are shown to the LLM as diffs, with the module
   source and the existing tests, and it is asked for tests that would catch them.
5. **Filter.** Each candidate test goes through the acceptance filters below.
   Accepted tests join the suite, and the mutants they kill are no longer targets.
6. **Repeat** until a stopping rule fires, then assemble the accepted tests into one
   file and re-measure everything from scratch.

### Mutation operators

| Operator | Example |
|---|---|
| comparison | `a < b` → `a <= b`; `==` ↔ `!=`; `is` ↔ `is not`; `in` ↔ `not in` |
| arithmetic | `+` ↔ `-`, `*` ↔ `/`, `//` → `*`, `%` → `*` (also `+=` and friends) |
| boolean | `and` ↔ `or`; `not x` → `x` |
| constant | `n` → `n + 1`; `True` ↔ `False`; `"text"` → `""`; `""` → `"MUTAGEN"` |
| return | `return x` → `return None` |
| condition | `if c:` → `if not (c):` (also `while` and `x if c else y`) |

Each mutant is spliced into the source at the exact span of the node it changes, so
the rest of the file stays byte-identical. The engine skips code where a mutation is
meaningless or not a behaviour change: docstrings, type annotations, `Literal[...]`
and other typing subscripts, `__all__`/`__version__`/`__slots__`, `TYPE_CHECKING` and
`if __name__ == "__main__"` blocks, imports and `match` patterns. It drops mutants
that produce identical syntax trees and duplicate mutants at the same span.

### Acceptance filters

Applied in order. The first one a test fails is recorded as the reason it was
rejected.

| Filter | Rejects a test that | Reason recorded |
|---|---|---|
| builds | does not import or collect (including imports of functions that do not exist) | `build` |
| passes | fails on the original, unmutated code | `fail` |
| stable | fails in any of 5 runs, in shuffled order | `flaky` |
| useful | kills none of the surviving mutants it executes | `useless` |
| not redundant | only kills mutants an already-accepted test kills | `redundant` |

Tests rejected as `build` or `fail` get one repair attempt: the LLM sees the error and
rewrites the test, which then goes through the filters again.

### Stopping rules (MutaGen and coverage-guided loops)

The loop stops at the first of:

- 5 rounds have run;
- 2 rounds in a row accepted no new test;
- every surviving mutant has been targeted 3 times (these are then reported as
  *possibly equivalent*);
- no surviving mutant (or uncovered line) is left;
- the 400k token budget is used up.

### Components

| Component | File | What it does |
|---|---|---|
| Mutation engine | `mutagen/mutation/` | The `ast` operators above, span splicing, skip rules, deduplication, deterministic sampling. |
| Coverage map | `mutagen/_plugin/`, `session.py` | A pytest plugin records, per line, the node ids of the tests that executed it (coverage.py dynamic contexts). A mutant runs only those tests. Lines executed at import time run the whole suite. |
| Context builder | `context.py` | Module source, signatures and docstrings of sibling modules, the existing test file and the target mutants, within a 12k token budget. Over budget it drops dependency docstrings first, then the oldest existing tests, then targets beyond 10. |
| Generator | `generator.py`, `prompts.py` | Initial, target, coverage and repair prompts. Extracts one code block, rejects it early if it does not parse, and splits it into one candidate per test function, each with the shared imports and fixtures. |
| LLM client | `llm.py` | Gemini and OpenAI-compatible providers, retries with backoff, and a disk cache of replies. |
| Sandbox runner | `sandbox.py`, `workspace.py` | Docker or subprocess; one copy of the repository per parallel worker. Results are always read from pytest's JUnit XML. |
| Acceptance filters | `filters.py` | The five filters above. |
| Loop controller | `loop.py` | Rounds, repairs, stopping rules, final assembly and re-measurement. |
| Assembler | `assemble.py` | Merges accepted tests into one file, deduplicates imports and renames clashing test names. |
| Run store | `store.py` | SQLite: runs, mutants, every candidate test with its verdict, every LLM call with tokens and latency. Every reported number is a query over it. |
| CLI and reports | `cli.py`, `report.py`, `evaluate.py` | The commands below, Markdown reports, the evaluation table. |

## Command reference

| Command | What it does |
|---|---|
| `mutagen score REPO --module PATH` | Mutation score of the existing suite. |
| `mutagen improve REPO --module PATH` | Run the loop and write the accepted tests. |
| `mutagen eval` | The four-suite evaluation over every target in `targets.toml`. |
| `mutagen table [--eval-id ID]` | Print an evaluation's results table again (default: the latest). |
| `mutagen report --run N` | Markdown report of one run from the store. |

Options shared by `score`, `improve` and `eval`:

| Option | Default | Meaning |
|---|---|---|
| `--workers N` | 4 | Parallel workspaces for mutant runs. |
| `--max-mutants N` | 200 | Sample cap per module (0 = no cap). |
| `--seed N` | 0 | Seed for the mutant sample and shuffled test order. |
| `--sandbox auto\|docker\|subprocess` | auto | See [Sandbox](#sandbox). |
| `--db PATH` | `.mutagen/runs.sqlite` | Run store. |
| `-v` | | Debug logging. |

Options for `improve` and `eval`:

| Option | Default | Meaning |
|---|---|---|
| `--provider gemini\|openai` | from environment | LLM provider. |
| `--model NAME` | `gemini-2.5-flash` / `gpt-4o-mini` | Model. Pin an exact version for evaluations you will publish. |
| `--base-url URL` | | OpenAI-compatible endpoint. |
| `--max-rounds N` | 5 | Round limit. |
| `--max-tries N` | 3 | Tries per mutant before it counts as possibly equivalent. |
| `--stable-runs N` | 5 | Runs a test must pass to count as stable. |
| `--token-budget N` | 400000 | Token budget per run. |
| `--no-cache` | | Do not use the reply cache. |

`improve` only: `--feedback mutation|coverage` (default mutation), `--overwrite`,
`--report-dir`, and the layout overrides listed in [Quick start](#quick-start).

`eval` only: `--targets FILE` (default `targets.toml`), `--root DIR` (default
`targets`), `--only LIB [LIB:MODULE ...]`, `--suites existing single_shot coverage
mutagen`, `--eval-id ID`, `--results DIR` (default `results`).

## LLM providers

| Provider | Environment | Notes |
|---|---|---|
| Google Gemini | `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) | Default model `gemini-2.5-flash`. The free tier is enough for the full evaluation. Thinking tokens are counted as output tokens. |
| Any OpenAI-compatible API | `MUTAGEN_API_KEY` (or `OPENAI_API_KEY`), `MUTAGEN_BASE_URL` | OpenAI, Groq, OpenRouter, Together, or a local Ollama or vLLM server (no key needed on localhost). |

With no `--provider`, MutaGen picks whichever key is set (`MUTAGEN_PROVIDER` forces
one; `MUTAGEN_MODEL` sets the model). With no key at all, `score` works, `improve`
exits with an error, and `eval` runs only the existing-suite rows.

Requests use temperature 0. Replies are cached in `.mutagen/llm_cache/`, keyed by a
hash of provider, model, temperature, system prompt and prompt, so rerunning an
evaluation sends no requests for prompts it has already seen. Temperature 0 does not
make Gemini fully repeatable, so a run with an empty cache can differ slightly.

## Sandbox

Generated tests are untrusted code, so MutaGen runs every pytest process in a sandbox.

- **Docker** (`--sandbox docker`, used by `auto` when Docker is available): every run
  is a fresh container with `--network none`, a non-root user, memory, CPU and process
  limits, all Linux capabilities dropped and `no-new-privileges`. Build the image with
  `make docker` after `make targets`, since it includes the targets' test
  dependencies.
- **Subprocess** (`--sandbox subprocess`, the fallback): pytest runs in a temporary
  copy of the repository with a timeout, and the whole process tree is killed when it
  expires. This isolates files and hangs but not the network or the rest of the
  machine.

The published results used the subprocess sandbox; the Docker path has not yet been
exercised end to end.

Every run uses `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no pytest cache and
the target's `addopts` disabled, so a run does not depend on earlier runs.

## Evaluation

### Reproduce

```bash
make eval             # = python scripts/fetch_targets.py && python -m mutagen eval
make table            # print the latest results table again
```

Or step by step, with a named evaluation:

```bash
python scripts/fetch_targets.py
python -m mutagen eval --eval-id my-eval
python -m mutagen table --eval-id my-eval
```

`fetch_targets.py` clones each library in `targets.toml` at a pinned commit, applies
small preparation steps (generated version files, copies in place of symlinks on
Windows) and installs the test dependencies. A full evaluation takes about 30–45
minutes. If it stops part way, run the same command with the same `--eval-id`:
cached replies cost nothing, and only the test runs are repeated.

Results go to `results/<eval-id>/`: `results.md` (the table), and for each module and
suite a `report.md` and the accepted test file. Everything is also in
`.mutagen/runs.sqlite`.

### The four suites

Every suite runs on the **same sampled mutants** of each module.

1. **Existing**: the library's own tests, including doctests where the project runs
   them.
2. **Single-shot LLM**: one prompt asking for tests, no feedback, no quality filters
   (see [Measurement notes](#measurement-notes)).
3. **Coverage-guided**: the MutaGen loop, with uncovered lines as the feedback.
4. **MutaGen**: the loop, with surviving mutants as the feedback.

Suites 3 and 4 share the filters, the stopping rules and the token budget; only the
feedback in the prompt differs. Comparing them isolates the effect of the feedback
signal.

### Target libraries

All are pure Python with pytest, 500–5,000 source lines, suites under 60 s,
permissive licences and mostly pure functions.

| Library | Licence | Source lines* | Modules evaluated |
|---|---|---|---|
| [python-semver](https://github.com/python-semver/python-semver) | BSD-3 | 1,357 | `version.py` |
| [parse](https://github.com/r1chardj0n3s/parse) | MIT | 819 | `parse/__init__.py` |
| [validators](https://github.com/python-validators/validators) | MIT | 2,637 | `url.py`, `card.py` |
| [humanize](https://github.com/python-humanize/humanize) | MIT | 1,322 | `number.py`, `filesize.py` |
| [isodate](https://github.com/gweis/isodate) | BSD-3 | 1,077 | `duration.py`, `isodates.py` |
| [toolz](https://github.com/pytoolz/toolz) | BSD-3 | 3,148 | `itertoolz.py`, `dicttoolz.py` |
| [python-slugify](https://github.com/un33k/python-slugify) | MIT | 842 | `slugify.py` |

\* Non-blank, non-comment lines outside tests and docs.

Considered and rejected: inflection (357 lines) and pyiso8601 (134) are below the
size floor; boltons (13.6k) is above the ceiling; apispec depends on marshmallow and
is mostly not pure functions.

To add a target, add a `[target.<name>]` section to `targets.toml`. The comment at the
top of that file documents every field.

### Results

Eval `gemini-v1`, 2026-12-08: `gemini-2.5-flash`, temperature 0, Windows 11, Python
3.14, subprocess sandbox, up to 200 mutants per module (seed 0), default loop
settings. One run.

**Mutation score by module**

| Module | Mutants | Existing | Single-shot | Coverage-guided | MutaGen | Tests MutaGen accepted | MutaGen tokens |
|---|---|---|---|---|---|---|---|
| validators `url.py` | 131 | 63.4% | 63.4% | 66.4% | **73.3%** | 5 | 42k |
| humanize `number.py` | 200 | 76.5% | 80.0% | 78.0% | **85.0%** | 8 | 84k |
| isodate `duration.py` | 198 | 79.8% | 91.4% | 90.9% | **99.0%** | 10 | 129k |
| parse `__init__.py` | 200 | 84.5% | 84.5% | 89.5% | **90.0%** | 7 | 264k |
| python-slugify `slugify.py` | 200 | 91.5% | 92.0% | 91.5% | **97.5%** | 8 | 93k |
| toolz `dicttoolz.py` | 48 | 91.7% | 91.7% | 91.7% | 91.7% | 0 | 16k |
| isodate `isodates.py` | 123 | 92.7% | 94.3% | 92.7% | **97.6%** | 5 | 35k |
| validators `card.py` | 60 | 93.3% | **95.0%** | 93.3% | **95.0%** | 1 | 15k |
| python-semver `version.py` | 200 | 94.5% | 94.5% | 94.5% | **95.0%** | 1 | 73k |
| toolz `itertoolz.py` | 200 | 95.0% | 95.0% | 95.0% | **98.0%** | 4 | 58k |
| humanize `filesize.py` | 71 | 98.6% | 98.6% | 98.6% | **100.0%** | 1 | 4k |
| **All (pooled)** | **1,631** | **86.4%** | **88.5%** | **88.8%** | **92.9%** | **50** | **813k** |

**Survivors killed.** The existing suites leave 222 mutants alive. Out of those:

| Suite | Killed | Tokens per mutant killed | LLM calls | Wall time (all modules) |
|---|---|---|---|---|
| Single-shot LLM | 34 (15%) | 3.3k | 11 | 3 min |
| Coverage-guided | 39 (18%) | 9.0k | 33 | 5 min |
| MutaGen | 106 (48%) | 7.7k | 84 | 18 min |

**What happened to MutaGen's candidate tests.** The LLM proposed 180 tests across all
modules:

| Accepted | Fail | Build | Flaky | Useless | Redundant |
|---|---|---|---|---|---|
| 50 | 17 | 0 | 0 | 97 | 16 |

More than half of the proposed tests passed but caught nothing new. A pipeline that
keeps every passing test would have added those 97 tests to the suite without making
it any better at catching bugs.

### What the results show

- **Targeting surviving mutants works.** MutaGen killed 48% of the mutants the
  existing tests missed, against 15–18% for the two baselines. It had the highest
  score on 9 of 11 modules and tied on the other 2.
- **Line coverage is the wrong signal for well-tested code.** On 5 modules line
  coverage was already 100%, so the coverage-guided loop had nothing to target and
  never called the LLM. Mutants still survived on all 5, and MutaGen raised the score
  on 4 of them.
- **Passing tests are not the same as useful tests.** Single-shot kept 12 passing
  tests for validators `url.py` and killed no new mutants.
- **The gains are largest where the existing tests are weakest:** isodate
  `duration.py` went from 79.8% to 99.0%, validators `url.py` from 63.4% to 73.3%.
  Where the suite was already strong (toolz `dicttoolz.py`, python-semver, validators
  `card.py`) MutaGen added 0–1 points, and correctly added few or no tests.
- **The cost is moderate.** The whole MutaGen run used 813k tokens. The largest
  module (parse) used 264k, under the 400k budget.

### Baseline details (existing suites)

Eval `baseline-v1`, same settings, existing suites only:

| Module | Mutants | Mutation score | Line coverage | Wall time |
|---|---|---|---|---|
| validators `url.py` | 131 | 63.4% | 92.7% | 24 s |
| humanize `number.py` | 200 | 76.5% | 97.7% | 50 s |
| isodate `duration.py` | 198 | 79.8% | 94.9% | 29 s |
| parse `__init__.py` | 200 | 84.5% | 96.1% | 36 s |
| python-slugify `slugify.py` | 200 | 91.5% | 100.0% | 33 s |
| toolz `dicttoolz.py` | 48 | 91.7% | 100.0% | 8 s |
| isodate `isodates.py` | 123 | 92.7% | 100.0% | 18 s |
| validators `card.py` | 60 | 93.3% | 97.8% | 9 s |
| python-semver `version.py` | 200 | 94.5% | 99.4% | 38 s |
| toolz `itertoolz.py` | 200 | 95.0% | 100.0% | 41 s |
| humanize `filesize.py` | 71 | 98.6% | 100.0% | 14 s |

Six modules are at ≥99% line coverage yet 1.4–8.5% of their mutants survive, and
validators `url.py` is at 92.7% coverage while 36.6% of its mutants survive.

## Measurement notes

- **Score denominator.** Equivalent mutants (changes that do not alter behaviour)
  cannot be detected automatically, so the score is `killed / total` with nothing
  subtracted. This understates every suite by the same amount.
- **"Possibly equivalent" is not proof.** Mutants still alive after 3 targeted tries
  are reported as possibly equivalent (49 in `gemini-v1`). Hand checks show some of
  them are equivalent and some are killable by a test the LLM did not find. In the
  slugify trial, `>` → `>=` on line 158 was equivalent, but the mutants on lines 40
  and 150 could be killed with the right input.
- **"After" scores are measured, not summed.** The accepted tests are assembled into
  one file, run on the original code, and then run against every mutant that survived
  the existing suite.
- **Single-shot keeps every test that can be measured.** A test that fails on the
  original code would "kill" every mutant, so single-shot drops tests that do not
  build or do not pass once. It applies no stability, usefulness or redundancy
  filter, and gets no repair attempt. In `gemini-v1`, all 10 single-shot tests for
  humanize `filesize.py` were lost because the reply began with an invalid import
  line, which broke the whole file.
- **Timeouts count as kills.** A mutant run that takes more than
  `max(10 s, 3 × baseline time)` is counted as killed (for example a loop that no
  longer terminates).
- **Existing tests that fail on the original code** (for example one that needs the
  package installed) are excluded from the suite and listed in the report.
- **Python 3.12+ coverage.** Per-test coverage needs coverage.py's `ctrace` core,
  because its `sys.monitoring` core records each line only once per process. MutaGen
  sets `COVERAGE_CORE=ctrace` inside the sandbox.
- **Token counts** include Gemini's hidden thinking tokens.

## Limitations

- **One LLM, one run.** The published numbers come from a single run of
  `gemini-2.5-flash`. Temperature 0 does not make it fully repeatable: the same
  slugify evaluation scored 97.0% in a trial and 97.5% in the full run.
- **Model alias.** `gemini-2.5-flash` is an alias that Google can update; pin an
  exact model version for results you publish.
- **Pure functions only.** The targets were chosen for mostly pure functions. Code
  with I/O, network access, global state or heavy fixtures has not been evaluated.
- **Mutation operators are a proxy.** Six classic operators cover common mistakes
  (off-by-one, wrong operator, inverted condition) but not every kind of real bug.
- **Docker sandbox untested.** The Docker runner is implemented but has not been
  exercised end to end; the subprocess sandbox does not block network access.
- **Tests still need review.** Accepted tests are proven to catch a planted bug, but
  their names, docstrings and comments come from the LLM and can be wrong.

## Troubleshooting

| Problem | Fix |
|---|---|
| `eval` prints `llm: none` | The key is not visible in this terminal. In PowerShell, `$env:GEMINI_API_KEY = "..."` sets it for the session. `setx GEMINI_API_KEY "..."` saves it for new terminals, but VS Code's terminals only see it after VS Code restarts; until then, `$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY','User')`. |
| "baseline recorded no coverage of the module" | The target library is installed in the environment and shadows the mutated copy. `pip uninstall` it, or check `--import-root`. |
| Baseline fails, or every test is excluded | The repository's own tests need extra dependencies, a generated file, or a different `--suite`/`--pytest-arg`. Run `pytest` in the repository first. |
| `UnicodeEncodeError` on Windows | Use the `mutagen` CLI, which switches its output to UTF-8, or set `PYTHONIOENCODING=utf-8`. |
| HTTP 429 from the LLM | Rate limit. MutaGen retries with backoff; if the run still stops, rerun it with the same `--eval-id`. |

## Project layout

```
mutagen/
  mutation/            mutation engine and operators
  _plugin/             pytest plugin: per-test coverage, test selection, shuffling
  session.py           baseline, coverage map, running mutants in parallel
  workspace.py         throwaway repository copies
  sandbox.py           Docker and subprocess runners, JUnit parsing
  context.py           prompt context within a token budget
  prompts.py           prompt templates
  generator.py         LLM calls, code extraction, splitting into candidates
  llm.py               providers and reply cache
  filters.py           acceptance filters
  loop.py              the improve loop and single-shot baseline
  assemble.py          merging accepted tests into one file
  store.py             SQLite run store
  report.py            run reports and the evaluation table
  evaluate.py          the four-suite evaluation
  cli.py               command line
scripts/fetch_targets.py   clone and prepare the evaluation libraries
targets.toml               evaluation targets, pinned commits
docker/Dockerfile          sandbox image
tests/                     MutaGen's own tests (toy repository in tests/fixtures)
```

## Testing MutaGen itself

```bash
make test        # all tests (~1-2 min: the end-to-end ones run real pytest subprocesses)
make test-fast   # unit tests only
```

- One test per mutation operator: a snippet yields exactly the expected mutants.
- Golden test: `tests/fixtures/toyrepo` has 12 mutants whose outcomes were worked out
  by hand (9 killed, 2 equivalent survivors, 1 never executed); the engine must
  report exactly those.
- A mutant that turns a loop infinite is counted as killed by timeout.
- Filter tests: a broken test, a test importing a function that does not exist, a
  failing test, a flaky test (random sleep plus an assertion that passes only on odd
  runs), a test with no assertion and a duplicate test are each rejected for the
  right reason; a useful test is accepted.
- The loop end to end with a scripted LLM, including a repair round and the stall
  rule, and the single-shot baseline.
