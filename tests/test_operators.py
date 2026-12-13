"""One test per mutation operator: a snippet yields exactly the expected mutants."""

import pytest

from mutagen.mutation import OPERATORS_BY_NAME, generate_mutants


def mutated_lines(src: str, op: str) -> list[str]:
    ms = generate_mutants(src, "m.py", operators=[OPERATORS_BY_NAME[op]])
    return [m.mutated.strip() for m in ms]


def test_comparison():
    assert sorted(mutated_lines("x = a < b == c\n", "comparison")) == ["x = (a < b != c)", "x = (a <= b == c)"]


@pytest.mark.parametrize("src, expected", [
    ("x = a in b\n", "x = (a not in b)"),
    ("x = a is not None\n", "x = (a is None)"),
    ("x = a >= b\n", "x = (a > b)"),
])
def test_comparison_pairs(src, expected):
    assert mutated_lines(src, "comparison") == [expected]


def test_arithmetic():
    assert mutated_lines("x = a + b * c\n", "arithmetic") == ["x = (a - b * c)", "x = a + (b / c)"]


def test_arithmetic_augassign():
    assert mutated_lines("x += 1\n", "arithmetic") == ["x -= 1"]


def test_boolean():
    assert mutated_lines("x = a and not b\n", "boolean") == ["x = (a or not b)", "x = a and (b)"]


def test_constant():
    src = 'x = 3\ny = True\nz = "s"\nw = ""\nv = None\n'
    assert mutated_lines(src, "constant") == ["x = (4)", "y = (False)", "z = ('')", "w = ('MUTAGEN')"]


def test_return():
    src = "def f(a):\n    if a:\n        return\n    if a > 1:\n        return None\n    return a\n"
    assert mutated_lines(src, "return") == ["return (None)"]


def test_condition():
    src = "if a:\n    pass\nwhile b:\n    pass\nx = 1 if c else 2\n"
    assert mutated_lines(src, "condition") == ["if (not (a)):", "while (not (b)):", "x = 1 if (not (c)) else 2"]


def test_skips_docstrings_annotations_and_dunders():
    src = '''"""module doc"""
__all__ = ["f"]
__version__ = "1.0"
from typing import Literal
Mode = Literal["a", "b"]


def f(a: int = 1) -> "str":
    """doc"""
    return f"{a + 1}"
'''
    ms = generate_mutants(src, "m.py")
    assert [(m.line, m.operator) for m in ms] == [(8, "constant"), (10, "return")]


def test_mutant_apply_keeps_rest_of_file_byte_identical():
    src = "# héllo\ndef f(a, b):  # comment\n    return a <  b  # spacing kept\n"
    (m,) = [m for m in generate_mutants(src, "m.py") if m.operator == "comparison"]
    assert m.apply(src) == "# héllo\ndef f(a, b):  # comment\n    return (a <= b)  # spacing kept\n"


def test_multiline_expression_records_statement_line():
    src = "x = f(\n    1,\n    a < b,\n)\n"
    (m,) = [m for m in generate_mutants(src, "m.py") if m.operator == "comparison"]
    assert (m.line, m.stmt_line) == (3, 1)


def test_cap_is_a_deterministic_sample():
    src = "\n".join(f"x{i} = {i}" for i in range(50)) + "\n"
    a = generate_mutants(src, "m.py", max_mutants=10, seed=7)
    b = generate_mutants(src, "m.py", max_mutants=10, seed=7)
    assert len(a) == 10 and [m.id for m in a] == [m.id for m in b]
    assert [m.line for m in a] == sorted(m.line for m in a)
