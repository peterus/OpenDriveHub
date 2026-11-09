"""Generate build.json, the SolidCraft command script of transmitter case v2.

    python3 build.py && python3 ~/.claude/skills/solidcraft-checking/scripts/run.py build.json --save case_v2.json
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / ".claude/skills/solidcraft-checking/scripts"))

import case_params as P  # noqa: E402
import layout as L  # noqa: E402
from scb import Script  # noqa: E402

HERE = Path(__file__).resolve().parent

DRIVING = {
    "PANEL_W": "top-plate area width, 260–300 mm",
    "PANEL_D": "top-plate area depth, 120–150 mm",
    "CASE_H": "bottom face to plate top, 40–55 mm",
    "TILT_DEG": "display tilt toward the user, 15–35 deg",
    "DISP_PCB_W": "display module PCB width, 100–112 mm",
    "DISP_PCB_D": "display module PCB depth, 62–74 mm",
}


def parameters(s: Script) -> None:
    """Every scalar of case_params as a user parameter; the driving ones are favourites."""
    for name, value in vars(P).items():
        if name.startswith("_") or not name.isupper() or isinstance(value, (tuple, bool)):
            continue
        unit = "deg" if name.endswith("_DEG") else "mm"
        params = {"name": name, "expression": f"{value} {unit}", "unit": unit}
        if name in DRIVING:
            params.update(comment=DRIVING[name], favorite=True)
        s.cmd("parameters.add", **params)


def box(s: Script, b: L.Box, body: str) -> None:
    """A keep-out box from a layout Box (centre x, y; bottom z)."""
    corner = [f"({b.xe}) - {b.w / 2}", f"({b.ye}) - {b.d / 2}", b.ze]
    s.cmd("solid.box", length=b.w, width=b.d, height=b.h, corner=corner, operation="new",
          name=body, body_name=body)


def vitamins(s: Script) -> None:
    for b in L.control_bodies():
        if b.name.startswith("joystick"):
            s.cmd("solid.cylinder", diameter=P.JS_BODY_D, height=b.h, base=[b.xe, b.ye, b.ze],
                  operation="new", name=f"V_{b.name}", body_name=f"V_{b.name}")
        else:
            box(s, b, f"V_{b.name}")
    for b in L.sub_pcbs() + L.inner_parts():
        box(s, b, f"V_{b.name}")


def main() -> None:
    s = Script()
    parameters(s)
    vitamins(s)
    s.save(HERE / "build.json")


if __name__ == "__main__":
    main()
