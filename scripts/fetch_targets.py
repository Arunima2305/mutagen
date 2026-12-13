"""Clone the evaluation libraries at their pinned commits and prepare them.

    python scripts/fetch_targets.py [--targets targets.toml] [--root targets] [--no-install]

Prepare steps (from targets.toml):
  { resolve_symlinks = true }       replace git symlinks checked out as text files by copies (Windows)
  { write = "path", content = "" }  write a file, e.g. a version module normally generated at install
Extra test dependencies (``pip``) are installed into the current interpreter.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mutagen.config import load_targets  # noqa: E402


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(spec, root: Path) -> Path:
    repo = root / spec.name
    if not (repo / ".git").exists():
        repo.mkdir(parents=True, exist_ok=True)
        git("init", "-q", cwd=repo)
        git("remote", "add", "origin", spec.url, cwd=repo)
    head = git("rev-parse", "HEAD", cwd=repo) if _has_head(repo) else ""
    if head != spec.commit:
        git("fetch", "-q", "--depth", "1", "origin", spec.commit, cwd=repo)
        git("checkout", "-q", "--force", spec.commit, cwd=repo)
    return repo


def _has_head(repo: Path) -> bool:
    return subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=repo, capture_output=True).returncode == 0


def prepare(spec, repo: Path) -> None:
    for step in spec.prepare:
        if step.get("resolve_symlinks"):
            for line in git("ls-files", "-s", cwd=repo).splitlines():
                mode, _, _, path = line.split(maxsplit=3)
                p = repo / path
                if mode == "120000" and p.is_file() and not p.is_symlink():
                    src = (p.parent / p.read_text(encoding="utf-8").strip()).resolve()
                    if src.is_file():
                        p.write_bytes(src.read_bytes())
        if "write" in step:
            (repo / step["write"]).write_text(step.get("content", ""), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--targets", default=str(ROOT / "targets.toml"))
    ap.add_argument("--root", default=str(ROOT / "targets"))
    ap.add_argument("--no-install", action="store_true", help="skip pip install of test dependencies")
    args = ap.parse_args()
    specs = load_targets(Path(args.targets))
    deps: list[str] = []
    for spec in specs:
        repo = fetch(spec, Path(args.root))
        prepare(spec, repo)
        deps += spec.pip
        print(f"{spec.name:16s} {spec.commit[:10]}  {spec.license}")
    if deps and not args.no_install:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", *sorted(set(deps))], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
