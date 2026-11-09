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
    "PANEL_W": "top-plate area width, 280–320 mm",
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
    for b in L.control_bodies() + L.inner_parts():
        box(s, b, f"V_{b.name}")


OUT_W = "(PANEL_W + 2*WALL_T)"
OUT_D = "(PANEL_D + 2*WALL_T)"
CAP_X = "(PANEL_W/2 + WALL_T - CAP_LEN)"   # where the caps end along X
CAP_Y = "(PANEL_D/2 + WALL_T - CAP_LEN)"   # and along Y


def rrect(s: Script, sketch: str, w: str, d: str, r: str, approx: tuple, offset: str | None = None) -> None:
    """Rounded rectangle centred on the origin; approx = (w, d) to start the solver from."""
    aw, ad = approx
    s.rounded_rectangle(sketch, w, d, f"({d})/2", r, (-aw / 2, -ad / 2, aw / 2, ad / 2), offset=offset)


def split(s: Script, body: str, origin: list, normal: list, keep: str, rest: str, name: str) -> None:
    """Split `body`; the side `normal` points to becomes `keep`, the other `rest`."""
    s.cmd("solid.split_body", body=body, plane={"origin": origin, "normal": normal}, name=name)
    s.cmd("body.rename", body=f"{body} (1)", name=rest)
    if keep != body:
        s.cmd("body.rename", body=body, name=keep)


def frame(s: Script) -> None:
    """One ring (wall, top and bottom ledge, insert pockets), then split into caps and profiles."""
    pw, pd = P.PANEL_W, P.PANEL_D
    rrect(s, "FrameOuterSk", OUT_W, OUT_D, "CORNER_R", (pw + 6, pd + 6))
    s.cmd("solid.extrude", distance="CASE_H", name="FrameOuter", body_name="Frame")
    s.cmd("solid.fillet", edges=[[0, pd / 2 + P.WALL_T, P.CASE_H]], radius=2, name="FrameTopRound")
    rrect(s, "FrameHoleSk", "PANEL_W - 2*LEDGE_W", "PANEL_D - 2*LEDGE_W", "CORNER_R - WALL_T - LEDGE_W",
          (pw - 12, pd - 12), offset="-1")
    s.cmd("solid.extrude", distance="CASE_H + 2", operation="cut", targets=["Frame"], name="FrameHole")
    pocket = ("PANEL_W", "PANEL_D", "CORNER_R - WALL_T")
    rrect(s, "PlatePocketSk", *pocket, (pw, pd), offset="CASE_H - PLATE_T")
    s.cmd("solid.extrude", distance="PLATE_T + 1", operation="cut", targets=["Frame"], name="PlatePocket")
    rrect(s, "InnerWallSk", *pocket, (pw, pd), offset="BOTTOM_T + LEDGE_T")
    s.cmd("solid.extrude", distance="CASE_H - PLATE_T - 2*LEDGE_T - BOTTOM_T", operation="cut",
          targets=["Frame"], name="InnerWall")
    rrect(s, "BottomPocketSk", *pocket, (pw, pd), offset="-1")
    s.cmd("solid.extrude", distance="BOTTOM_T + 1", operation="cut", targets=["Frame"], name="BottomPocket")
    for i, sc in enumerate(sc for sc in L.plate_screws() if sc.support == "frame"):
        s.cmd("solid.cylinder", diameter="M3_POCKET_D", height="M3_POCKET_H + 1",
              base=[sc.xe, sc.ye, "CASE_H - PLATE_T - M3_POCKET_H"], operation="cut", targets=["Frame"],
              name=f"PlateInsert{i}")
    # Caps and profiles. Every split cuts one connected body: the kernel refuses a body made of
    # several pieces. Halves first, then rear/front, then the corners; the two halves of each side
    # profile are joined again.
    split(s, "Frame", [0, 0, 0], [1, 0, 0], "HalfR", "HalfL", "SplitSeam")
    for tag, sx in (("r", 1), ("l", -1)):
        half = f"Half{tag.upper()}"
        cx = CAP_X if sx > 0 else f"-{CAP_X}"
        split(s, half, [0, 0, 0], [0, 1, 0], f"Rear{tag}", f"Front{tag}", f"SplitRearFront{tag}")
        split(s, f"Rear{tag}", [cx, 0, 0], [sx, 0, 0], f"RearCorner{tag}", f"profile_rear_{tag}",
              f"SplitRearCorner{tag}")
        split(s, f"RearCorner{tag}", [0, CAP_Y, 0], [0, 1, 0], f"cap_r{tag}", f"SideHi{tag}", f"SplitCapR{tag}")
        split(s, f"Front{tag}", [cx, 0, 0], [sx, 0, 0], f"FrontCorner{tag}", f"profile_front_{tag}",
              f"SplitFrontCorner{tag}")
        split(s, f"FrontCorner{tag}", [0, f"-{CAP_Y}", 0], [0, -1, 0], f"cap_f{tag}", f"SideLo{tag}",
              f"SplitCapF{tag}")
        s.cmd("solid.combine", target=f"SideHi{tag}", tools=[f"SideLo{tag}"], operation="join",
              name=f"JoinSide{tag}")
        s.cmd("body.rename", body=f"SideHi{tag}", name=f"profile_side_{tag}")


def main() -> None:
    s = Script()
    parameters(s)
    vitamins(s)
    frame(s)
    s.save(HERE / "build.json")


if __name__ == "__main__":
    main()
