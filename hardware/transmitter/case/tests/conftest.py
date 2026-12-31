import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import sc  # noqa: E402

DESIGN = sc.DESIGN


def geometry() -> Path:
    """The finished bodies of the saved design as STEP. Opening the design rebuilds its 800 features (one
    minute), opening this takes 5 seconds. Made once for each state of case.json."""
    key = hashlib.sha256(DESIGN.read_bytes()).hexdigest()[:16]
    step = Path(tempfile.gettempdir()) / f"odh-case-{key}.step"
    if not step.exists():
        with tempfile.TemporaryDirectory() as tmp:
            new = Path(tmp) / "case.step"
            sc.run([{"command": "file.export", "params": {"path": str(new)}}], design=DESIGN)
            part = step.with_suffix(f".{os.getpid()}")
            part.write_bytes(new.read_bytes())
            part.replace(step)
    return step


def run_script(commands: list, history: bool = False) -> list:
    """Run commands on the case in one session; the result of each command. `history`: on the design with
    its parameters instead of the finished bodies."""
    return sc.run(commands, design=DESIGN if history else geometry())


@pytest.fixture(scope="session")
def build_problems() -> list[str]:
    """Generate build.json, build and save the design once per session; what is wrong with it."""
    subprocess.run([sys.executable, HERE / "build.py"], check=True, cwd=HERE)
    return sc.build()


@pytest.fixture(scope="session")
def design(request) -> Path:
    """The saved design. PREBUILT=1 takes case.json as it is, so several test processes can run side
    by side after one build (tests/run_all.sh)."""
    if not os.environ.get("PREBUILT"):
        request.getfixturevalue("build_problems")
    return DESIGN
