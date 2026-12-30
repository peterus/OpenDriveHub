import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import sc  # noqa: E402

DESIGN = sc.DESIGN


def run_script(commands: list) -> list:
    """Run commands on the saved design in one session; the result of each command."""
    return sc.run(commands, design=DESIGN)


@pytest.fixture(scope="session")
def build_problems() -> list[str]:
    """Generate build.json, build and save the design once per session; what is wrong with it."""
    subprocess.run([sys.executable, HERE / "build.py"], check=True, cwd=HERE)
    return sc.build()


@pytest.fixture(scope="session")
def design(request) -> Path:
    """The saved design. PREBUILT=1 takes case_v2.json as it is, so several test processes can run side
    by side after one build (tests/run_all.sh)."""
    if not os.environ.get("PREBUILT"):
        request.getfixturevalue("build_problems")
    return DESIGN
