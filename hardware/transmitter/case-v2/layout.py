"""Where every control, sub-PCB, inner part and plate screw sits, and the outline of every printed part.

Positions are expression strings in the parameter names of case_params, valid both in Python and
as SolidCraft expressions (cos takes degrees in both), so the generator can hand them to SolidCraft
and the design follows parameter changes. `ev` evaluates one with the current values. The left side
mirrors the right.
"""

from dataclasses import dataclass
from math import cos as _cos, radians

import case_params as P

_NS = {"cos": lambda deg: _cos(radians(deg))}


def ev(expr: str, **override) -> float:
    """Value of an expression with the case_params values, `override` replacing some.

    eval is safe here: it only ever sees the expression strings written in this module."""
    names = {k: v for k, v in vars(P).items() if not k.startswith("_")}
    return float(eval(expr, dict(_NS), {**names, **override}))


def neg(expr: str) -> str:
    return f"-({expr})"


@dataclass(frozen=True)
class Cutout:
    name: str
    kind: str
    xe: str
    ye: str
    w: float            # panel opening (round when d == 0)
    d: float
    keepout_w: float    # flange / nut / knob footprint above the panel
    keepout_d: float
    surface: str        # plate_l | plate_r | housing

    @property
    def x(self):
        return ev(self.xe)

    @property
    def y(self):
        return ev(self.ye)


@dataclass(frozen=True)
class Box:
    """An axis-aligned keep-out: centre expressions and size."""
    name: str
    xe: str
    ye: str
    ze: str             # bottom
    w: float
    d: float
    h: float
    surface: str = ""

    @property
    def x0(self):
        return ev(self.xe) - self.w / 2

    @property
    def x1(self):
        return ev(self.xe) + self.w / 2

    @property
    def y0(self):
        return ev(self.ye) - self.d / 2

    @property
    def y1(self):
        return ev(self.ye) + self.d / 2


@dataclass(frozen=True)
class Screw:
    xe: str
    ye: str
    d: float            # head diameter
    support: str        # frame | seam_rib

    @property
    def x(self):
        return ev(self.xe)

    @property
    def y(self):
        return ev(self.ye)


@dataclass(frozen=True)
class Outline:
    name: str
    w: float
    d: float
    h: float


# Cluster centres on the right plate.
JOY = ("PANEL_W/4", "-PANEL_D/2 + 50")            # middle of each plate, across
TOGGLE = ("PANEL_W/2 - 32", "PANEL_D/2 - 25")
ILLUM = ("PANEL_W/4", "-PANEL_D/2 + 87")           # row just above (behind) the stick, centred on it
ENCODER = ("PANEL_W/2 - 25", "PANEL_D/2 - 60")     # beside the display housing, under the toggles

FACE_LEN = "DISP_PCB_D + DISP_BEZEL + NAV_STRIP"
HOUSING_Y1 = "PANEL_D/2 + HOUSING_OVERHANG"
HOUSING_Y0 = f"{HOUSING_Y1} - ({FACE_LEN})*cos(TILT_DEG)"
HOUSING_HALF_W = "DISP_PCB_W/2 + DISP_BEZEL + 3"
NAV = ("0", f"{HOUSING_Y0} + NAV_ROW_FROM_FRONT*cos(TILT_DEG)")


def housing_face_len() -> float:
    return ev(FACE_LEN)


def housing_footprint(tilt_deg=None):
    """(x0, y0, x1, y1) of the display housing on the plates."""
    o = {} if tilt_deg is None else {"TILT_DEG": tilt_deg}
    hw = ev(HOUSING_HALF_W, **o)
    return -hw, ev(HOUSING_Y0, **o), hw, ev(HOUSING_Y1, **o)


def _at(base, dx, sign):
    x = f"{base[0]} + {dx}" if dx else base[0]
    return (x if sign > 0 else neg(x)), base[1]


def _side(sign, surface):
    tag = surface[-1]
    out = [Cutout(f"joystick_{tag}", "joystick", *_at(JOY, 0, sign), P.JS_CUT_D, 0, P.JS_RING_D, P.JS_RING_D, surface),
           Cutout(f"encoder_{tag}", "encoder", *_at(ENCODER, 0, sign), P.EC_CUT_D, 0, 20, 20, surface)]
    for i in (-1, 0, 1):
        out.append(Cutout(f"toggle_{tag}{i + 2}", "toggle", *_at(TOGGLE, f"{i}*TOGGLE_PITCH" if i else 0, sign),
                          P.SW_CUT_D, 0, 11, 11, surface))
        out.append(Cutout(f"illum_{tag}{i + 2}", "illum", *_at(ILLUM, f"{i}*ILLUM_PITCH" if i else 0, sign),
                          *P.BTN_IL_CUT, *P.BTN_IL_BEZEL, surface))
    return out


def nav_u(i: int) -> str:
    """Across-position of nav key i (0..3): spread evenly under the screen's active area."""
    return f"({i} - 1.5)*DISP_AA_W/4"


def nav_row():
    """Nav row centre in plan view, on the housing face."""
    return ev(NAV[0]), ev(NAV[1])


def cutouts():
    nav = [Cutout(f"nav{i + 1}", "nav", nav_u(i), NAV[1], P.TACT_CUT_D, 0, 6, 6, "housing") for i in range(4)]
    return _side(-1, "plate_l") + _side(1, "plate_r") + nav


def control_bodies():
    """Bodies of the plate-mounted controls below the plate (ze = bottom)."""
    out = []
    below = "CASE_H - PLATE_T"
    for c in cutouts():
        if c.surface == "housing":
            continue
        if c.kind == "joystick":
            shift = (P.JS_BOX_POTS - P.JS_BOX) / 2           # pots on the outer and the front side
            x = f"({c.xe}) + {shift}" if c.x > 0 else f"({c.xe}) - {shift}"
            out.append(Box(c.name, x, f"({c.ye}) - {shift}", f"CASE_H - JS_BELOW", P.JS_BOX_POTS,
                           P.JS_BOX_POTS, P.JS_BELOW - P.PLATE_T, c.surface))
        else:
            w, d, h = {"toggle": P.SW_BODY, "illum": P.BTN_IL_BODY, "encoder": P.EC_BODY}[c.kind]
            out.append(Box(c.name, c.xe, c.ye, f"{below} - {h}", w, d, h, c.surface))
    return out


BATTERY = ("0", "PANEL_D/2 - LEDGE_W - 2 - 17.5")
MAIN_Y = "PANEL_D/2 - LEDGE_W - 2 - MAIN_PCB_D/2"
IO_X = "0"
IO_Y = "-PANEL_D/2 + 60 + IO_PCB_D/2"


def inner_parts():
    """Battery, main and IO PCB zones, speaker, vibration motor, USB-C pigtail."""
    return [
        Box("battery", *BATTERY, "BOTTOM_T", *P.BATT),
        Box("main_pcb", "0", MAIN_Y, "BOTTOM_T + 17", P.MAIN_PCB_W, P.MAIN_PCB_D, P.MAIN_PCB_H),
        Box("io_pcb", IO_X, IO_Y, "BOTTOM_T + 3", P.IO_PCB_W, P.IO_PCB_D, P.IO_PCB_H),
        Box("speaker", "-75", "PANEL_D/2 - 22", "BOTTOM_T", P.SPK_OD, P.SPK_OD, P.SPK_H),
        Box("vib_motor", "35", "-PANEL_D/2 + 30", "BOTTOM_T", P.VIB_MOTOR_D, P.VIB_MOTOR_D, P.VIB_MOTOR_H),
        Box("usb_c", "-PANEL_W/2 + 7.5", "PANEL_D/2 - 40", "BOTTOM_T + 8", 15, 13, 8),
    ]


@dataclass(frozen=True)
class Support(Box):
    carries: str = ""


def supports():
    """Standoffs from the bottom (main and IO PCB) and the posts under the plate seam.
    Each spans ze..ze+h; `carries` names what sits on it."""
    out = []
    for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
        out.append(Support(f"main_standoff{i}", f"{sx}*(MAIN_PCB_W/2 - 4)", f"({MAIN_Y}) + {sy}*(MAIN_PCB_D/2 - 4)",
                           "BOTTOM_T", P.STANDOFF_D, P.STANDOFF_D, 17, carries="main_pcb"))
        out.append(Support(f"io_standoff{i}", f"({IO_X}) + {sx}*(IO_PCB_W/2 - 4)", f"({IO_Y}) + {sy}*(IO_PCB_D/2 - 4)",
                           "BOTTOM_T", P.STANDOFF_D, P.STANDOFF_D, 3, carries="io_pcb"))
    for y in ("-PANEL_D/2 + 15", "-PANEL_D/2 + 50"):
        out.append(Support(f"seam_post{y}", "0", y, "BOTTOM_T", *P.SEAM_POST, P.CASE_H - P.PLATE_T - P.BOTTOM_T,
                           carries="plates"))
    return out


def tray_points():
    return [(sx * P.TRAY_GRID_X / 2, sy * P.TRAY_GRID_Y / 2) for sx in (1, -1) for sy in (1, -1)]


def plate_screws():
    head = P.M3_HEAD_D
    ex = "PANEL_W/2 - LEDGE_W/2"
    ey = "PANEL_D/2 - LEDGE_W/2"
    right = ([Screw(ex, y, head, "frame") for y in ("-60", "-20", "20", "60")]
             + [Screw(x, neg(ey), head, "frame") for x in ("30", "70", "110")]
             + [Screw(x, ey, head, "frame") for x in ("80", "110")]
             + [Screw("6", y, head, "seam_rib") for y in ("-PANEL_D/2 + 15", "-PANEL_D/2 + 50")])
    return right + [Screw(neg(s.xe), s.ye, s.d, s.support) for s in right]


@dataclass(frozen=True)
class LocalBox:
    """A box in the frame of the tilted housing face: u along X, v up the face from its front edge,
    w along the outward normal (w = 0 is the outer face). ue/ve/we0 are expressions; we0 is the
    lowest w of the box."""
    name: str
    ue: str
    ve: str
    we0: str
    w: float
    d: float
    h: float


DISP_V = "NAV_STRIP + DISP_PCB_D/2"          # display centre, up the face


def housing_vitamins():
    """Display (PCB and glass) and nav parts behind the tilted face."""
    glass_h = P.DISP_STACK_H - P.DISP_PCB[2]
    out = [LocalBox("display_glass", "0", DISP_V, f"-HOUSING_WALL - {glass_h}", *P.DISP_AA, glass_h),
           LocalBox("display_pcb", "0", DISP_V, "-HOUSING_WALL - DISP_STACK_H", P.DISP_PCB_W, P.DISP_PCB_D,
                    P.DISP_PCB[2])]
    for i in range(4):
        out.append(LocalBox(f"nav{i + 1}", nav_u(i), "NAV_ROW_FROM_FRONT",
                            f"-HOUSING_WALL - {P.TACT_BODY[2]}", P.TACT_BODY[0], P.TACT_BODY[1], P.TACT_BODY[2]))
    out.append(LocalBox("nav_board", "0", "NAV_ROW_FROM_FRONT", f"-HOUSING_WALL - {P.TACT_BODY[2]} - {P.NAV_BOARD[2]}",
                        *P.NAV_BOARD))
    return out


def housing_screws():
    """M3 from below through the plates into inserts in the housing."""
    x = f"{HOUSING_HALF_W} - HOUSING_WALL - 3"     # boss (Ø7) merges into the side wall
    out = [Screw(x, y, P.M3_HEAD_D, "housing") for y in (f"{HOUSING_Y0} + 30", f"{HOUSING_Y1} - 20")]
    return out + [Screw(neg(s.xe), s.ye, s.d, s.support) for s in out]


def cable_opening():
    """(x0, y0, x1, y1) of the opening in the plates under the housing for display and nav cables."""
    return -30, 20, 30, 50


@dataclass(frozen=True)
class Pin:
    """Alignment pin hole across a frame joint: centre (xe, ye, ze), along `axis`."""
    joint: str
    axis: str
    xe: str
    ye: str
    ze: str

    @property
    def x(self):
        return ev(self.xe)

    @property
    def y(self):
        return ev(self.ye)


PIN_Z = ("CASE_H - PLATE_T - LEDGE_T/2", "BOTTOM_T + LEDGE_T/2")   # middle of top and bottom ledge
CAP_X = "(PANEL_W/2 + WALL_T - CAP_LEN)"
CAP_Y = "(PANEL_D/2 + WALL_T - CAP_LEN)"


def frame_pins():
    """Two pins (top and bottom ledge) at each of the 10 frame joints."""
    ledge_y = "PANEL_D/2 - LEDGE_W/2"
    ledge_x = "PANEL_W/2 - LEDGE_W/2"
    joints = [("seam_front", "X", "0", neg(ledge_y)), ("seam_rear", "X", "0", ledge_y)]
    for sx, t in ((1, "r"), (-1, "l")):
        x = CAP_X if sx > 0 else neg(CAP_X)
        lx = ledge_x if sx > 0 else neg(ledge_x)
        joints += [(f"front_{t}", "X", x, neg(ledge_y)), (f"rear_{t}", "X", x, ledge_y),
                   (f"side_{t}f", "Y", lx, neg(CAP_Y)), (f"side_{t}r", "Y", lx, CAP_Y)]
    return [Pin(j, a, x, y, z) for j, a, x, y in joints for z in PIN_Z]


def cable_anchors():
    w, d, h = P.ANCHOR
    pts = [("-50", "-40"), ("50", "-40"), ("-50", "30"), ("50", "30"), ("-100", "20"), ("100", "20")]
    return [Box(f"anchor{i}", x, y, "BOTTOM_T", w, d, h) for i, (x, y) in enumerate(pts)]


def joystick_stiffeners():
    """Per stick: the outer box of the ring around the joystick box, a rib to the front ledge and a
    rib to the side ledge (all under the plate, STIFF_DEPTH deep)."""
    out = []
    ring = P.JS_BOX_POTS + 2 * (1 + P.STIFF_WALL)
    for b in (b for b in control_bodies() if b.name.startswith("joystick")):
        tag = b.name[-1]
        sx = 1 if ev(b.xe) > 0 else -1
        z = f"CASE_H - PLATE_T - STIFF_DEPTH"
        out.append(Box(f"stiff_ring_{tag}", b.xe, b.ye, z, ring, ring, P.STIFF_DEPTH, f"plate_{tag}"))
        front0, front1 = -(P.PANEL_D / 2 - P.LEDGE_W), ev(b.ye) - ring / 2
        out.append(Box(f"stiff_front_{tag}", b.xe, f"{(front0 + front1) / 2}", z, P.STIFF_WALL,
                       front1 - front0, P.STIFF_DEPTH, f"plate_{tag}"))
        side0, side1 = abs(ev(b.xe)) + ring / 2, P.PANEL_W / 2 - P.LEDGE_W
        out.append(Box(f"stiff_side_{tag}", f"{sx * (side0 + side1) / 2}", b.ye, z, side1 - side0, P.STIFF_WALL,
                       P.STIFF_DEPTH, f"plate_{tag}"))
    return out


def fits_bed(*dims) -> bool:
    """A part fits when it lies flat in BED_USABLE x BED_USABLE, or stands within BED_Z."""
    from itertools import permutations
    return any(a <= P.BED_USABLE and b <= P.BED_USABLE and h <= P.BED_Z for a, b, h in permutations(dims))


def printed_outlines():
    out_w = P.PANEL_W + 2 * P.WALL_T
    out_d = P.PANEL_D + 2 * P.WALL_T
    rail = P.WALL_T + P.LEDGE_W
    hx0, hy0, hx1, hy1 = housing_footprint()
    o = [Outline(f"cap_{c}", P.CAP_LEN, P.CAP_LEN, P.CASE_H) for c in ("fl", "fr", "rl", "rr")]
    o += [Outline(f"profile_{e}_{s}", out_w / 2 - P.CAP_LEN, rail, P.CASE_H)
          for e in ("front", "rear") for s in ("l", "r")]
    o += [Outline(f"profile_side_{s}", out_d - 2 * P.CAP_LEN, rail, P.CASE_H) for s in ("l", "r")]
    o += [Outline(f"plate_{s}", P.PANEL_W / 2, P.PANEL_D, P.PLATE_T) for s in ("l", "r")]
    o.append(Outline("housing", hx1 - hx0, hy1 - hy0, housing_face_len()))
    o += [Outline(f"bottom_{s}", P.PANEL_W / 2, P.PANEL_D, P.TRAY_BOSS_H) for s in ("l", "r")]  # inside the frame
    o.append(Outline("battery_hatch", *P.BATT_HATCH, P.BOTTOM_T))
    return o
