"""Mutation operators.

Each operator looks at one AST node and returns zero or more ``Edit`` objects.
An edit names the node whose source span is replaced and the replacement
source text. Operators never touch the tree in place: they copy the node,
change the copy and unparse it, so the engine can splice the text into the
original file and keep every other byte (comments, formatting) unchanged.
"""

from __future__ import annotations

import ast
import copy
from dataclasses import dataclass


@dataclass(frozen=True)
class Edit:
    operator: str
    node: ast.AST  # the node whose source span is replaced
    replacement: str  # replacement source text for that span
    is_expr: bool = True  # expressions are spliced inside parentheses


class Operator:
    name = "base"

    def edits(self, node: ast.AST) -> list[Edit]:  # pragma: no cover - interface
        raise NotImplementedError


_CMP_SWAP: dict[type, type] = {
    ast.Lt: ast.LtE,
    ast.LtE: ast.Lt,
    ast.Gt: ast.GtE,
    ast.GtE: ast.Gt,
    ast.Eq: ast.NotEq,
    ast.NotEq: ast.Eq,
    ast.Is: ast.IsNot,
    ast.IsNot: ast.Is,
    ast.In: ast.NotIn,
    ast.NotIn: ast.In,
}


class ComparisonOperator(Operator):
    """``<`` -> ``<=``, ``==`` -> ``!=`` and friends, one comparison at a time."""

    name = "comparison"

    def edits(self, node):
        if not isinstance(node, ast.Compare):
            return []
        out = []
        for i, op in enumerate(node.ops):
            new_op = _CMP_SWAP.get(type(op))
            if new_op is None:
                continue
            mutated = copy.deepcopy(node)
            mutated.ops[i] = new_op()
            out.append(Edit(self.name, node, ast.unparse(mutated)))
        return out


_ARITH_SWAP: dict[type, type] = {
    ast.Add: ast.Sub,
    ast.Sub: ast.Add,
    ast.Mult: ast.Div,
    ast.Div: ast.Mult,
    ast.FloorDiv: ast.Div,
    ast.Mod: ast.Mult,
    ast.Pow: ast.Mult,
}


class ArithmeticOperator(Operator):
    """``+`` -> ``-``, ``*`` -> ``/`` ... on binary operations and ``+=`` style statements."""

    name = "arithmetic"

    def edits(self, node):
        if isinstance(node, ast.BinOp):
            new_op = _ARITH_SWAP.get(type(node.op))
            if new_op is None:
                return []
            mutated = copy.deepcopy(node)
            mutated.op = new_op()
            return [Edit(self.name, node, ast.unparse(mutated))]
        if isinstance(node, ast.AugAssign):
            new_op = _ARITH_SWAP.get(type(node.op))
            if new_op is None:
                return []
            mutated = copy.deepcopy(node)
            mutated.op = new_op()
            return [Edit(self.name, node, ast.unparse(mutated), is_expr=False)]
        return []


class BooleanOperator(Operator):
    """``and`` <-> ``or``; drop ``not``."""

    name = "boolean"

    def edits(self, node):
        if isinstance(node, ast.BoolOp):
            mutated = copy.deepcopy(node)
            mutated.op = ast.Or() if isinstance(node.op, ast.And) else ast.And()
            return [Edit(self.name, node, ast.unparse(mutated))]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return [Edit(self.name, node, ast.unparse(node.operand))]
        return []


class ConstantOperator(Operator):
    """``n`` -> ``n + 1``, ``True`` <-> ``False``, ``"s"`` -> ``""`` (and ``""`` -> ``"MUTAGEN"``)."""

    name = "constant"

    def edits(self, node):
        if not isinstance(node, ast.Constant):
            return []
        v = node.value
        if isinstance(v, bool):
            new = not v
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            new = v + 1
        elif isinstance(v, str):
            new = "" if v else "MUTAGEN"
        elif isinstance(v, bytes):
            new = b"" if v else b"MUTAGEN"
        else:  # None, Ellipsis, complex
            return []
        return [Edit(self.name, node, repr(new))]


class ReturnOperator(Operator):
    """``return x`` -> ``return None``: catches tests that never check results."""

    name = "return"

    def edits(self, node):
        if not isinstance(node, ast.Return) or node.value is None:
            return []
        if isinstance(node.value, ast.Constant) and node.value.value is None:
            return []
        return [Edit(self.name, node.value, "None")]


class ConditionOperator(Operator):
    """``if c:`` -> ``if not c:`` (also ``while`` and conditional expressions)."""

    name = "condition"

    def edits(self, node):
        if isinstance(node, (ast.If, ast.While, ast.IfExp)):
            return [Edit(self.name, node.test, f"not ({ast.unparse(node.test)})")]
        return []


ALL_OPERATORS: list[Operator] = [
    ComparisonOperator(),
    ArithmeticOperator(),
    BooleanOperator(),
    ConstantOperator(),
    ReturnOperator(),
    ConditionOperator(),
]

OPERATORS_BY_NAME = {op.name: op for op in ALL_OPERATORS}
