import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

HERE = Path(__file__).resolve().parent.parent
SK = Path.home() / ".claude/skills/solidcraft-checking/scripts"
DESIGN = HERE / "case_v2.json"
sys.path.insert(0, str(HERE))


def run_script(commands: list) -> list:
    """Run commands on the saved design in one session; the result of each command."""
    with TemporaryDirectory() as tmp:
        script = Path(tmp) / "s.json"
        script.write_text(json.dumps({"commands": commands}))
        done = subprocess.run(["solidcraft-cli", "run", script, "--in", DESIGN, "--results"],
                              capture_output=True, text=True)
    assert done.returncode == 0, done.stderr[-2000:]
    return json.loads(done.stdout)


@pytest.fixture(scope="session")
def build_report() -> str:
    """Generate build.json, build and save the design once per session; run.py's report."""
    subprocess.run([sys.executable, HERE / "build.py"], check=True, cwd=HERE)
    done = subprocess.run([sys.executable, SK / "run.py", HERE / "build.json", "--save", DESIGN],
                          capture_output=True, text=True, cwd=HERE)
    assert done.returncode == 0, done.stdout[-2000:] + done.stderr[-2000:]
    return done.stdout


@pytest.fixture(scope="session")
def design(request) -> Path:
    """The saved design. PREBUILT=1 takes case_v2.json as it is, so several test processes can run side
    by side after one build (tests/run_all.sh)."""
    if not os.environ.get("PREBUILT"):
        request.getfixturevalue("build_report")
    return DESIGN


@pytest.fixture(scope="session")
def bodies(design) -> dict:
    """Measured bodies of the default design, by name."""
    inspection = run_script([{"command": "document.inspect", "params": {"measure": True}}])[0]
    return {b["name"]: b for b in inspection["bodies"]}


@pytest.fixture(scope="session")
def interference(design):
    def check(names: list[str]) -> list[dict]:
        result = run_script([{"command": "inspect.interference", "params": {"bodies": names}}])[0]
        assert not result.get("unchecked"), result.get("unchecked")
        return result["interferences"]
    return check
