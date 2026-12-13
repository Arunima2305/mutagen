"""Fast unit tests for the parts that do not run pytest subprocesses."""

from pathlib import Path

from mutagen.assemble import assemble
from mutagen.config import Target
from mutagen.context import build_context
from mutagen.generator import extract_code, split_into_tests
from mutagen.llm import CachedProvider, ScriptedProvider
from mutagen.mutation import generate_mutants
from mutagen.sandbox import parse_junit
from mutagen.session import CoverageMap, case_to_nodeid
from mutagen.store import Store


# ---------------------------------------------------------------- generator
def test_extract_code_picks_parseable_python_block():
    reply = "Here you go:\n```python\ndef test_a():\n    assert 1\n```\nand\n```\nnot python(\n```"
    assert extract_code(reply) == "def test_a():\n    assert 1\n"


def test_extract_code_rejects_unparseable_reply():
    assert extract_code("```python\ndef test_a(:\n```") is None
    assert extract_code("I cannot help with that.") is None


def test_split_into_tests_shares_header_and_drops_main_guard():
    code = (
        "import pytest\nfrom toy.calc import clamp\n\nLIMIT = 10\n\n"
        "@pytest.fixture\ndef five():\n    return 5\n\n"
        "def test_a(five):\n    assert clamp(five, 0, LIMIT) == 5\n\n"
        "class TestB:\n    def test_b(self):\n        assert clamp(20, 0, LIMIT) == 10\n\n"
        "if __name__ == '__main__':\n    pytest.main()\n"
    )
    cands = split_into_tests(code, "target")
    assert [c.name for c in cands] == ["test_a", "TestB"]
    for c in cands:
        assert "LIMIT = 10" in c.code and "def five" in c.code and "__main__" not in c.code
    assert "TestB" not in cands[0].code and "test_a" not in cands[1].code


# ---------------------------------------------------------------- assemble
def test_assemble_dedupes_imports_and_renames_clashes():
    a = "import pytest\nfrom m import f\n\ndef helper():\n    return 1\n\ndef test_x():\n    assert helper() == 1\n"
    b = "import pytest\n\ndef helper():\n    return 2\n\ndef test_x():\n    assert helper() == 2\n"
    out = assemble([a, b])
    assert out.count("import pytest") == 1
    assert "def helper_2():" in out and "def test_x_2():" in out and "assert helper_2() == 2" in out
    compile(out, "out.py", "exec")


# ---------------------------------------------------------------- context
def test_context_drops_in_documented_order(tmp_path):
    pkg = tmp_path / "src" / "pkg"
    pkg.mkdir(parents=True)
    (pkg / "__init__.py").write_text("")
    (pkg / "util.py").write_text('def helper(x):\n    """' + "Long docstring. " * 200 + '"""\n    return x\n')
    (pkg / "core.py").write_text("from .util import helper\n\ndef f(x):\n    return helper(x) + 1\n")
    (tmp_path / "tests").mkdir()
    tests = "".join(f"def test_{i}():\n    assert {i} == {i}  # padding padding padding padding\n\n" for i in range(60))
    (tmp_path / "tests" / "test_core.py").write_text(tests)
    t = Target(repo=tmp_path, module="src/pkg/core.py", import_root="src", test_file="tests/test_core.py")
    src = (pkg / "core.py").read_text()
    ms = generate_mutants(src, t.module)

    roomy = build_context(t, src, mutants=ms, budget=100_000)
    assert "Long docstring" in roomy.dependencies and roomy.dropped == []
    assert "def helper(x)" in roomy.dependencies

    tight = build_context(t, src, mutants=ms, budget=600)
    assert tight.dropped[0] == "dependency docstrings"
    assert "def helper(x)" in tight.dependencies and "Long docstring" not in tight.dependencies
    assert "oldest existing tests" in tight.dropped[1]
    assert "def test_0()" not in tight.existing_tests and "def test_59()" in tight.existing_tests
    assert t.dotted_name == "pkg.core"


# ---------------------------------------------------------------- sandbox / session helpers
def test_parse_junit(tmp_path):
    xml = tmp_path / "j.xml"
    xml.write_text(
        '<testsuites><testsuite><testcase classname="tests.test_a" name="test_ok" time="0.1"/>'
        '<testcase classname="tests.test_a" name="test_bad"><failure message="assert 1 == 2">tb</failure></testcase>'
        '<testcase classname="tests.test_a" name="test_skip"><skipped message="no"/></testcase>'
        "</testsuite></testsuites>"
    )
    cases = parse_junit(xml)
    assert [(c.name, c.outcome) for c in cases] == [
        ("tests.test_a::test_ok", "passed"), ("tests.test_a::test_bad", "failed"), ("tests.test_a::test_skip", "skipped")]
    assert "assert 1 == 2" in cases[1].message


def test_case_to_nodeid(tmp_path):
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_x.py").write_text("")
    assert case_to_nodeid("tests.test_x.TestA::test_b", tmp_path) == "tests/test_x.py::TestA::test_b"
    assert case_to_nodeid("tests.test_x::test_c[1-2]", tmp_path) == "tests/test_x.py::test_c[1-2]"


def test_coverage_map_selects_tests_by_statement():
    src = "X = 1\n\ndef f(a):\n    return g(\n        a < X,\n    )\n"
    (m,) = [m for m in generate_mutants(src, "m.py") if m.operator == "comparison"]
    cmap = CoverageMap({1: {""}, 3: {""}, 4: {"t::a", "t::b"}}, [1, 3, 4])
    assert cmap.tests_for(m) == {"t::a", "t::b"}  # line 5 is a continuation of the statement on line 4
    (c,) = [m for m in generate_mutants(src, "m.py") if m.line == 1]
    assert cmap.tests_for(c) is None  # import-time code: every test may observe it


# ---------------------------------------------------------------- llm cache, store
def test_cache_replays_without_calling_provider(tmp_path):
    inner = ScriptedProvider(["first"])
    cached = CachedProvider(inner, tmp_path)
    a = cached.complete("prompt")
    b = cached.complete("prompt")
    assert (a.text, a.cached, b.text, b.cached) == ("first", False, "first", True)
    assert len(inner.prompts) == 1


def test_store_roundtrip(toy_target):
    store = Store(":memory:")
    rid = store.start_run(toy_target, "existing", eval_id="e1")
    store.update_run(rid, total_mutants=10, killed_before=4, status="done", excluded_tests=["a"])
    store.record_call(rid, 1, "target", "p", "m", None, "boom")
    row = store.query("SELECT * FROM runs WHERE id = ?", (rid,))[0]
    assert (row["total_mutants"], row["killed_before"], row["excluded_tests"]) == (10, 4, '["a"]')
    assert store.tokens(rid) == 0
