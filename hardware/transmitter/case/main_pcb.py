"""Export the main PCB from its KiCad board to ../parts/main_pcb.step (not in Git, 7 seconds).

    python3 main_pcb.py

tests/test_pcb_fit.py does this on every run, so the case is always checked against the board as it is
saved now. Uses $KICAD_CLI or the kicad-cli on the path; it must be the KiCad version the board is
saved with (tools/hardware_check/README.md).
"""

import os
import shutil
import subprocess
from pathlib import Path

TRANSMITTER = Path(__file__).resolve().parent.parent
BOARD = TRANSMITTER / "pcb/main/main.kicad_pcb"
STEP = TRANSMITTER / "parts/main_pcb.step"
NEED_MODEL = "J*,BT*"       # the connectors and the coin cell decide the fit: no export without their 3D models


def export() -> Path:
    cli = os.environ.get("KICAD_CLI") or shutil.which("kicad-cli")
    if not cli:
        raise RuntimeError("kicad-cli not found: put it on the path or set KICAD_CLI")
    STEP.parent.mkdir(exist_ok=True)
    STEP.unlink(missing_ok=True)          # a failed export must not leave an old board behind
    done = subprocess.run([cli, "pcb", "export", "step", "--force", "--require-refs", NEED_MODEL, "-o", STEP, BOARD],
                          capture_output=True, text=True)
    if done.returncode or not STEP.exists():
        raise RuntimeError(f"STEP export of {BOARD.name} failed:\n{(done.stdout + done.stderr).strip()[-2000:]}")
    return STEP


if __name__ == "__main__":
    print(export())
