"""Context builder: what the LLM sees for one module, within a token budget.

Parts: the module source; signatures and docstrings (no bodies) of functions
it imports from sibling modules; the existing test file; the targets
(surviving mutants as small diffs, or uncovered lines). When over budget it
drops, in order: dependency docstrings, then the oldest existing tests, then
targets beyond the first 10.
"""

from __future__ import annotations

import ast
import copy
from dataclasses import dataclass, field
from pathlib import Path

from mutagen.config import Target
from mutagen.mutation import Mutant


def estimate_tokens(text: str) -> int:
    return len(text) // 4 + 1


@dataclass
class Context:
    module_name: str
    module_path: str
    module_source: str
    dependencies: str  # signatures (+ docstrings) of imported sibling code
    existing_tests: str
    mutant_targets: list[Mutant] = field(default_factory=list)
    line_targets: list[tuple[int, str]] = field(default_factory=list)
    dropped: list[str] = field(default_factory=list)

    def tokens(self) -> int:
        return sum(estimate_tokens(x) for x in (
            self.module_source, self.dependencies, self.existing_tests,
            "\n".join(m.diff() for m in self.mutant_targets),
            "\n".join(t for _, t in self.line_targets),
        ))


# ---------------------------------------------------------------- dependencies
def _signature_stub(node: ast.AST, keep_doc: bool) -> ast.AST | None:
    """Copy of a def/class with bodies replaced by ``...`` (docstring optional)."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        if node.name.startswith("_") and not node.name.startswith("__"):
            return None
        new = copy.deepcopy(node)
        doc = ast.get_docstring(node) if keep_doc else None
        new.body = ([ast.Expr(ast.Constant(doc))] if doc else []) + [ast.Expr(ast.Constant(...))]
        return new
    if isinstance(node, ast.ClassDef):
        if node.name.startswith("_"):
            return None
        new = copy.deepcopy(node)
        body: list[ast.stmt] = []
        doc = ast.get_docstring(node) if keep_doc else None
        if doc:
            body.append(ast.Expr(ast.Constant(doc)))
        for child in node.body:
            stub = _signature_stub(child, keep_doc)
            if stub is not None:
                body.append(stub)
        new.body = body or [ast.Expr(ast.Constant(...))]
        return new
    return None


def _sibling_modules(target: Target, tree: ast.Module) -> list[Path]:
    """Files of the same top-level package that the module imports from."""
    root = target.repo / target.import_root
    pkg_parts = target.dotted_name.split(".")
    top = pkg_parts[0]
    found: list[Path] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom):
            continue
        if node.level:  # relative import
            base = pkg_parts[: len(pkg_parts) - node.level]
            if Path(target.module).name == "__init__.py":
                base = pkg_parts[: len(pkg_parts) - node.level + 1]
            mod = base + (node.module.split(".") if node.module else [])
        elif node.module and node.module.split(".")[0] == top:
            mod = node.module.split(".")
        else:
            continue
        candidates = [root.joinpath(*mod).with_suffix(".py"), root.joinpath(*mod, "__init__.py")]
        if not node.module:  # "from . import x" -> modules x
            candidates = [root.joinpath(*mod, a.name + ".py") for a in node.names]
        for c in candidates:
            if c.is_file() and c.resolve() != (target.repo / target.module).resolve() and c not in found:
                found.append(c)
    return found


def dependency_signatures(target: Target, source: str, keep_doc: bool = True) -> str:
    tree = ast.parse(source)
    chunks = []
    for path in _sibling_modules(target, tree):
        try:
            dep = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        stubs = [s for s in (_signature_stub(n, keep_doc) for n in dep.body) if s is not None]
        if stubs:
            rel = path.relative_to(target.repo).as_posix()
            chunks.append(f"# {rel}\n" + "\n\n".join(ast.unparse(s) for s in stubs))
    return "\n\n".join(chunks)


# ---------------------------------------------------------------- existing tests
def _drop_oldest_test(source: str) -> str | None:
    """Remove the first test function/class from a test file; None if none left."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    lines = source.splitlines(keepends=True)
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and (
            node.name.startswith("test") or node.name.startswith("Test")
        ):
            start = min([node.lineno] + [d.lineno for d in node.decorator_list]) - 1
            return "".join(lines[:start] + lines[node.end_lineno:])
    return None


def build_context(
    target: Target,
    module_source: str,
    extra_tests: list[str] | None = None,
    mutants: list[Mutant] | None = None,
    lines: list[tuple[int, str]] | None = None,
    budget: int = 12000,
    max_targets: int = 10,
) -> Context:
    existing = ""
    if target.test_file and (target.repo / target.test_file).is_file():
        existing = (target.repo / target.test_file).read_text(encoding="utf-8")
    if extra_tests:
        existing += "\n\n# --- tests already accepted by MutaGen ---\n" + "\n\n".join(extra_tests)
    ctx = Context(
        module_name=target.dotted_name,
        module_path=target.module,
        module_source=module_source,
        dependencies=dependency_signatures(target, module_source, keep_doc=True),
        existing_tests=existing,
        mutant_targets=list(mutants or []),
        line_targets=list(lines or []),
    )
    if ctx.tokens() > budget and ctx.dependencies:
        ctx.dependencies = dependency_signatures(target, module_source, keep_doc=False)
        ctx.dropped.append("dependency docstrings")
    n = 0
    while ctx.tokens() > budget:
        shorter = _drop_oldest_test(ctx.existing_tests)
        if shorter is None:
            break
        ctx.existing_tests, n = shorter, n + 1
    if n:
        ctx.dropped.append(f"{n} oldest existing tests")
    if ctx.tokens() > budget:
        if len(ctx.mutant_targets) > max_targets:
            ctx.mutant_targets = ctx.mutant_targets[:max_targets]
            ctx.dropped.append(f"mutants beyond the first {max_targets}")
        if len(ctx.line_targets) > max_targets:
            ctx.line_targets = ctx.line_targets[:max_targets]
            ctx.dropped.append(f"lines beyond the first {max_targets}")
    return ctx
