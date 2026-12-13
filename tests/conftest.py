from pathlib import Path

import pytest

collect_ignore = ["fixtures"]

TOY = Path(__file__).parent / "fixtures" / "toyrepo"


@pytest.fixture
def toy_target():
    from mutagen.config import Target

    return Target(repo=TOY, module="src/toy/calc.py", import_root="src", test_dir="tests",
                  test_file="tests/test_calc.py")


@pytest.fixture
def toy_session(toy_target):
    from mutagen.sandbox import SubprocessRunner
    from mutagen.session import MutationSession

    with MutationSession(toy_target, SubprocessRunner(), workers=2, max_mutants=None) as s:
        s.run_baseline()
        yield s
