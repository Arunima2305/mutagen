"""Generator: prompt the LLM, pull out one Python code block, split it into tests.

Only this module talks to the LLM. Each call is recorded through ``on_call``
(the loop sends it to the run store).
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from typing import Callable

from mutagen import prompts
from mutagen.context import Context
from mutagen.llm import LLMError, Provider, Reply

_BLOCK = re.compile(r"```(?:python|py|Python)?[ \t]*\r?\n(.*?)```", re.DOTALL)


def extract_code(text: str) -> str | None:
    """Return the first Python code block that parses (or the whole reply if it parses)."""
    blocks = _BLOCK.findall(text)
    if not blocks and "```" in text:  # unterminated block, e.g. reply truncated
        blocks = [text.split("```", 1)[1].split("\n", 1)[-1]]
    for block in sorted(blocks, key=len, reverse=True):
        try:
            ast.parse(block)
            return block.strip() + "\n"
        except SyntaxError:
            continue
    if not blocks:
        try:
            ast.parse(text)
            return text.strip() + "\n" if text.strip() else None
        except SyntaxError:
            return None
    return None


@dataclass
class Candidate:
    name: str  # test function or class name
    code: str  # a complete test module: shared header + this one test
    origin: str  # initial | target | coverage | repair | single_shot


def _is_test(node: ast.stmt) -> bool:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return node.name.startswith("test")
    if isinstance(node, ast.ClassDef):
        return node.name.startswith("Test")
    return False


def _is_main_guard(node: ast.stmt) -> bool:
    return isinstance(node, ast.If) and "__main__" in ast.unparse(node.test)


def split_into_tests(code: str, origin: str) -> list[Candidate]:
    """One candidate per top-level test function/class, each with the shared header.

    The header is every other top-level statement (imports, helpers, fixtures,
    constants) in source order, so each candidate is a self-contained module.
    """
    tree = ast.parse(code)
    lines = code.splitlines(keepends=True)

    def src(node: ast.stmt) -> str:
        start = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])]) - 1
        return "".join(lines[start:node.end_lineno])

    header = [src(n) for n in tree.body if not _is_test(n) and not _is_main_guard(n)]
    head = "\n".join(h.rstrip("\n") + "\n" for h in header)
    out, seen = [], set()
    for node in tree.body:
        if _is_test(node) and node.name not in seen:
            seen.add(node.name)
            out.append(Candidate(node.name, f"{head}\n\n{src(node)}".lstrip("\n"), origin))
    return out


class Generator:
    def __init__(self, provider: Provider, on_call: Callable[[str, Reply | None, str], None] | None = None):
        self.provider = provider
        self.round = 0  # set by the loop; recorded with each call
        self.on_call = on_call or (lambda kind, reply, error: None)

    def _ask(self, kind: str, prompt: str) -> str | None:
        try:
            reply = self.provider.complete(prompt, prompts.SYSTEM)
        except LLMError as e:
            self.on_call(kind, None, str(e))
            return None
        self.on_call(kind, reply, "")
        return reply.text

    def generate(self, ctx: Context, mode: str) -> tuple[str | None, str]:
        """Returns (code or None, raw reply). ``mode``: initial | target | coverage."""
        prompt = {
            "initial": prompts.initial_prompt,
            "single_shot": prompts.initial_prompt,
            "target": prompts.target_prompt,
            "coverage": prompts.coverage_prompt,
        }[mode](ctx)
        text = self._ask(mode, prompt)
        if text is None:
            return None, ""
        return extract_code(text), text

    def repair(self, ctx: Context, code: str, error: str) -> str | None:
        text = self._ask("repair", prompts.repair_prompt(ctx, code, error))
        return extract_code(text) if text else None
