"""pytest plugin loaded inside the sandbox with ``-p mutagen_pytest_plugin``.

Standalone on purpose (imports only pytest and coverage) so it can be mounted
into a container without the rest of MutaGen. Controlled by env variables:

MUTAGEN_COV_FILE   absolute path of the module to measure
MUTAGEN_COV_OUT    where to write {"lines": {line: [nodeid, ...]}, "statements": [...]}
MUTAGEN_SELECT     JSON file with a list of node ids to keep; others are deselected
MUTAGEN_EXCLUDE    JSON file with a list of node ids to drop
MUTAGEN_SHUFFLE    integer seed; shuffles the test order
"""

from __future__ import annotations

import json
import os
import random

import pytest

_COV = None
_COV_FILE = os.environ.get("MUTAGEN_COV_FILE")
_COV_OUT = os.environ.get("MUTAGEN_COV_OUT")

if _COV_FILE and _COV_OUT:
    # Per-test dynamic contexts need the ctrace core: sys.monitoring disables
    # a line after its first hit, so later tests would not be recorded.
    os.environ["COVERAGE_CORE"] = "ctrace"
    import coverage

    _COV = coverage.Coverage(data_file=None, include=[_COV_FILE], config_file=False, branch=False)
    _COV.start()  # anything executed before the first test is context "" (import time)


def _read_ids(var: str) -> set[str] | None:
    path = os.environ.get(var)
    if not path:
        return None
    with open(path, encoding="utf-8") as f:
        return set(json.load(f))


def pytest_collection_modifyitems(session, config, items):
    keep_ids = _read_ids("MUTAGEN_SELECT")
    drop_ids = _read_ids("MUTAGEN_EXCLUDE") or set()
    if keep_ids is not None or drop_ids:
        keep, dropped = [], []
        for item in items:
            ok = (keep_ids is None or item.nodeid in keep_ids) and item.nodeid not in drop_ids
            (keep if ok else dropped).append(item)
        if dropped:
            config.hook.pytest_deselected(items=dropped)
        items[:] = keep
    seed = os.environ.get("MUTAGEN_SHUFFLE")
    if seed:
        random.Random(int(seed)).shuffle(items)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_protocol(item, nextitem):
    if _COV is not None:
        _COV.switch_context(item.nodeid)
    yield
    if _COV is not None:
        _COV.switch_context("")


def pytest_unconfigure(config):
    if _COV is None:
        return
    _COV.stop()
    data = _COV.get_data()
    target = os.path.normcase(os.path.abspath(_COV_FILE))
    lines: dict[str, list[str]] = {}
    statements: list[int] = []
    for fname in data.measured_files():
        if os.path.normcase(os.path.abspath(fname)) == target:
            for lineno, ctxs in data.contexts_by_lineno(fname).items():
                lines[str(lineno)] = sorted(set(ctxs))
            statements = sorted(_COV.analysis2(fname)[1])
    if not statements:
        try:
            statements = sorted(_COV.analysis2(_COV_FILE)[1])
        except Exception:  # module never imported
            statements = []
    with open(_COV_OUT, "w", encoding="utf-8") as f:
        json.dump({"lines": lines, "statements": statements}, f)
