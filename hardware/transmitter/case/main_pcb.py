"""Export the main PCB from its KiCad board to ../parts/main_pcb.step (not in Git, 7 seconds).

    python3 main_pcb.py

tests/test_pcb_fit.py does this on every run, so the case is always checked against the board as it is
saved now. Uses $KICAD_CLI or the kicad-cli on the path; it must be the KiCad version the board is
saved with (tools/hardware_check/README.md).
"""

import csv
import os
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

TRANSMITTER = Path(__file__).resolve().parent.parent
BOARD = TRANSMITTER / "pcb/main/main.kicad_pcb"
STEP = TRANSMITTER / "parts/main_pcb.step"
ORIGIN = (64, 100)          # top left corner of the board in its file
NEED_MODEL = "J*,BT*"       # the connectors and the coin cell decide the fit: no export without their 3D models


def kicad_cli() -> str:
    cli = os.environ.get("KICAD_CLI") or shutil.which("kicad-cli")
    if not cli:
        raise RuntimeError("kicad-cli not found: put it on the path or set KICAD_CLI")
    return cli


def holes(plated: bool) -> list[tuple]:
    """(x, y, diameter) of the board's holes from its drill file, x/y as layout.on_main takes them."""
    with TemporaryDirectory() as tmp:
        subprocess.run([kicad_cli(), "pcb", "export", "drill", "--format", "excellon", "--excellon-separate-th",
                        "--excellon-units", "mm", "-o", f"{tmp}/", BOARD], check=True, capture_output=True)
        text = Path(tmp, f"{BOARD.stem}-{'PTH' if plated else 'NPTH'}.drl").read_text()
    size = {t: float(d) for t, d in re.findall(r"^T(\d+)C([\d.]+)", text, re.M)}
    out, tool = [], None
    for line in text.splitlines():
        if m := re.fullmatch(r"T(\d+)", line):
            tool = m[1]
        elif m := re.match(r"X([-\d.]+)Y([-\d.]+)", line):
            out.append((float(m[1]) - ORIGIN[0], -float(m[2]) - ORIGIN[1], size[tool]))
    return out


def places() -> dict:
    """{reference: (x, y)} of the parts, x/y as layout.on_main takes them."""
    with TemporaryDirectory() as tmp:
        out = Path(tmp, "pos.csv")
        subprocess.run([kicad_cli(), "pcb", "export", "pos", "--format", "csv", "--units", "mm", "--side", "both",
                        "-o", out, BOARD], check=True, capture_output=True)
        with out.open(newline="") as f:
            return {r["Ref"]: (float(r["PosX"]) - ORIGIN[0], -float(r["PosY"]) - ORIGIN[1]) for r in csv.DictReader(f)}


def export() -> Path:
    STEP.parent.mkdir(exist_ok=True)
    STEP.unlink(missing_ok=True)          # a failed export must not leave an old board behind
    done = subprocess.run([kicad_cli(), "pcb", "export", "step", "--force", "--require-refs", NEED_MODEL, "-o", STEP, BOARD],
                          capture_output=True, text=True)
    if done.returncode or not STEP.exists():
        raise RuntimeError(f"STEP export of {BOARD.name} failed:\n{(done.stdout + done.stderr).strip()[-2000:]}")
    return STEP


if __name__ == "__main__":
    print(export())
