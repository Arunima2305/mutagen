"""Target description: which repository, which module, how to run its tests."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath


@dataclass
class Target:
    """One module of one repository, plus what is needed to run its suite."""

    repo: Path
    module: str  # repo-relative posix path of the module under test
    import_root: str = "."  # directory put on PYTHONPATH (e.g. "src")
    test_dir: str = "tests"
    test_file: str | None = None  # existing test file for this module (context)
    pytest_args: list[str] = field(default_factory=list)  # extra args for suite runs
    suite: list[str] = field(default_factory=list)  # paths collected for the suite
    name: str = ""

    def __post_init__(self) -> None:
        self.repo = Path(self.repo).resolve()
        if not self.suite:
            self.suite = [self.test_dir]
        self.module = PurePosixPath(self.module.replace("\\", "/")).as_posix()
        if not self.name:
            self.name = self.repo.name

    @property
    def module_stem(self) -> str:
        return PurePosixPath(self.module).stem

    @property
    def dotted_name(self) -> str:
        """Import path of the module, e.g. ``semver.version``."""
        rel = PurePosixPath(self.module)
        root = PurePosixPath(self.import_root)
        if str(root) not in ("", "."):
            rel = rel.relative_to(root)
        parts = list(rel.with_suffix("").parts)
        if parts[-1] == "__init__":
            parts.pop()
        return ".".join(parts)

    @property
    def output_test_path(self) -> str:
        return f"{self.test_dir}/test_{self.module_stem}_mutagen.py"

    @property
    def candidate_test_path(self) -> str:
        return f"{self.test_dir}/test_{self.module_stem}_mutagen_candidate.py"


def detect_target(repo: Path, module: str, **overrides) -> Target:
    """Build a Target with sensible defaults guessed from the repository layout."""
    repo = Path(repo).resolve()
    module = module.replace("\\", "/")
    mod_path = Path(module)
    if mod_path.is_absolute():
        module = mod_path.resolve().relative_to(repo).as_posix()
    if not (repo / module).is_file():
        raise FileNotFoundError(f"module not found: {repo / module}")
    if overrides.get("import_root") is None:
        overrides["import_root"] = "src" if module.startswith("src/") else "."
    if overrides.get("test_dir") is None:
        for cand in ("tests", "test", "testing"):
            if (repo / cand).is_dir():
                overrides["test_dir"] = cand
                break
        else:
            raise FileNotFoundError("no test directory found; pass --test-dir")
    if overrides.get("test_file") is None:
        stem = Path(module).stem
        for cand in (repo / overrides["test_dir"]).rglob(f"test_{stem}.py"):
            overrides["test_file"] = cand.relative_to(repo).as_posix()
            break
    clean = {k: v for k, v in overrides.items() if v is not None}
    return Target(repo=repo, module=module, **clean)


@dataclass
class TargetSpec:
    """An entry of targets.toml: a library and the modules evaluated in it."""

    name: str
    url: str
    commit: str
    license: str
    import_root: str
    test_dir: str
    modules: list[dict]
    pytest_args: list[str] = field(default_factory=list)
    suite: list[str] = field(default_factory=list)
    prepare: list[dict] = field(default_factory=list)
    pip: list[str] = field(default_factory=list)

    def targets(self, root: Path) -> list[Target]:
        repo = Path(root) / self.name
        return [
            Target(
                repo=repo,
                module=m["path"],
                import_root=self.import_root,
                test_dir=self.test_dir,
                test_file=m.get("test_file"),
                pytest_args=list(self.pytest_args),
                suite=list(self.suite),
                name=f"{self.name}:{PurePosixPath(m['path']).stem}",
            )
            for m in self.modules
        ]


def load_targets(path: Path) -> list[TargetSpec]:
    data = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    return [TargetSpec(name=name, **spec) for name, spec in data.get("target", {}).items()]
