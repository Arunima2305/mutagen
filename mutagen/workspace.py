"""A throwaway copy of the target repository where mutants and candidate tests live.

The original repository is never written to by mutation or filtering; only
``mutagen improve`` writes its single output test file there at the end.
"""

from __future__ import annotations

import json
import shutil
import tempfile
from pathlib import Path

from mutagen.config import Target
from mutagen.mutation import Mutant
from mutagen.sandbox import PytestResult, Runner

_IGNORE = shutil.ignore_patterns(
    ".git", ".hg", ".venv", "venv", ".tox", ".nox", "__pycache__", "*.pyc", ".mypy_cache",
    ".pytest_cache", ".ruff_cache", "node_modules", "build", "dist", "*.egg-info", ".mutagen*",
    "site", "htmlcov", ".coverage*",
)


class Workspace:
    def __init__(self, target: Target, runner: Runner, base_dir: Path | None = None):
        self.target = target
        self.runner = runner
        self.root = Path(tempfile.mkdtemp(prefix="mutagen-ws-", dir=base_dir))
        shutil.copytree(target.repo, self.root, ignore=_IGNORE, dirs_exist_ok=True, symlinks=False)
        (self.root / ".mutagen").mkdir(exist_ok=True)
        self.module_path = self.root / target.module
        self.original_source = self.module_path.read_text(encoding="utf-8")
        self._mutated = False

    # -- module ----------------------------------------------------------
    def apply(self, mutant: Mutant) -> None:
        self.module_path.write_text(mutant.apply(self.original_source), encoding="utf-8", newline="")
        self._mutated = True

    def restore(self) -> None:
        if self._mutated:
            self.module_path.write_text(self.original_source, encoding="utf-8", newline="")
            self._mutated = False

    # -- test files ------------------------------------------------------
    def write(self, rel: str, text: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def remove(self, rel: str) -> None:
        (self.root / rel).unlink(missing_ok=True)

    # -- running -----------------------------------------------------------
    def pytest(
        self,
        args: list[str],
        timeout: float,
        select: list[str] | None = None,
        exclude: list[str] | None = None,
        coverage: bool = False,
        shuffle: int | None = None,
    ) -> tuple[PytestResult, dict | None]:
        """Run pytest; returns the result and, with ``coverage``, the coverage map."""
        env = self.runner.env_for(self.root, self.target.import_root)
        meta = self.root / ".mutagen"
        if select is not None:
            (meta / "select.json").write_text(json.dumps(sorted(select)), encoding="utf-8")
            env["MUTAGEN_SELECT"] = self.runner.path_in_sandbox(self.root, ".mutagen/select.json")
        if exclude:
            (meta / "exclude.json").write_text(json.dumps(sorted(exclude)), encoding="utf-8")
            env["MUTAGEN_EXCLUDE"] = self.runner.path_in_sandbox(self.root, ".mutagen/exclude.json")
        cov_out = meta / "cov.json"
        if coverage:
            cov_out.unlink(missing_ok=True)
            env["MUTAGEN_COV_FILE"] = self.runner.path_in_sandbox(self.root, self.target.module)
            env["MUTAGEN_COV_OUT"] = self.runner.path_in_sandbox(self.root, ".mutagen/cov.json")
        if shuffle is not None:
            env["MUTAGEN_SHUFFLE"] = str(shuffle)
        result = self.runner.run(self.root, args, env, timeout)
        cov = None
        if coverage and cov_out.exists():
            cov = json.loads(cov_out.read_text(encoding="utf-8"))
        return result, cov

    def cleanup(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)
