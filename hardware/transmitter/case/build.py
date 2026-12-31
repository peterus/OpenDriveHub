"""Generate build.json, the SolidCraft command script of transmitter case.

    python3 build.py && python3 sc.py
"""

from pathlib import Path

import case_params as P
import fasteners as F
import layout as L
from sc import Script

HERE = Path(__file__).resolve().parent

DRIVING = {
    "PANEL_W": "top-plate area width, 248–280 mm",
    "PANEL_D": "top-plate area depth, 185–195 mm",
    "CASE_H": "bottom face to plate top, 44–51 mm",
    "TILT_DEG": "display tilt toward the user, 12–25 deg",
}


DERIVED = {"CAP_LEN": "(PANEL_W + 2*WALL_T - PROFILE_FR_LEN)/2"}


def parameters(s: Script) -> None:
    """Every scalar of case_params as a user parameter; the driving ones are favourites."""
    for name, value in vars(P).items():
        if name.startswith("_") or not name.isupper() or isinstance(value, (tuple, bool)):
            continue
        unit = "deg" if name.endswith("_DEG") else "mm"
        params = {"name": name, "expression": f"{value} {unit}", "unit": unit}
        if name in DRIVING:
            params.update(comment=DRIVING[name], favorite=True)
        if name in DERIVED:
            params["expression"] = DERIVED[name]
        s.cmd("parameters.add", **params)


def box(s: Script, b: L.Box, body: str) -> None:
    """A keep-out box from a layout Box (centre x, y; bottom z)."""
    corner = [f"({b.xe}) - {b.w / 2}", f"({b.ye}) - {b.d / 2}", b.ze]
    s.cmd("solid.box", length=b.w, width=b.d, height=b.h, corner=corner, operation="new",
          name=body, body_name=body)


def axis_cylinder(s: Script, b: L.Box, name: str, **op) -> None:
    """The cylinder along b.axis (X) that fills the layout Box."""
    s.cmd("solid.cylinder", diameter=b.h, height=b.w, axis="X", base=[f"({b.xe}) - {b.w / 2}", b.ye, f"{b.ze} + {b.h / 2}"],
          name=name, **op)


def vitamins(s: Script) -> None:
    for b in L.control_bodies() + L.inner_parts():
        if b.axis:
            axis_cylinder(s, b, f"V_{b.name}", operation="new", body_name=f"V_{b.name}")
        else:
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
    s.cmd("solid.extrude", distance="CASE_H - 2", name="FrameOuter", body_name="Frame")
    # 2 mm 45 deg chamfer on the top outer edge as a tapered extrusion: an edge pick (fillet) is a
    # fixed point and followed the wrong edge after a panel-size change
    rrect(s, "FrameTopSk", OUT_W, OUT_D, "CORNER_R", (pw + 6, pd + 6), offset="CASE_H - 2")
    s.cmd("solid.extrude", distance="2", taper="-45 deg", operation="join", targets=["Frame"], name="FrameTopChamfer")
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
    # Caps and profiles. Every split cuts one connected body (the kernel refuses a body made of several
    # pieces): rear/front half first, then the right and left corner off each half, then the cap off
    # each corner. Front and rear profiles stay one piece across x = 0, so both plates and both bottom
    # halves screw into the same part. The two halves of each side profile are joined again.
    split(s, "Frame", [0, 0, 0], [0, 1, 0], "Rear", "Front", "SplitRearFront")
    for end, sy in (("rear", 1), ("front", -1)):
        half = end.capitalize()
        cy = CAP_Y if sy > 0 else f"-{CAP_Y}"
        split(s, half, [CAP_X, 0, 0], [1, 0, 0], f"{half}CornerR", f"{half}Rest", f"Split{half}CornerR")
        split(s, f"{half}Rest", [f"-{CAP_X}", 0, 0], [-1, 0, 0], f"{half}CornerL", f"profile_{end}",
              f"Split{half}CornerL")
        for tag in ("r", "l"):
            part = "Hi" if sy > 0 else "Lo"
            split(s, f"{half}Corner{tag.upper()}", [0, cy, 0], [0, sy, 0], f"cap_{end[0]}{tag}", f"Side{part}{tag}",
                  f"SplitCap{end[0].upper()}{tag}")
    for tag in ("r", "l"):
        s.cmd("solid.combine", target=f"SideHi{tag}", tools=[f"SideLo{tag}"], operation="join", name=f"JoinSide{tag}")
        s.cmd("body.rename", body=f"SideHi{tag}", name=f"profile_side_{tag}")


PLATE_BOTTOM = "(CASE_H - PLATE_T)"
FRAME = ["cap_fl", "cap_fr", "cap_rl", "cap_rr", "profile_front", "profile_rear",
         "profile_side_l", "profile_side_r"]


def cut_cylinder(s: Script, name: str, body: str, x: str, y: str, d, z0: str, h: str) -> None:
    s.cmd("solid.cylinder", diameter=d, height=h, base=[x, y, z0], operation="cut", targets=[body], name=name)


def cut_box(s: Script, name: str, body: str, x: str, y: str, w, d, z0: str, h: str) -> None:
    s.cmd("solid.box", length=w, width=d, height=h, corner=[f"({x}) - ({w})/2", f"({y}) - ({d})/2", z0],
          operation="cut", targets=[body], name=name)


def plate_of(x: float) -> str:
    return "plate_r" if x > 0 else "plate_l"


def stiffeners(s: Script) -> None:
    """Ring around each joystick box and two ribs from it to the front and side ledges, printed with
    the plate (joins sink 0.5 into it). Expressions, so they follow the panel size."""
    half = "(JS_BOX_POTS/2 + 1 + STIFF_WALL)"
    z0, h = f"{PLATE_BOTTOM} - STIFF_DEPTH", "STIFF_DEPTH + 0.5"
    for b in (b for b in L.control_bodies() if b.name.startswith("joystick")):
        body, sx = b.surface, (1 if L.ev(b.xe) > 0 else -1)
        cx, cy = f"({b.xe})", f"({b.ye})"
        walls = [  # (name, x0, y0, length, width)
            ("S", f"{cx} - {half}", f"{cy} - {half}", f"2*{half}", "STIFF_WALL"),
            ("N", f"{cx} - {half}", f"{cy} + {half} - STIFF_WALL", f"2*{half}", "STIFF_WALL"),
            ("W", f"{cx} - {half}", f"{cy} - {half} + STIFF_WALL", "STIFF_WALL", f"2*{half} - 2*STIFF_WALL"),
            ("E", f"{cx} + {half} - STIFF_WALL", f"{cy} - {half} + STIFF_WALL", "STIFF_WALL",
             f"2*{half} - 2*STIFF_WALL"),
        ]
        front0 = "-(PANEL_D/2 - LEDGE_W) + 0.5"
        walls.append(("Front", f"{cx} - STIFF_WALL/2", front0, "STIFF_WALL", f"({cy} - {half} + 0.5) - ({front0})"))
        if sx > 0:
            walls.append(("Side", f"{cx} + {half} - 0.5", f"{cy} - STIFF_WALL/2",
                          f"(PANEL_W/2 - LEDGE_W - 0.5) - ({cx} + {half} - 0.5)", "STIFF_WALL"))
        else:
            walls.append(("Side", "-(PANEL_W/2 - LEDGE_W - 0.5)", f"{cy} - STIFF_WALL/2",
                          f"({cx} - {half} + 0.5) + (PANEL_W/2 - LEDGE_W - 0.5)", "STIFF_WALL"))
        for name, x0, y0, w, d in walls:
            join_box(s, f"Stiff{name}_{b.name}", body, x0, y0, z0, w, d, h)


def cable_guides(s: Script) -> None:
    """Walls and noses of the cable channels, printed with the plates (sunk 0.5 into them)."""
    for body in ("plate_r", "plate_l"):
        s.cmd("sketch.create", plane="XY", offset=f"{PLATE_BOTTOM} - GUIDE_H", name=f"GuideSk_{body}")
        for g in (g for g in L.cable_guides() if g.surface == body):
            s.cmd("sketch.line", closed=True, points=[[f"({g.xe}) + {sx * g.w / 2}", f"({g.ye}) + {sy * g.d / 2}"]
                                                      for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        s.cmd("sketch.finish")
        s.cmd("solid.extrude", distance="GUIDE_H + 0.5", operation="join", targets=[body], name=f"Guides_{body}")
    for g in (g for g in L.cable_guides() if g.nose):
        sign, across_x = (1 if g.nose[0] == "+" else -1), g.nose[1] == "X"
        c, z0 = (g.xe if across_x else g.ye), f"({g.ze}) + 0.2"      # 0.2 back from the edge of the wall
        root, tip = 0, P.GUIDE_WALL / 2 + g.nose_l                   # from the middle of the wall
        profile = [(root, "0"), (tip, "0"), (tip, "GUIDE_NOSE_T"), (root, f"GUIDE_NOSE_T + {tip}")]
        # sketch y is -Z on the XZ plane and +Z on the YZ plane
        points = [[f"({c}) + {sign * u}", f"-({z0} + {v})"] if across_x else [f"({c}) + {sign * u}", f"{z0} + {v}"]
                  for u, v in profile]
        s.cmd("sketch.create", plane="XZ" if across_x else "YZ", offset=f"({g.ye if across_x else g.xe}) - 2",
              name=f"NoseSk_{g.name}")
        s.cmd("sketch.line", closed=True, points=points)
        s.cmd("sketch.finish")
        s.cmd("solid.extrude", distance="4", operation="join", targets=[g.surface], name=f"Nose_{g.name}")


def plates(s: Script) -> None:
    """Two flat plates in the frame pocket, seam on x = 0, button sleeves printed on the underside."""
    pw, pd = P.PANEL_W, P.PANEL_D
    rrect(s, "PlateSk", "PANEL_W - 2*PLATE_GAP", "PANEL_D - 2*PLATE_GAP", "CORNER_R - WALL_T - PLATE_GAP",
          (pw, pd), offset=PLATE_BOTTOM)
    s.cmd("solid.extrude", distance="PLATE_T", operation="new", name="Plate", body_name="Plates")
    split(s, "Plates", [0, 0, 0], [1, 0, 0], "plate_r", "plate_l", "SplitPlates")
    for body in ("plate_r", "plate_l"):
        cut_box(s, f"Seam_{body}", body, "0", "0", "2*PLATE_GAP", "PANEL_D + 2", f"{PLATE_BOTTOM} - 1", "PLATE_T + 2")
    illum = [c for c in L.cutouts() if c.kind == "illum"]
    sleeve = lambda n: f"{n} + 2*(SLEEVE_FIT + SLEEVE_WALL)"  # noqa: E731
    # joins first: a later join would fill a cut
    for c in illum:
        s.cmd("solid.box", length=sleeve(P.BTN_IL_BODY[0]), width=sleeve(P.BTN_IL_BODY[1]),
              height="SLEEVE_H + 0.5",
              corner=[f"({c.xe}) - ({sleeve(P.BTN_IL_BODY[0])})/2", f"({c.ye}) - ({sleeve(P.BTN_IL_BODY[1])})/2",
                      f"{PLATE_BOTTOM} - SLEEVE_H"],
              operation="join", targets=[c.surface], name=f"Sleeve_{c.name}")
    stiffeners(s)
    cable_guides(s)
    for c in L.cutouts():
        if c.surface == "housing":
            continue
        thru = (f"{PLATE_BOTTOM} - 1", "PLATE_T + 2")
        if c.kind == "illum":
            cut_box(s, f"Cut_{c.name}", c.surface, c.xe, c.ye, c.w, c.d, *thru)
            inner = lambda n: f"{n} + 2*SLEEVE_FIT"  # noqa: E731
            cut_box(s, f"SleeveBore_{c.name}", c.surface, c.xe, c.ye, inner(P.BTN_IL_BODY[0]),
                    inner(P.BTN_IL_BODY[1]), f"{PLATE_BOTTOM} - SLEEVE_H - 1", "SLEEVE_H + PLATE_T - THIN_T + 1")
        else:
            cut_cylinder(s, f"Cut_{c.name}", c.surface, c.xe, c.ye, c.w, *thru)
            # pocket from below: the bushing (and the joystick flange) sees a THIN_T panel, as designed
            pw, pd = {"toggle": (P.SW_BODY[0] + 2, P.SW_BODY[1] + 2), "encoder": (15, 15),
                      "joystick": (P.JS_BOX + 1.6, P.JS_BOX + 1.6)}[c.kind]
            cut_box(s, f"Thin_{c.name}", c.surface, c.xe, c.ye, pw, pd, f"{PLATE_BOTTOM} - 1", "PLATE_T - THIN_T + 1")
        if c.kind == "joystick":
            for i, (dx, dy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
                cut_cylinder(s, f"JsHole_{c.name}{i}", c.surface, f"({c.xe}) + {dx}*JS_MOUNT/2",
                             f"({c.ye}) + {dy}*JS_MOUNT/2", "JS_MOUNT_D", *thru)
    for i, sc in enumerate(L.plate_screws()):
        body = plate_of(sc.x)
        cut_cylinder(s, f"ScrewHole{i}", body, sc.xe, sc.ye, "M3_CLEAR_D", f"{PLATE_BOTTOM} - 1", "PLATE_T + 2")
        cut_cylinder(s, f"ScrewCbore{i}", body, sc.xe, sc.ye, "CBORE_D", "CASE_H - CBORE_DEPTH", "CBORE_DEPTH + 1")
    for i, sc in enumerate(L.housing_screws()):
        cut_cylinder(s, f"HousingScrew{i}", plate_of(sc.x), sc.xe, sc.ye, "M3_CLEAR_D",
                     f"{PLATE_BOTTOM} - 1", "PLATE_T + 2")
    x0, y0, x1, y1 = L.cable_opening()
    for body in ("plate_r", "plate_l"):
        cut_box(s, f"CableOpening_{body}", body, str((x0 + x1) / 2), str((y0 + y1) / 2), x1 - x0, y1 - y0,
                f"{PLATE_BOTTOM} - 1", "PLATE_T + 2")


FACE_TOP = "(CASE_H + HOUSING_FRONT_H)"       # where the tilted face starts, above its front edge


def local_box(s: Script, name: str, b: L.LocalBox) -> None:
    s.cmd("solid.box", length=b.w, width=b.d, height=b.h,
          corner=[f"({b.ue}) - {b.w / 2}", f"({b.ve}) - {b.d / 2}", b.we0], operation="new",
          name=name, body_name=name)


def local_cyl(s: Script, name: str, u: str, v: str, w0: str, d, h) -> None:
    s.cmd("solid.cylinder", diameter=d, height=h, base=[u, v, w0], operation="new", name=name, body_name=name)


def to_face(s: Script, names: list[str], tag: str) -> None:
    """Move bodies built in the face frame (origin on the front edge of the face) onto the tilted face."""
    s.cmd("solid.move", bodies=names, axis=[1, 0, 0], angle="TILT_DEG", name=f"Tilt{tag}")
    s.cmd("solid.move", bodies=names, translate=[0, L.HOUSING_Y0, FACE_TOP], name=f"Place{tag}")


def housing(s: Script) -> None:
    """Wedge on the plates: vertical front wall, face tilted toward the user, open bottom."""
    y0, y1, hw = L.HOUSING_Y0, L.HOUSING_Y1, L.HOUSING_HALF_W
    s.cmd("sketch.create", plane="YZ", offset=f"-({hw})", name="HousingSideSk")
    s.cmd("sketch.line", closed=True, points=[
        [y0, "CASE_H"], [y1, "CASE_H"], [y1, f"{FACE_TOP} + ({L.FACE_LEN})*sin(TILT_DEG)"], [y0, FACE_TOP]])
    s.cmd("sketch.finish")
    s.cmd("solid.extrude", distance=f"2*({hw})", operation="new", name="HousingBlock", body_name="housing")
    hx0, hy0, hx1, hy1 = L.housing_footprint()
    # pick the open bottom inside the plates' cable opening: elsewhere the plate top face lies in the
    # same plane and the pick lands on the plate
    cx0, cy0, cx1, cy1 = L.cable_opening()
    s.cmd("solid.shell", faces=[[0, (cy0 + cy1) / 2, P.CASE_H]], thickness="HOUSING_WALL", name="HousingShell")

    # Bosses behind the face (joined), then the openings and insert pockets (cut).
    inner = "-HOUSING_WALL"
    boss_h = P.DISP_NUT_DEPTH
    joins, cuts = [], []
    for i, (u, v) in enumerate(L.bar_bosses()):        # the display bars screw onto these, M3
        local_cyl(s, f"DispBoss{i}", u, v, f"{inner} - {boss_h}", 7, boss_h + 0.5)
        local_cyl(s, f"DispPocket{i}", u, v, f"{inner} - {boss_h} - 1", "M3_POCKET_D", "M3_POCKET_H + 1")
        joins.append(f"DispBoss{i}")
        cuts.append(f"DispPocket{i}")
    nav_h = P.TACT_BODY[2]
    for i, du in enumerate((-1, 1)):
        u = f"{du}*NAV_BOARD_HOLE"
        local_cyl(s, f"NavBoss{i}", u, "NAV_ROW_FROM_FRONT", f"{inner} - {nav_h}", "NAV_BOSS_D", nav_h + 0.5)
        local_cyl(s, f"NavPocket{i}", u, "NAV_ROW_FROM_FRONT", f"{inner} - {nav_h} - 1", "M2_POCKET_D",
                  "M2_POCKET_H + 1")
        joins.append(f"NavBoss{i}")
        cuts.append(f"NavPocket{i}")
    win = L.LocalBox("DispWindow", "0", L.DISP_V, f"{inner} - 1", P.DISP_AA[0] + 2, P.DISP_AA[1] + 2, P.HOUSING_WALL + 2)
    local_box(s, "DispWindow", win)
    cuts.append("DispWindow")
    for c in (c for c in L.cutouts() if c.kind == "nav"):
        local_cyl(s, f"NavHole_{c.name}", c.xe, "NAV_ROW_FROM_FRONT", f"{inner} - 1", c.w, "HOUSING_WALL + 2")
        cuts.append(f"NavHole_{c.name}")
    vit = []
    for b in L.housing_vitamins():
        local_box(s, f"V_{b.name}", b)
        vit.append(f"V_{b.name}")
    bars = []
    for b in L.display_bars():
        local_box(s, b.name, b)
        points = [p for p in L.bar_bosses() + L.display_nuts() if abs(L.ev(p[1]) - L.ev(b.ve)) < 0.01]
        for i, (u, v) in enumerate(points):
            s.cmd("solid.cylinder", diameter="M3_CLEAR_D", height=b.h + 2, base=[u, v, f"{b.we0} - 1"], operation="cut",
                  targets=[b.name], name=f"BarHole_{b.name}{i}")
        bars.append(b.name)
    fast = [n for f in F.face_fasteners() for n in draw_fastener(s, f)]
    to_face(s, joins + cuts + vit + bars + fast, "Face")
    s.cmd("solid.combine", target="housing", tools=joins, operation="join", name="HousingBosses")
    s.cmd("solid.combine", target="housing", tools=cuts, operation="cut", name="HousingOpenings")

    # Screw bosses standing on the plates against the side walls, M3 inserts from below.
    for i, sc in enumerate(L.housing_screws()):
        # 0.2 above the plate: a base flush with the open bottom edge makes the kernel retry the join
        s.cmd("solid.cylinder", diameter=7, height=10, base=[sc.xe, sc.ye, "CASE_H + 0.2"], operation="join",
              targets=["housing"], name=f"HousingScrewBoss{i}")
    for i, sc in enumerate(L.housing_screws()):
        cut_cylinder(s, f"HousingInsert{i}", "housing", sc.xe, sc.ye, "M3_POCKET_D", "CASE_H - 1", "M3_POCKET_H + 1")


def half_of(x: float) -> str:
    return "bottom_r" if x > 0 else "bottom_l"


def join_cylinder(s: Script, name: str, body: str, x: str, y: str, d, z0: str, h: str) -> None:
    s.cmd("solid.cylinder", diameter=d, height=h, base=[x, y, z0], operation="join", targets=[body], name=name)


def join_box(s: Script, name: str, body: str, x0: str, y0: str, z0: str, w: str, d: str, h: str) -> None:
    s.cmd("solid.box", length=w, width=d, height=h, corner=[x0, y0, z0], operation="join", targets=[body], name=name)


def battery_box(s: Script, sink: str) -> None:
    """Walls around the battery pack (it rests on the hatch) and the space for its plug, a lip over the
    pack and two stops between pack and plug. Walls across the seam are split there."""
    x0, x1, y0, y1 = L.BATT_BOX_X0, L.BATT_BOX_X1, L.BATT_BOX_Y0, L.BATT_BOX_Y1
    top, w, lip = L.BATT_BOX_TOP, "BATT_BOX_WALL", "BATT_LIP"
    h, lip_z = f"({top}) - ({sink})", f"({top}) - BATT_LIP_T"
    pieces = []                                   # (name, body, x0, x1, y0, depth, z0, height)
    for body, xa, xb in (("bottom_r", "PLATE_GAP", x1), ("bottom_l", x0, "-PLATE_GAP")):
        pieces += [(f"BattWallS_{body}", body, xa, xb, y0, w, sink, h),
                   (f"BattWallN_{body}", body, xa, xb, f"{y1} - {w}", w, sink, h),
                   (f"BattLipS_{body}", body, xa, xb, y0, f"{w} + {lip}", lip_z, "BATT_LIP_T")]
    pieces += [("BattWallE", "bottom_r", f"{x1} - {w}", x1, y0, f"{y1} - {y0}", sink, h),
               ("BattWallW", "bottom_l", x0, f"{x0} + {w}", y0, f"{y1} - {y0}", sink, h),
               ("BattLipW", "bottom_l", x0, f"{x0} + {w} + {lip}", y0, f"{y1} - {y0}", lip_z, "BATT_LIP_T")]
    pack_y1 = f"({L.BATTERY[1]} + BATT_W/2 + 0.5)"
    for i, x in enumerate(L.BATT_STOP_X):         # fin behind the pack, hooked over its top
        body = half_of(x)
        fin = (str(x - 1), str(x + 1))
        pieces += [(f"BattStop{i}", body, *fin, pack_y1, f"{y1} - {w} + 0.5 - {pack_y1}", "BOTTOM_T + 0.5", f"({top}) - BOTTOM_T - 0.5"),
                   (f"BattHook{i}", body, *fin, f"{pack_y1} - {lip}", f"{lip} + 0.5", lip_z, "BATT_LIP_T")]
    for name, body, xa, xb, ya, d, z0, hh in pieces:
        join_box(s, name, body, xa, ya, z0, f"({xb}) - ({xa})", d, hh)


def battery_notch(s: Script) -> None:
    """Slot in the wall toward the main board, open at the top: the board with its connector drops in."""
    x = L.on_main(L.BATT_CONN_XB, 0)[0]
    z0 = "BOARD_Z - 0.5"
    cut_box(s, "BattNotch", half_of(L.ev(x)), x, f"{L.BATT_BOX_Y1} - BATT_BOX_WALL/2", "BATT_NOTCH_W", "BATT_BOX_WALL + 0.6",
            z0, f"({L.BATT_BOX_TOP}) - ({z0}) + 1")


def bottom(s: Script) -> None:
    """Two flat bottom halves in the frame's bottom pocket with the tray bosses, board supports, seam posts,
    battery box and hatch; wall openings, board pads and bottom insert pockets in the frame."""
    pw, pd = P.PANEL_W, P.PANEL_D
    rrect(s, "BottomSk", "PANEL_W - 2*PLATE_GAP", "PANEL_D - 2*PLATE_GAP", "CORNER_R - WALL_T - PLATE_GAP", (pw, pd))
    s.cmd("solid.extrude", distance="BOTTOM_T", operation="new", name="Bottom", body_name="Bottoms")
    split(s, "Bottoms", [0, 0, 0], [1, 0, 0], "bottom_r", "bottom_l", "SplitBottoms")
    for body in ("bottom_r", "bottom_l"):
        cut_box(s, f"Seam_{body}", body, "0", "0", "2*PLATE_GAP", "PANEL_D + 2", "-1", "BOTTOM_T + 2")
    sink = "BOTTOM_T - 0.5"                      # joins start 0.5 inside the bottom
    up = lambda h: f"({h}) + 0.5"                # noqa: E731

    # --- joins ---
    for sup in L.supports():
        if sup.carries == "plates":              # half a post on each bottom half
            for body, x0 in (("bottom_r", "PLATE_GAP"), ("bottom_l", "-SEAM_POST_X/2")):
                join_box(s, f"SeamPost{sup.ye}_{body}", body, x0, f"({sup.ye}) - {sup.d / 2}", sink,
                         "SEAM_POST_X/2 - PLATE_GAP", sup.d, up(sup.h))
        else:
            on_ledge = sup.base == "ledge"
            join_cylinder(s, f"Standoff_{sup.name}", "profile_rear" if on_ledge else half_of(sup.x0 + sup.w / 2),
                          sup.xe, sup.ye, "STANDOFF_D", f"{sup.ze} - 0.5", up(sup.h))
    inner_x, inner_y = "PANEL_W/2 - LEDGE_W - 0.5", "PANEL_D/2 - LEDGE_W - 0.5"
    for i, (x, y) in enumerate(L.tray_points()):
        body, sx, sy = half_of(x), (1 if x > 0 else -1), (1 if y > 0 else -1)
        xe, ye = f"{sx}*TRAY_GRID_X/2", f"{sy}*TRAY_GRID_Y/2"
        join_cylinder(s, f"TrayBoss{i}", body, xe, ye, "TRAY_BOSS_D", sink, up("TRAY_BOSS_H - BOTTOM_T"))
        # ribs from the boss to the frame ledges, so the strap load reaches the frame
        rib_y0 = ye if sy > 0 else f"-({inner_y})"
        join_box(s, f"TrayRibY{i}", body, f"{xe} - 1.5", rib_y0, sink, "3", f"{inner_y} - TRAY_GRID_Y/2",
                 up("TRAY_BOSS_H - BOTTOM_T"))
        rib_x0 = xe if sx > 0 else f"-({inner_x})"
        join_box(s, f"TrayRibX{i}", body, rib_x0, f"{ye} - 1.5", sink, f"{inner_x} - TRAY_GRID_X/2", "3",
                 up("TRAY_BOSS_H - BOTTOM_T"))
    bx, by = L.HATCH
    hatch_screw_x = "BATT_HATCH_X/2 - 5"
    for i, sx in enumerate((1, -1)):
        join_cylinder(s, f"HatchBoss{i}", half_of(sx), f"({bx}) + {sx}*({hatch_screw_x})", by, 8, sink, up(6))

    battery_box(s, sink)

    # --- cuts ---
    battery_notch(s)
    pocket_top = f"CASE_H - PLATE_T - M3_POCKET_H"
    for sup in L.supports():
        if sup.carries == "plates":
            for body, sx in (("bottom_r", 1), ("bottom_l", -1)):
                cut_cylinder(s, f"SeamInsert{sup.ye}_{body}", body, f"{sx}*6", sup.ye, "M3_POCKET_D", pocket_top,
                             "M3_POCKET_H + 1")
        else:
            top = f"({sup.ze}) + {sup.h}"
            body = "profile_rear" if sup.base == "ledge" else half_of(sup.x0 + sup.w / 2)
            cut_cylinder(s, f"StandoffInsert_{sup.name}", body, sup.xe, sup.ye, "M2_POCKET_D",
                         f"{top} - M2_POCKET_H", "M2_POCKET_H + 1")
    rw, rd, rh = P.PIN_RELIEF                     # room for solder pins of the board over the frame ledge
    for i, (xb, yb) in enumerate(P.MAIN_LEDGE_PINS):
        cut_box(s, f"PinRelief{i}", "profile_rear", *L.on_main(xb, yb), rw, rd, f"BOTTOM_T + LEDGE_T - {rh}", f"{rh} + 0.5")
    for n in L.ledge_notches():
        cut_box(s, n.name, n.surface, n.xe, n.ye, n.w, n.d, n.ze, str(n.h))
    for i, (x, y) in enumerate(L.tray_points()):
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        cut_cylinder(s, f"TrayInsert{i}", half_of(x), f"{sx}*TRAY_GRID_X/2", f"{sy}*TRAY_GRID_Y/2",
                     "M4_INSERT_OD - 0.1", "-1", "M4_INSERT_LEN + 1.5")
    frame_screws = [sc for sc in L.plate_screws() if sc.support == "frame"]
    for i, sc in enumerate(frame_screws):
        body = half_of(sc.x)
        cut_cylinder(s, f"BottomScrew{i}", body, sc.xe, sc.ye, "M3_CLEAR_D", "-1", "BOTTOM_T + 2")
        cut_cylinder(s, f"BottomHead{i}", body, sc.xe, sc.ye, "CBORE_D", "-1", "CBORE_DEPTH + 1")
        s.cmd("solid.cylinder", diameter="M3_POCKET_D", height="M3_POCKET_H + 1", base=[sc.xe, sc.ye, "BOTTOM_T - 1"],
              operation="cut", targets=FRAME, name=f"FrameBottomInsert{i}")
    # battery hatch: through opening, rebate for the hatch, inserts in the bosses
    for body in ("bottom_r", "bottom_l"):
        cut_box(s, f"BattHole_{body}", body, bx, by, "BATT_HOLE_X", "BATT_HOLE_Y", "-1", "BOTTOM_T + 2")
        cut_box(s, f"BattRebate_{body}", body, bx, by, "BATT_HATCH_X", "BATT_HATCH_Y", "-1", "HATCH_T + 1")
    for i, sx in enumerate((1, -1)):
        cut_cylinder(s, f"HatchInsert{i}", half_of(sx), f"({bx}) + {sx}*({hatch_screw_x})", by, "M3_POCKET_D", "HATCH_T - 0.01",
                     "M3_POCKET_H + 1")
    for o in L.wall_openings():
        if o.axis:
            axis_cylinder(s, o, o.name, operation="cut", targets=[o.surface])
        else:
            cut_box(s, o.name, o.surface, o.xe, o.ye, o.w, o.d, o.ze, str(o.h))
    sd = next(o for o in L.wall_openings() if o.name == "sd_opening")
    rw, rh, rd = P.SD_RECESS                      # room for a fingertip on the outside
    cut_box(s, "SdRecess", "profile_rear", sd.xe, "PANEL_D/2 + WALL_T", rw, 2 * rd, f"{sd.ze} + {sd.h / 2 - rh / 2}", str(rh))
    # the hatch itself
    s.cmd("solid.box", length="BATT_HATCH_X - 0.4", width="BATT_HATCH_Y - 0.4", height="HATCH_T",
          corner=[f"({bx}) - (BATT_HATCH_X - 0.4)/2", f"({by}) - (BATT_HATCH_Y - 0.4)/2", "0"], operation="new",
          name="Hatch", body_name="battery_hatch")
    for i, sx in enumerate((1, -1)):   # socket heads sunk from below: the bottom stays flat
        cut_cylinder(s, f"HatchScrew{i}", "battery_hatch", f"({bx}) + {sx}*({hatch_screw_x})", by, "M3_CLEAR_D", "-1",
                     "HATCH_T + 2")
        cut_cylinder(s, f"HatchCbore{i}", "battery_hatch", f"({bx}) + {sx}*({hatch_screw_x})", by, "CBORE_D", "-1",
                     "CBORE_DEPTH + 1")


def draw_fastener(s: Script, f) -> list[str]:
    """Screw (shank, head), insert or panel nut as keep-out bodies named F_*; returns their names."""
    s.cmd("solid.cylinder", diameter=f.d, height=f.length, base=[f.xe, f.ye, f.z0], operation="new",
          name=f.name, body_name=f.name)
    if f.kind != "screw" or not f.head:
        return [f.name]
    hd, hh = F.HEAD[f.size]
    s.cmd("solid.cylinder", diameter=hd, height=hh, base=[f.xe, f.ye, f.head_z0], operation="new",
          name=f"{f.name}h", body_name=f"{f.name}h")
    return [f.name, f"{f.name}h"]


def fastener_bodies(s: Script) -> None:
    for f in F.fasteners():
        draw_fastener(s, f)


def main(path: Path = HERE / "build.json") -> None:
    s = Script()
    parameters(s)
    vitamins(s)
    frame(s)
    plates(s)
    housing(s)
    bottom(s)
    fastener_bodies(s)
    s.save(path)


if __name__ == "__main__":
    main()
