"""The three prompt templates (initial, repair, target) plus the coverage variant."""

from __future__ import annotations

from mutagen.context import Context

SYSTEM = (
    "You are an expert Python engineer who writes precise pytest unit tests. "
    "You reply with exactly one ```python code block containing a complete test module."
)

RULES = """Rules for the tests:
- Output ONE ```python code block: a complete pytest module with all imports. No prose after it.
- Import the code under test as: `{import_hint}`.
- Name every test `test_<something>`; each test must be independent and deterministic.
- Assert on observable behaviour (return values, raised exceptions, public attributes), not on
  private helpers or implementation details. Use exact expected values.
- No network, no files outside tmp_path, no sleeping, no reliance on the current time or randomness.
- Only use pytest and the standard library besides the code under test.
- Do not repeat tests that already exist."""


def _sections(ctx: Context) -> str:
    parts = [f"## Module under test: `{ctx.module_name}` ({ctx.module_path})\n```python\n{ctx.module_source}\n```"]
    if ctx.dependencies:
        parts.append(f"## Signatures it uses from sibling modules\n```python\n{ctx.dependencies}\n```")
    if ctx.existing_tests.strip():
        parts.append(f"## Existing tests (follow their style; do not duplicate them)\n```python\n{ctx.existing_tests}\n```")
    return "\n\n".join(parts)


def _import_hint(ctx: Context) -> str:
    return f"import {ctx.module_name}" if "." not in ctx.module_name else (
        f"from {ctx.module_name} import ...  (or `import {ctx.module_name}`)"
    )


def initial_prompt(ctx: Context, n_tests: int = 10) -> str:
    return (
        f"{_sections(ctx)}\n\n## Task\nWrite about {n_tests} new pytest tests for `{ctx.module_name}` that "
        "would catch real bugs: check boundary values, off-by-one errors, error handling, and that "
        "results are actually returned and correct.\n\n" + RULES.format(import_hint=_import_hint(ctx))
    )


def target_prompt(ctx: Context) -> str:
    items = []
    for m in ctx.mutant_targets:
        items.append(f"### Mutant {m.id}, line {m.line} ({m.operator})\n```diff\n{m.diff()}\n```")
    return (
        f"{_sections(ctx)}\n\n## Surviving mutants\n"
        "Each mutant below is a copy of the module with ONE small change. The existing tests still pass "
        "on every one of them, so they cannot detect that bug.\n\n" + "\n\n".join(items) +
        "\n\n## Task\nWrite new pytest tests that PASS on the original module and FAIL on these mutants. "
        "For each mutant, find an input whose result differs between the original and mutated line, and "
        "assert the original's exact result. If you believe a mutant cannot change behaviour, skip it.\n\n"
        + RULES.format(import_hint=_import_hint(ctx))
    )


def coverage_prompt(ctx: Context) -> str:
    lines = "\n".join(f"{n:5d}: {text}" for n, text in ctx.line_targets)
    return (
        f"{_sections(ctx)}\n\n## Uncovered lines\nThe existing tests never execute these lines:\n"
        f"```\n{lines}\n```\n\n## Task\nWrite new pytest tests that execute these lines and assert the "
        "results.\n\n" + RULES.format(import_hint=_import_hint(ctx))
    )


def repair_prompt(ctx: Context, code: str, error: str) -> str:
    return (
        f"## Module under test: `{ctx.module_name}`\n```python\n{ctx.module_source}\n```\n\n"
        f"## A test module you wrote\n```python\n{code}\n```\n\n"
        f"## It failed when run with pytest against the ORIGINAL module\n```\n{error[:3000]}\n```\n\n"
        "## Task\nFix the test module so it runs and passes on the original module. If an assertion was "
        "wrong, correct the expected value to what the module really returns. Keep the same test intent.\n\n"
        + RULES.format(import_hint=_import_hint(ctx))
    )
