"""Mutation engine: find every mutation point of a module and build mutants.

Mutants are produced by splicing replacement text into the original source at
the node's exact span, so the rest of the file stays byte-for-byte identical.
Every mutant is re-parsed; mutants that fail to parse, or that parse to the
same AST as the original or as an earlier mutant, are dropped.
"""

from __future__ import annotations

import ast
import hashlib
import random
from dataclasses import asdict, dataclass

from mutagen.mutation.operators import ALL_OPERATORS, Edit, Operator


@dataclass(frozen=True)
class Mutant:
    id: str
    file: str  # repo-relative path
    line: int
    col: int
    end_line: int
    end_col: int
    operator: str
    original: str  # original source lines (lines line..end_line)
    mutated: str  # same lines after the mutation
    stmt_line: int = 0  # first line of the enclosing statement (incl. decorators)
    _start: int = 0  # byte offsets of the replaced span in the file
    _end: int = 0
    _replacement: str = ""

    def apply(self, source: str) -> str:
        """Return ``source`` with this mutant applied."""
        data = source.encode("utf-8")
        return (data[: self._start] + self._replacement.encode("utf-8") + data[self._end :]).decode("utf-8")

    def diff(self) -> str:
        minus = "\n".join("- " + ln for ln in self.original.splitlines())
        plus = "\n".join("+ " + ln for ln in self.mutated.splitlines())
        return f"{minus}\n{plus}"

    def short(self) -> str:
        orig = " ".join(self.original.split())
        mut = " ".join(self.mutated.split())
        return f"line {self.line} ({self.operator}): `{orig}` -> `{mut}`"

    def to_dict(self) -> dict:
        d = asdict(self)
        for k in ("_start", "_end", "_replacement"):
            d.pop(k)
        return d


def _line_offsets(data: bytes) -> list[int]:
    offsets = [0]
    for i, b in enumerate(data):
        if b == 0x0A:
            offsets.append(i + 1)
    return offsets


_TYPING_GENERICS = {"Literal", "Annotated", "Optional", "Union", "Callable", "TypeVar", "Final", "ClassVar"}


def _typing_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


def _skip_nodes(tree: ast.Module) -> set[int]:
    """ids of nodes that must not be mutated.

    Mutating these produces mutants that are equivalent or meaningless by
    construction: docstrings, type annotations, ``__all__``/``__version__``,
    ``if TYPE_CHECKING`` and ``if __name__ == "__main__"`` blocks, f-string
    internals and ``match`` patterns.
    """
    skip: set[int] = set()

    def mark(node: ast.AST) -> None:
        for sub in ast.walk(node):
            skip.add(id(sub))

    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
                mark(body[0])
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.returns is not None:
                mark(node.returns)
            args = node.args
            for a in args.posonlyargs + args.args + args.kwonlyargs + [args.vararg, args.kwarg]:
                if a is not None and a.annotation is not None:
                    mark(a.annotation)
        if isinstance(node, ast.AnnAssign):
            mark(node.annotation)
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            names = {t.id for t in targets if isinstance(t, ast.Name)}
            if names & {"__all__", "__version__", "__slots__", "__author__", "__license__", "__copyright__"}:
                mark(node)
        elif isinstance(node, ast.If):
            test = ast.unparse(node.test)
            if test in ("TYPE_CHECKING", "typing.TYPE_CHECKING") or test.replace("'", '"') == '__name__ == "__main__"':
                mark(node)
        elif isinstance(node, ast.JoinedStr):
            for child in ast.iter_child_nodes(node):  # f-string internals; the f-string itself stays mutable
                mark(child)
        elif isinstance(node, ast.Subscript) and _typing_name(node.value) in _TYPING_GENERICS:
            mark(node)  # Literal["a", "b"], Optional[int]: type-level, not behaviour
        elif isinstance(node, ast.match_case):
            mark(node.pattern)
        elif isinstance(node, (ast.Import, ast.ImportFrom, ast.Global, ast.Nonlocal)):
            mark(node)
    return skip


def _statement_lines(tree: ast.AST) -> dict[int, int]:
    """Map id(node) -> first line of its innermost enclosing statement.

    Coverage records statement lines, while a mutated expression may sit on a
    continuation line; test selection uses the statement's first line.
    """
    out: dict[int, int] = {}

    def visit(node: ast.AST, stmt_line: int) -> None:
        if isinstance(node, ast.stmt):
            stmt_line = node.lineno
            decos = getattr(node, "decorator_list", None)
            if decos:
                stmt_line = min([stmt_line] + [d.lineno for d in decos])
        out[id(node)] = stmt_line
        for child in ast.iter_child_nodes(node):
            visit(child, stmt_line)

    visit(tree, 1)
    return out


def _walk_in_order(tree: ast.AST):
    """Depth-first, source-ordered traversal (deterministic)."""
    stack = [tree]
    while stack:
        node = stack.pop()
        yield node
        children = list(ast.iter_child_nodes(node))
        children.sort(key=lambda n: (getattr(n, "lineno", 0), getattr(n, "col_offset", 0)), reverse=True)
        stack.extend(children)


def generate_mutants(
    source: str,
    file: str,
    operators: list[Operator] | None = None,
    max_mutants: int | None = None,
    seed: int = 0,
) -> list[Mutant]:
    """Return the mutants of ``source``.

    When there are more than ``max_mutants`` a deterministic random sample of
    that size is returned (same seed, same sample), sorted by position.
    """
    operators = operators if operators is not None else ALL_OPERATORS
    tree = ast.parse(source)
    data = source.encode("utf-8")
    offsets = _line_offsets(data)
    lines = source.splitlines()
    skip = _skip_nodes(tree)
    stmt_lines = _statement_lines(tree)
    seen: set[tuple] = set()
    mutants: list[Mutant] = []

    for node in _walk_in_order(tree):
        if id(node) in skip:
            continue
        for op in operators:
            for edit in op.edits(node):
                m = _build(edit, file, data, offsets, lines, skip, stmt_lines)
                if m is None:
                    continue
                try:
                    if edit.is_expr:
                        new_dump = ast.dump(ast.parse(edit.replacement, mode="eval").body)
                    else:
                        new_dump = ast.dump(ast.parse(edit.replacement).body[0])
                    ast.parse(m.apply(source))  # the whole mutated file must still parse
                except SyntaxError:
                    continue
                if new_dump == ast.dump(edit.node):
                    continue  # no-op mutation
                key = (m._start, m._end, new_dump)
                if key in seen:  # same edit produced by two operators
                    continue
                seen.add(key)
                mutants.append(m)

    mutants.sort(key=lambda m: (m.line, m.col, m.operator, m.mutated))
    if max_mutants is not None and len(mutants) > max_mutants:
        mutants = random.Random(seed).sample(mutants, max_mutants)
        mutants.sort(key=lambda m: (m.line, m.col, m.operator, m.mutated))
    return mutants


def _build(edit: Edit, file: str, data: bytes, offsets: list[int], lines: list[str], skip: set[int],
           stmt_lines: dict[int, int]) -> Mutant | None:
    node = edit.node
    if id(node) in skip or not hasattr(node, "end_lineno") or node.end_lineno is None:
        return None
    start = offsets[node.lineno - 1] + node.col_offset
    end = offsets[node.end_lineno - 1] + node.end_col_offset
    repl = f"({edit.replacement})" if edit.is_expr else edit.replacement
    # Snippets: the full original lines and the same lines after the edit.
    block_start = offsets[node.lineno - 1]
    block_end = offsets[node.end_lineno] if node.end_lineno < len(offsets) else len(data)
    block = data[block_start:block_end]
    mutated_block = block[: start - block_start] + repl.encode("utf-8") + block[end - block_start :]
    original = block.decode("utf-8").rstrip("\r\n")
    mutated = mutated_block.decode("utf-8").rstrip("\r\n")
    key = f"{file}:{node.lineno}:{node.col_offset}:{node.end_lineno}:{node.end_col_offset}:{edit.operator}:{edit.replacement}"
    mid = hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]
    return Mutant(
        id=mid,
        file=file,
        line=node.lineno,
        col=node.col_offset,
        end_line=node.end_lineno,
        end_col=node.end_col_offset,
        operator=edit.operator,
        original=original,
        mutated=mutated,
        stmt_line=min(stmt_lines.get(id(node), node.lineno), node.lineno),
        _start=start,
        _end=end,
        _replacement=repl,
    )
