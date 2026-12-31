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
    axis: str = ""      # X/Y/Z: a cylinder along that axis filling the box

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

FACE_LEN = "DISP_GLASS_D + DISP_BEZEL + NAV_STRIP"
HOUSING_Y1 = "PANEL_D/2 + HOUSING_OVERHANG"
HOUSING_Y0 = f"{HOUSING_Y1} - ({FACE_LEN})*cos(TILT_DEG)"
HOUSING_HALF_W = "DISP_GLASS_W/2 + 10"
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
    below = "CASE_H - THIN_T"          # the plate is only THIN_T thick over each control (pockets)
    for c in cutouts():
        if c.surface == "housing":
            continue
        if c.kind == "joystick":
            shift = (P.JS_BOX_POTS - P.JS_BOX) / 2           # pots on the outer and the front side
            x = f"({c.xe}) + {shift}" if c.x > 0 else f"({c.xe}) - {shift}"
            # box with the pots up to the plate underside; only the 40.4 box top (flange) reaches into
            # the thin pocket over it
            out.append(Box(c.name, x, f"({c.ye}) - {shift}", f"CASE_H - JS_BELOW", P.JS_BOX_POTS,
                           P.JS_BOX_POTS, P.JS_BELOW - P.PLATE_T, c.surface))
            out.append(Box(f"jsflange_{c.name[-1]}", c.xe, c.ye, f"CASE_H - PLATE_T", P.JS_BOX, P.JS_BOX,
                           P.PLATE_T - P.THIN_T, c.surface))
        else:
            w, d, h = {"toggle": P.SW_BODY, "illum": P.BTN_IL_BODY, "encoder": P.EC_BODY}[c.kind]
            out.append(Box(c.name, c.xe, c.ye, f"{below} - {h}", w, d, h, c.surface))
    return out


# --- Inside. The main PCB lies at the rear, centred, with USB-C and microSD at the rear wall and its
# battery connector toward the user, through the wall of the battery box in front of it. Its display
# connector is right under the one of the display.
MAIN_Y0 = "(PANEL_D/2 - WALL_GAP - MAIN_PCB_D)"                 # front edge


def on_main(xb, yb):
    """Case position of a point of the main PCB, xb/yb measured from the top left corner of the board
    file (yb down). The board is turned by 180 degrees: its bottom edge is at the rear wall."""
    return f"MAIN_X1 - {xb}", f"{MAIN_Y0} + {yb}"


BATT_BOX_Y1 = f"({MAIN_Y0} - 0.5)"                              # outer faces of the battery box
BATT_BOX_Y0 = f"({BATT_BOX_Y1} - 2*BATT_BOX_WALL - BATT_HOLE_Y)"
BATT_BOX_X0 = "(-36 - BATT_BOX_WALL)"
BATT_BOX_X1 = f"({BATT_BOX_X0} + 2*BATT_BOX_WALL + BATT_HOLE_X)"
HATCH = (f"({BATT_BOX_X0} + {BATT_BOX_X1})/2", f"({BATT_BOX_Y0} + {BATT_BOX_Y1})/2")
BATTERY = (f"{BATT_BOX_X0} + BATT_BOX_WALL + BATT_BOX_GAP + BATT_L/2",      # its lead comes out on the right
           f"{BATT_BOX_Y0} + BATT_BOX_WALL + BATT_BOX_GAP + BATT_W/2")
BATT_BOX_TOP = "HATCH_T + BATT_H + BATT_BOX_GAP + BATT_LIP_T"     # the pack rests on the hatch
BATT_STOP_X = (12, -20)            # fins that keep the pack off its plug
BATT_CONN_XB, USB_XB, SD_XB = 53, 70, 89                         # J201, J302, J402 on the board
DISP_CONN_ON_MAIN = (107, 46.2)                                 # J401
BOARD_TOP = "(BOARD_Z + BOARD_T)"
WALL_MID_Y = "PANEL_D/2 + WALL_T/2"
PWR_Z = "(BOTTOM_T + CASE_H - PLATE_T)/2"


def inner_parts():
    """Battery with its plug, the board, what plugs into it from the rear, power button, antenna."""
    e = 0.02
    plug_x, usb_x, sd_x = (on_main(xb, 0)[0] for xb in (BATT_CONN_XB, USB_XB, SD_XB))
    plug_d = P.BATT_PLUG_SPACE + P.BATT_BOX_WALL - 1
    return [
        Box("battery", *BATTERY, "HATCH_T", *P.BATT),
        Box("main_pcb", f"MAIN_X1 - MAIN_PCB_W/2", f"{MAIN_Y0} + MAIN_PCB_D/2", f"BOARD_Z + {e}",
            P.MAIN_PCB_W, P.MAIN_PCB_D, P.MAIN_PCB_H),
        Box("battery_plug", plug_x, f"{MAIN_Y0} - {e} - {plug_d / 2}", BOARD_TOP, 8.4, plug_d, 7),
        Box("usb_plug", usb_x, f"PANEL_D/2 - WALL_GAP + {e} + 10", f"{BOARD_TOP} + 1.68 - 3.3", 12.4, 20, 6.6),
        Box("sd_card", sd_x, f"PANEL_D/2 - WALL_GAP + {e} + 2.4", f"{BOARD_TOP} + 0.3", 11, 4.8, 1),
        Box("power_button", f"-PANEL_W/2 + (PWR_DEPTH - WALL_T - 2)/2", "PWR_Y", f"{PWR_Z} - 5.9",
            P.PWR_DEPTH + P.WALL_T + 2, 11.8, 11.8, axis="X"),
        Box("power_nut", f"-PANEL_W/2 + {e} + {P.PWR_NUT[1] / 2}", "PWR_Y", f"{PWR_Z} - {P.PWR_NUT[0] / 2}",
            P.PWR_NUT[1], P.PWR_NUT[0], P.PWR_NUT[0], axis="X"),
        Box("antenna", f"-PANEL_W/2 + {e} + {P.ANTENNA[0] / 2}", "PANEL_D/2 - 38", "BOTTOM_T + LEDGE_T + 5", *P.ANTENNA),
    ]


def wall_openings():
    """Openings in the frame wall; `surface` names the profile, z between the ledges."""
    usb_x, sd_x = on_main(USB_XB, 0)[0], on_main(SD_XB, 0)[0]
    through = P.WALL_T + 4
    return [
        Box("usb_opening", usb_x, WALL_MID_Y, f"{BOARD_TOP} + 1.68 - 4", P.USBC_OPENING_W, through, P.USBC_OPENING_H,
            "profile_rear"),
        Box("sd_opening", sd_x, WALL_MID_Y, "BOTTOM_T + LEDGE_T + 0.2", P.SD_OPENING_W, through, P.SD_OPENING_H,
            "profile_rear"),
        Box("power_opening", "-PANEL_W/2 - WALL_T/2", "PWR_Y", f"{PWR_Z} - PWR_CUT_D/2", through, P.PWR_CUT_D,
            P.PWR_CUT_D, "profile_side_l", "X"),
    ]


@dataclass(frozen=True)
class Support(Box):
    carries: str = ""
    base: str = "bottom"     # bottom | ledge (pad on the frame ledge of the rear profile)


def ledge_notches():
    """Notches in the upper ledge of the rear profile, which covers the rear edge of the board."""
    z, h = "CASE_H - PLATE_T - LEDGE_T - 1", P.LEDGE_T + 2
    y0, y1 = P.PANEL_D / 2 - P.LEDGE_W - 1, P.PANEL_D / 2 - 1.5
    at = [(xb, P.DRIVER_NOTCH_W) for xb, yb in P.MAIN_HOLES if yb > P.MAIN_PCB_D - P.LEDGE_W]
    at += [(xb, P.PLUG_NOTCH_W) for xb, _ in P.MAIN_LEDGE_PINS[:2]]
    return [Box(f"ledge_notch{i}", on_main(xb, 0)[0], f"PANEL_D/2 - {P.PANEL_D / 2 - (y0 + y1) / 2}", z, w, y1 - y0, h,
                "profile_rear") for i, (xb, w) in enumerate(at)]


def battery_box_top() -> float:
    return ev(BATT_BOX_TOP)


def battery_box():
    """Outer box of the battery compartment walls (from the bottom's top face up to the lip)."""
    w = P.BATT_HOLE_X + 2 * P.BATT_BOX_WALL
    d = P.BATT_HOLE_Y + 2 * P.BATT_BOX_WALL
    return Box("battery_box", *HATCH, "BOTTOM_T", w, d, battery_box_top() - P.BOTTOM_T)


def supports():
    """Board supports (M2) on the bottom or, at the rear wall, on the frame ledge, and the posts under
    the plate seam. Each spans ze..ze+h; `carries` names what sits on it."""
    out = []
    for i, (xb, yb) in enumerate(P.MAIN_HOLES):
        ledge = yb > P.MAIN_PCB_D - P.LEDGE_W
        z0 = "BOTTOM_T + LEDGE_T" if ledge else "BOTTOM_T"
        out.append(Support(f"main_support{i}", *on_main(xb, yb), z0, P.STANDOFF_D, P.STANDOFF_D, P.BOARD_Z - ev(z0),
                           carries="main_pcb", base="ledge" if ledge else "bottom"))
    for y in ("-PANEL_D/2 + 15", "-PANEL_D/2 + 50"):
        out.append(Support(f"seam_post{y}", "0", y, "BOTTOM_T", *P.SEAM_POST, P.CASE_H - P.PLATE_T - P.BOTTOM_T,
                           carries="plates"))
    return out


def tray_points():
    return [(sx * P.TRAY_GRID_X / 2, sy * P.TRAY_GRID_Y / 2) for sx in (1, -1) for sy in (1, -1)]


def plate_screws():
    head = P.CBORE_D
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


DISP_V = "NAV_STRIP + 0.5 + DISP_GLASS_D/2"          # display centre, up the face


def display_nuts():
    """(u, v) of the module's four threaded spacers."""
    pu, pv = P.DISP_NUT_PITCH
    return [(f"DISP_PCB_DU + {su * pu / 2}", f"{DISP_V} + {sv * pv / 2}") for sv in (-1, 1) for su in (-1, 1)]


def bar_bosses():
    return [(f"{su}*DISP_BAR_BOSS_U", f"{DISP_V} + {sv * P.DISP_NUT_PITCH[1] / 2}") for sv in (-1, 1) for su in (-1, 1)]


BAR_W0 = "-HOUSING_WALL - DISP_NUT_DEPTH - 0.01"      # face of the bars toward the module


def display_bars():
    return [LocalBox(f"display_bar_{n}", "0", f"{DISP_V} + {sv * P.DISP_NUT_PITCH[1] / 2}",
                     f"{BAR_W0} - {P.DISP_BAR[2]}", *P.DISP_BAR) for n, sv in (("lo", -1), ("hi", 1))]


def face_point(v: str, w: float):
    """(y, z) in the case of a point on the tilted face frame: v up the face, w along its normal."""
    from math import sin
    vv, t = ev(v), radians(P.TILT_DEG)
    return ev(HOUSING_Y0) + vv * _cos(t) - w * sin(t), P.CASE_H + P.HOUSING_FRONT_H + vv * sin(t) + w * _cos(t)


DISPLAY_CABLE_L = 100      # length of the display cable; not a case dimension, so not in case_params


def display_cable_straight() -> float:
    """Straight distance between the display connector and J401 of the main PCB (top of each part)."""
    y, z = face_point(DISP_V, -P.HOUSING_WALL - 6.3 - 4.25)
    jx, jy = (ev(e) for e in on_main(*DISP_CONN_ON_MAIN))
    return ((P.DISP_CONN_U - jx) ** 2 + (y - jy) ** 2 + (z - (ev(BOARD_TOP) + 4.25)) ** 2) ** 0.5


def housing_vitamins():
    """Display module and nav parts behind the tilted face."""
    g, (pw, pd, pt), nut = P.DISP_GLASS_T, P.DISP_PCB, P.DISP_NUT
    pcb_front = P.DISP_NUT_DEPTH - nut[1] - pt
    e = 0.01
    out = [LocalBox("display_glass", "0", DISP_V, f"-HOUSING_WALL - {g}", P.DISP_GLASS_W, P.DISP_GLASS_D, g - e),
           LocalBox("display_panel", "DISP_PCB_DU", DISP_V, f"-HOUSING_WALL - {pcb_front} + {e}", *P.DISP_PANEL[:2],
                    pcb_front - g - 2 * e),
           LocalBox("display_pcb", "DISP_PCB_DU", DISP_V, f"-HOUSING_WALL - {pcb_front + pt}", pw, pd, pt),
           LocalBox("display_conn", "DISP_CONN_U", DISP_V, f"-HOUSING_WALL - {pcb_front + pt + P.DISP_CONN[2] + e}",
                    *P.DISP_CONN)]
    for i, (u, v) in enumerate(display_nuts()):
        out.append(LocalBox(f"display_nut{i}", u, v, "-HOUSING_WALL - DISP_NUT_DEPTH", nut[0], nut[0], nut[1] - e))
    for i in range(4):
        out.append(LocalBox(f"nav{i + 1}", nav_u(i), "NAV_ROW_FROM_FRONT",
                            f"-HOUSING_WALL - {P.TACT_BODY[2]}", P.TACT_BODY[0], P.TACT_BODY[1], P.TACT_BODY[2]))
    out.append(LocalBox("nav_board", "0", "NAV_ROW_FROM_FRONT", f"-HOUSING_WALL - {P.TACT_BODY[2]} - {P.NAV_BOARD[2]}",
                        *P.NAV_BOARD))
    return out


def housing_screws():
    """M3 from below through the plates into inserts in the housing."""
    x = f"{HOUSING_HALF_W} - HOUSING_WALL - 3"     # boss (Ø7) merges into the side wall
    out = [Screw(x, y, P.CBORE_D, "housing") for y in (f"{HOUSING_Y0} + 9", f"{HOUSING_Y1} - 20")]
    return out + [Screw(neg(s.xe), s.ye, s.d, s.support) for s in out]


def cable_opening():
    """(x0, y0, x1, y1) of the opening in the plates under the housing for display and nav cables."""
    return -44, 45, 44, 80


@dataclass(frozen=True)
class GuideWall(Box):
    """One piece of the wall of a cable channel under a top plate; `nose`: the direction (+X, -Y ...) of the
    nose at its free end that keeps the cables in the channel, or empty."""
    nose: str = ""
    nose_l: float = 0


GUIDE_X = "63"                                                        # over the plugs of the controls
GUIDE_FRONT_Y = f"({ILLUM[1]} + 14.4)"                                # behind the illuminated buttons
GUIDE_SIDE_Y = "(PANEL_D/2 - 41.25)"                                  # between encoder and toggle switches


def cable_channels():
    """The clear space of the channels that lead the cables from the controls to their plugs on the main
    PCB. Per plate: `front` collects the buttons and the stick, `side` the toggle switches and the encoder;
    both open into `main`, which runs over the plugs. There each cable hangs down through the next gap."""
    z, h = "CASE_H - PLATE_T - GUIDE_H", P.GUIDE_H
    out = []
    for tag, sx in (("r", str), ("l", neg)):
        for name, x, y, w, d in (("front", "65", GUIDE_FRONT_Y, 58, P.GUIDE_SIDE_W),
                                 ("side", "87", GUIDE_SIDE_Y, 34, P.GUIDE_SIDE_W),
                                 ("main", GUIDE_X, "PANEL_D/2 - 53", P.GUIDE_MAIN_W, 44)):
            out.append(Box(f"channel_{name}_{tag}", sx(x), y, z, w, d, h, f"plate_{tag}"))
    return out


def cable_guides():
    """The walls of cable_channels(), in pieces. The noses stand on alternate sides and leave 0.5 mm to the
    middle: a cable is pressed in past them one after the other and lifted out the same way, no ties."""
    z, t = "CASE_H - PLATE_T - GUIDE_H", P.GUIDE_WALL
    side, main = (P.GUIDE_SIDE_W + t) / 2, (P.GUIDE_MAIN_W + t) / 2
    walls = []                                             # right plate: (x, y, along, nose direction)
    walls += [(str(x), f"{GUIDE_FRONT_Y} - {side}", "X", n) for x, n in ((42, "+Y"), (54, ""), (66, "+Y"), (78, ""), (90, "+Y"))]
    walls += [(str(x), f"{GUIDE_FRONT_Y} + {side}", "X", n) for x, n in ((38.5, ""), (49.5, "-Y"), (76.5, "-Y"), (88, ""))]
    walls += [(str(x), f"{GUIDE_SIDE_Y} - {side}", "X", n) for x, n in ((76, ""), (88, "+Y"), (100, ""))]
    walls += [(str(x), f"{GUIDE_SIDE_Y} + {side}", "X", n) for x, n in ((76, "-Y"), (88, ""), (100, "-Y"))]
    walls += [(f"{GUIDE_X} - {main}", f"PANEL_D/2 - {y}", "Y", n) for y, n in ((35, "+X"), (47, "+X"), (59, ""), (71, "+X"))]
    walls += [(f"{GUIDE_X} + {main}", f"PANEL_D/2 - {y}", "Y", n) for y, n in ((59, "-X"), (71, ""))]
    out = []
    for tag in "rl":
        for i, (x, y, along, nose) in enumerate(walls):
            w, d = (P.GUIDE_LONG, t) if along == "X" else (t, P.GUIDE_LONG)
            if tag == "l" and nose.endswith("X"):
                nose = {"+X": "-X", "-X": "+X"}[nose]
            clear = P.GUIDE_SIDE_W if along == "X" else P.GUIDE_MAIN_W
            out.append(GuideWall(f"guide_{tag}{i}", x if tag == "r" else neg(x), y, z, w, d, P.GUIDE_H, f"plate_{tag}",
                                 nose=nose, nose_l=clear / 2 - 0.5 if nose else 0))
    return out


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
    o += [Outline(f"profile_{e}", P.PROFILE_FR_LEN, rail, P.CASE_H) for e in ("front", "rear")]
    o += [Outline(f"profile_side_{s}", out_d - 2 * P.CAP_LEN, rail, P.CASE_H) for s in ("l", "r")]
    o += [Outline(f"plate_{s}", P.PANEL_W / 2, P.PANEL_D, P.PLATE_T) for s in ("l", "r")]
    o.append(Outline("housing", hx1 - hx0, hy1 - hy0, housing_face_len()))
    o += [Outline(f"bottom_{s}", P.PANEL_W / 2, P.PANEL_D, P.TRAY_BOSS_H) for s in ("l", "r")]  # inside the frame
    o += [Outline(b.name, b.w, b.d, b.h) for b in display_bars()]
    o.append(Outline("battery_hatch", *P.BATT_HATCH, P.BOTTOM_T))
    return o
