"""End-to-end tests on the toy repository (real pytest subprocesses, a few seconds each).

toy/calc.py has 12 mutants. With the toy suite (clamp inside, clamp low,
is_even(4)) the outcome of each is known in advance:

* line 2  `x <= lo`     survives  (equivalent: when x == lo, x and lo are equal)
* line 4  `x >= hi`     survives  (equivalent, same reason)
* line 5  `return None` not executed by any test (no x > hi case)
* everything else is killed.
"""

import os
import tempfile
import textwrap
import uuid

import pytest

from mutagen.filters import Filters
from mutagen.generator import Generator
from mutagen.llm import ScriptedProvider
from mutagen.loop import LoopConfig, improve, single_shot
from mutagen.report import eval_table, run_report
from mutagen.store import Store

pytestmark = pytest.mark.slow


def by_line(session, outcomes):
    return sorted((m.line, m.operator, outcomes[m.id].status) for m in session.mutants
                  if not outcomes[m.id].killed)


def test_golden_mutants_and_outcomes(toy_session):
    s = toy_session
    assert len(s.mutants) == 12
    assert sorted({m.operator for m in s.mutants}) == ["arithmetic", "comparison", "condition", "constant", "return"]
    outcomes = s.run_suite_on_mutants()
    assert by_line(s, outcomes) == [(2, "comparison", "survived"), (4, "comparison", "survived"),
                                    (5, "return", "no_coverage")]
    assert s.baseline.excluded == []
    assert s.main.module_path.read_text() == s.main.original_source  # workspace restored


def test_infinite_loop_mutant_counts_as_killed(tmp_path):
    from mutagen.config import Target
    from mutagen.mutation import OPERATORS_BY_NAME
    from mutagen.sandbox import SubprocessRunner
    from mutagen.session import MutationSession

    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "loop.py").write_text("def count(n):\n    i = 0\n    while i < n:\n        i += 1\n    return i\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_loop.py").write_text("from loop import count\n\ndef test_count():\n    assert count(3) == 3\n")
    t = Target(repo=tmp_path, module="src/loop.py", import_root="src")
    with MutationSession(t, SubprocessRunner(), workers=1, operators=[OPERATORS_BY_NAME["arithmetic"]]) as s:
        s.run_baseline()
        s.suite_timeout = 4  # keep the test quick
        (m,) = s.mutants  # i += 1  ->  i -= 1: never terminates
        assert s.run_suite_on_mutants([m])[m.id].status == "timeout"


# ---------------------------------------------------------------- filters
def check(session, body, killed_by_accepted=None):
    code = "from toy.calc import clamp, is_even\n\n" + textwrap.dedent(body)
    outcomes = session.run_suite_on_mutants()
    survived = [m for m in session.mutants if not outcomes[m.id].killed]
    return Filters(session).check(code, survived, killed_by_accepted or {}, session.mutants)


def test_filter_rejects_broken_test(toy_session):
    v = check(toy_session, "from toy.calc import does_not_exist\n\ndef test_x():\n    assert True\n")
    assert v.reason == "build" and "does_not_exist" in v.detail and v.retryable


def test_filter_treats_hallucinated_import_in_test_body_as_build(toy_session):
    v = check(toy_session, "def test_x():\n    from toy.calc import clamp_fast\n    assert clamp_fast(1) == 1\n")
    assert v.reason == "build" and "clamp_fast" in v.detail


def test_filter_rejects_failing_test(toy_session):
    v = check(toy_session, "def test_x():\n    assert clamp(1, 0, 10) == 2\n")
    assert v.reason == "fail" and "assert 1 == 2" in v.detail and v.retryable


def test_filter_rejects_flaky_test(toy_session):
    # Passes on odd-numbered runs only (a counter file), with a random sleep.
    counter = os.path.join(tempfile.gettempdir(), f"mutagen-flaky-{uuid.uuid4().hex}")
    body = f"""
    import os, random, time

    def test_flaky():
        time.sleep(random.random() / 20)
        n = int(open({counter!r}).read()) + 1 if os.path.exists({counter!r}) else 1
        open({counter!r}, "w").write(str(n))
        assert n % 2 == 1
    """
    v = check(toy_session, body)
    os.unlink(counter)
    assert v.reason == "flaky" and "run 2/5" in v.detail and not v.retryable


def test_filter_rejects_test_without_assertion(toy_session):
    v = check(toy_session, "def test_x():\n    clamp(20, 0, 10)\n")
    assert v.reason == "useless" and v.covered_lines >= {4, 5}


def test_filter_accepts_useful_and_rejects_duplicate(toy_session):
    useful = "def test_high():\n    assert clamp(20, 0, 10) == 10\n"
    v = check(toy_session, useful)
    assert v.accepted and len(v.killed) == 1
    (mid,) = v.killed
    assert next(m for m in toy_session.mutants if m.id == mid).line == 5

    # The same check under another name, once test_high is accepted, is redundant.
    toy_session._suite_outcomes[mid].status = "killed"  # the suite now includes test_high
    dup = check(toy_session, "def test_high_again():\n    assert clamp(99, 0, 10) == 10\n", {mid: "test_high"})
    assert dup.reason == "redundant" and "test_high" in dup.detail


# ---------------------------------------------------------------- loop
REPLY = '''Sure.
```python
from toy.calc import clamp


def test_high_is_clamped():
    assert clamp(20, 0, 10) == 10


def test_no_assert():
    clamp(3, 0, 10)


def test_wrong():
    assert clamp(-5, 0, 10) == -5
```'''

REPAIR = '''```python
from toy.calc import clamp


def test_wrong():
    assert clamp(-5, 0, 10) == 0
```'''


def test_improve_loop_end_to_end(toy_session):
    store = Store(":memory:")
    provider = ScriptedProvider([REPLY, REPAIR])  # then empty replies
    gen = Generator(provider)
    rid = store.start_run(toy_session.target, "mutagen", "scripted", "scripted")
    gen.on_call = lambda kind, reply, err: store.record_call(rid, gen.round, kind, "scripted", "scripted", reply, err)
    res = improve(toy_session, gen, store, rid, LoopConfig(max_rounds=4))

    assert (res.total, res.killed_before, res.killed_after) == (12, 9, 10)
    assert [c.name for c in res.accepted] == ["test_high_is_clamped"]
    verdicts = [(r["name"], r["verdict"], r["repaired"]) for r in store.query("SELECT * FROM tests WHERE run_id=?", (rid,))]
    assert ("test_no_assert", "useless", 0) in verdicts
    assert ("test_wrong", "fail", 0) in verdicts and ("test_wrong", "useless", 1) in verdicts
    # Prompts target surviving mutants as diffs; round 1 lists all 3 survivors.
    assert "## Surviving mutants" in provider.prompts[0] and provider.prompts[0].count("### Mutant") == 3
    # The two equivalent mutants are retried until the stall rule fires.
    assert res.stop_reason == "no new mutant killed in 2 rounds"
    assert "def test_high_is_clamped" in res.final_code
    report = run_report(store, rid)
    assert "75.0% (9/12)" in report and "83.3% (10/12)" in report


def test_single_shot_keeps_every_runnable_test(toy_session):
    store = Store(":memory:")
    gen = Generator(ScriptedProvider([REPLY]))
    rid = store.start_run(toy_session.target, "single_shot", eval_id="e")
    res = single_shot(toy_session, gen, store, rid)
    assert sorted(c.name for c in res.accepted) == ["test_high_is_clamped", "test_no_assert"]
    assert res.killed_after == 10
    table = eval_table(store, "e")
    assert "| Single-shot LLM | 83.3% |" in table
