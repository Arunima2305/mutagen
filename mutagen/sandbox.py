"""Sandbox runner: run pytest in an isolated process and read its JUnit XML.

Two implementations share one interface:

* ``DockerRunner``: ``docker run`` with no network, a non-root user, memory
  and CPU limits; the workspace is the only writable mount.
* ``SubprocessRunner``: fallback without Docker, a subprocess in the
  temporary workspace with a timeout.

Results always come from the JUnit XML report, never from console text.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
import uuid
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

PLUGIN_DIR = Path(__file__).parent / "_plugin"


@dataclass
class CaseResult:
    name: str  # "<classname>::<name>" from the JUnit report
    outcome: str  # passed | failed | error | skipped
    message: str = ""
    time: float = 0.0


@dataclass
class PytestResult:
    returncode: int
    timed_out: bool
    duration: float
    cases: list[CaseResult] = field(default_factory=list)
    output_tail: str = ""  # kept for humans in reports, never parsed

    @property
    def failed(self) -> list[CaseResult]:
        return [c for c in self.cases if c.outcome in ("failed", "error")]

    @property
    def passed(self) -> list[CaseResult]:
        return [c for c in self.cases if c.outcome == "passed"]

    @property
    def collection_error(self) -> bool:
        """pytest could not import or collect the tests."""
        if self.returncode in (2, 3, 4) and not self.passed:
            return True
        return any(c.outcome == "error" and "collect" in c.message.lower() for c in self.cases)

    @property
    def all_passed(self) -> bool:
        return not self.timed_out and self.returncode == 0 and bool(self.passed) and not self.failed

    def first_error(self, limit: int = 3000) -> str:
        for c in self.failed:
            return f"{c.name}: {c.message}"[:limit]
        if self.timed_out:
            return "timed out"
        return self.output_tail[-limit:]


def parse_junit(path: Path) -> list[CaseResult]:
    if not path.exists():
        return []
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError:
        return []
    cases = []
    for tc in root.iter("testcase"):
        name = f"{tc.get('classname', '')}::{tc.get('name', '')}"
        outcome, message = "passed", ""
        for child in tc:
            if child.tag in ("failure", "error", "skipped"):
                outcome = {"failure": "failed", "error": "error", "skipped": "skipped"}[child.tag]
                message = (child.get("message") or "") + "\n" + (child.text or "")
                break
        cases.append(CaseResult(name, outcome, message.strip(), float(tc.get("time") or 0)))
    return cases


class Runner:
    """Run ``python -m pytest <args>`` with ``cwd`` = workspace."""

    name = "base"

    def run(self, workspace: Path, args: list[str], env: dict[str, str], timeout: float) -> PytestResult:
        rel = f".mutagen/junit-{uuid.uuid4().hex}.xml"
        (workspace / ".mutagen").mkdir(exist_ok=True)
        full = ["-m", "pytest", "-p", "mutagen_pytest_plugin", "-p", "no:cacheprovider",
                "-o", "addopts=", "-o", "junit_family=xunit2", "-q", "--rootdir", ".",
                f"--junitxml={rel}", *args]
        start = time.perf_counter()
        rc, timed_out, out = self._exec(workspace, full, env, timeout)
        duration = time.perf_counter() - start
        junit = workspace / rel
        cases = parse_junit(junit)
        junit.unlink(missing_ok=True)
        return PytestResult(rc, timed_out, duration, cases, out[-4000:])

    def _exec(self, workspace, args, env, timeout) -> tuple[int, bool, str]:  # pragma: no cover
        raise NotImplementedError


def _base_env(import_root: str) -> dict[str, str]:
    return {
        "PYTHONDONTWRITEBYTECODE": "1",  # mutants must never be served from stale .pyc files
        "PYTHONHASHSEED": "0",
        "PYTHONIOENCODING": "utf-8",
        "COVERAGE_CORE": "ctrace",
    }


class SubprocessRunner(Runner):
    name = "subprocess"

    def __init__(self, python: str | None = None):
        self.python = python or sys.executable

    def env_for(self, workspace: Path, import_root: str) -> dict[str, str]:
        env = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "COV_CORE", "MUTAGEN_"))}
        env.update(_base_env(import_root))
        root = (workspace / import_root).resolve()
        env["PYTHONPATH"] = os.pathsep.join([str(root), str(PLUGIN_DIR)])
        return env

    def path_in_sandbox(self, workspace: Path, rel: str) -> str:
        return str((workspace / rel).resolve())

    def _exec(self, workspace, args, env, timeout):
        flags = subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
        proc = subprocess.Popen(
            [self.python, *args], cwd=workspace, env=env, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, creationflags=flags,
            start_new_session=os.name != "nt",
        )
        try:
            out, _ = proc.communicate(timeout=timeout)
            return proc.returncode, False, out.decode("utf-8", "replace")
        except subprocess.TimeoutExpired:
            _kill_tree(proc)
            out, _ = proc.communicate()
            return -9, True, out.decode("utf-8", "replace")


def _kill_tree(proc: subprocess.Popen) -> None:
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
    else:
        import signal

        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    proc.kill()


class DockerRunner(Runner):
    """Each run is a fresh container: --network none, non-root, resource limits.

    The image must contain Python, pytest, coverage and the target's test
    dependencies (see docker/Dockerfile). The workspace is mounted at /work
    and the plugin directory read-only at /mutagen_plugin.
    """

    name = "docker"

    def __init__(self, image: str = "mutagen-sandbox:latest", memory: str = "1g", cpus: str = "1"):
        self.image, self.memory, self.cpus = image, memory, cpus

    @staticmethod
    def available() -> bool:
        if not shutil.which("docker"):
            return False
        try:
            return subprocess.run(["docker", "info"], capture_output=True, timeout=20).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False

    def env_for(self, workspace: Path, import_root: str) -> dict[str, str]:
        env = _base_env(import_root)
        env["PYTHONPATH"] = f"/work/{import_root}:/mutagen_plugin"
        return env

    def path_in_sandbox(self, workspace: Path, rel: str) -> str:
        return f"/work/{rel}"

    def _exec(self, workspace, args, env, timeout):
        name = f"mutagen-{uuid.uuid4().hex[:12]}"
        cmd = ["docker", "run", "--rm", "--name", name, "--network", "none", "--user", "1000:1000",
               "--memory", self.memory, "--cpus", self.cpus, "--pids-limit", "256",
               "--security-opt", "no-new-privileges", "--cap-drop", "ALL",
               "-v", f"{Path(workspace).resolve()}:/work", "-v", f"{PLUGIN_DIR.resolve()}:/mutagen_plugin:ro",
               "-w", "/work"]
        for k, v in env.items():
            cmd += ["-e", f"{k}={v}"]
        cmd += [self.image, "python", *args]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        try:
            out, _ = proc.communicate(timeout=timeout + 10)  # container start-up allowance
            return proc.returncode, False, out.decode("utf-8", "replace")
        except subprocess.TimeoutExpired:
            subprocess.run(["docker", "kill", name], capture_output=True)
            proc.kill()
            out, _ = proc.communicate()
            return -9, True, out.decode("utf-8", "replace")


def make_runner(kind: str = "auto", image: str = "mutagen-sandbox:latest") -> Runner:
    if kind == "docker" or (kind == "auto" and DockerRunner.available()):
        return DockerRunner(image)
    return SubprocessRunner()
