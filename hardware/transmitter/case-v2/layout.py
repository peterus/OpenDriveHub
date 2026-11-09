"""Where every control, sub-PCB and plate screw sits, and the outline of every printed part.

Positions follow PANEL_W / PANEL_D so the layout scales with the panel. Left side mirrors right.
"""

from dataclasses import dataclass
from math import cos, radians

import case_params as P


@dataclass(frozen=True)
class Cutout:
    name: str
    kind: str
    x: float
    y: float
    w: float            # panel opening (round when d == 0)
    d: float
    keepout_w: float    # flange / nut / knob footprint above the panel
    keepout_d: float
    surface: str        # plate_l | plate_r | housing


@dataclass(frozen=True)
class SubPcb:
    name: str
    x0: float
    y0: float
    x1: float
    y1: float
    depth: float        # PCB distance below the surface top
    surface: str


@dataclass(frozen=True)
class Screw:
    x: float
    y: float
    d: float            # head diameter
    support: str        # frame | seam_rib


@dataclass(frozen=True)
class Outline:
    name: str
    w: float
    d: float
    h: float


# Cluster centres on the right plate; the left plate mirrors them.
def joystick_pos():
    return P.PANEL_W / 2 - 40, 12


def toggle_row():
    return P.PANEL_W / 2 - 40, P.PANEL_D / 2 - 19


def illum_row():
    return P.PANEL_W / 2 - 40, -P.PANEL_D / 2 + 30


def encoder_pos():
    return 40, -P.PANEL_D / 2 + 25


def housing_face_len():
    return P.DISP_PCB[1] + P.DISP_BEZEL + P.NAV_STRIP


def housing_footprint(tilt_deg=P.TILT_DEG):
    """(x0, y0, x1, y1) of the display housing on the plates."""
    half_w = P.DISP_PCB[0] / 2 + P.DISP_BEZEL
    y1 = P.PANEL_D / 2 + P.HOUSING_OVERHANG
    return -half_w, y1 - housing_face_len() * cos(radians(tilt_deg)), half_w, y1


def _side(sign, surface):
    jx, jy = joystick_pos()
    tx, ty = toggle_row()
    ix, iy = illum_row()
    ex, ey = encoder_pos()
    tag = surface[-1]
    out = [Cutout(f"joystick_{tag}", "joystick", sign * jx, jy, P.JS_CUT_D, 0, P.JS_BASE, P.JS_BASE, surface),
           Cutout(f"encoder_{tag}", "encoder", sign * ex, ey, P.EC_CUT_D, 0, 20, 20, surface)]
    for i in (-1, 0, 1):
        out.append(Cutout(f"toggle_{tag}{i + 2}", "toggle", sign * (tx + i * P.TOGGLE_PITCH), ty,
                          P.SW_CUT_D, 0, 11, 11, surface))
        out.append(Cutout(f"illum_{tag}{i + 2}", "illum", sign * (ix + i * P.ILLUM_PITCH), iy,
                          *P.BTN_IL_CUT, *P.BTN_IL_BEZEL, surface))
    return out


def nav_row():
    """Nav row centre in plan view, on the housing face."""
    _, y0, _, _ = housing_footprint()
    return 0, y0 + P.NAV_ROW_FROM_FRONT * cos(radians(P.TILT_DEG))


def cutouts():
    nx, ny = nav_row()
    nav = [Cutout(f"nav{i + 2}", "nav", nx + i * P.NAV_PITCH, ny, P.TACT_CUT_D, 0, 6, 6, "housing")
           for i in (-1, 0, 1)]
    return _side(-1, "plate_l") + _side(1, "plate_r") + nav


def _pcb(name, cx, cy, size, surface):
    w, d, depth = size
    return SubPcb(name, cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2, depth, surface)


def sub_pcbs():
    out = []
    for sign, surface in ((-1, "plate_l"), (1, "plate_r")):
        tag = surface[-1]
        tx, ty = toggle_row()
        ix, iy = illum_row()
        ex, ey = encoder_pos()
        out += [_pcb(f"toggle_{tag}", sign * tx, ty, P.PCB_TOGGLE, surface),
                _pcb(f"illum_{tag}", sign * ix, iy, P.PCB_ILLUM, surface),
                _pcb(f"encoder_{tag}", sign * ex, ey, P.PCB_ENCODER, surface)]
    nx, ny = nav_row()
    return out + [_pcb("nav", nx, ny, P.PCB_NAV, "housing")]


def plate_screws():
    head = P.M3_CSK_D
    edge_x = P.PANEL_W / 2 - P.LEDGE_W / 2
    edge_y = P.PANEL_D / 2 - P.LEDGE_W / 2
    right = ([Screw(edge_x, y, head, "frame") for y in (-40, 0, 40)]
             + [Screw(x, -edge_y, head, "frame") for x in (30, 70, 110)]
             + [Screw(110, edge_y, head, "frame")]
             + [Screw(6, y, head, "seam_rib") for y in (-55, -25)])
    return right + [Screw(-s.x, s.y, s.d, s.support) for s in right]


def printed_outlines():
    out_w = P.PANEL_W + 2 * P.WALL_T
    out_d = P.PANEL_D + 2 * P.WALL_T
    rail = P.WALL_T + P.LEDGE_W
    hx0, hy0, hx1, hy1 = housing_footprint()
    face = housing_face_len()
    o = [Outline(f"cap_{c}", P.CAP_LEN, P.CAP_LEN, P.CASE_H) for c in ("fl", "fr", "rl", "rr")]
    o += [Outline(f"profile_{e}_{s}", out_w / 2 - P.CAP_LEN, rail, P.CASE_H)
          for e in ("front", "rear") for s in ("l", "r")]
    o += [Outline(f"profile_side_{s}", out_d - 2 * P.CAP_LEN, rail, P.CASE_H) for s in ("l", "r")]
    o += [Outline(f"plate_{s}", P.PANEL_W / 2, P.PANEL_D, P.PLATE_T) for s in ("l", "r")]
    o.append(Outline("housing", hx1 - hx0, hy1 - hy0, face))
    o += [Outline(f"bottom_{s}", out_w / 2, out_d, P.BOTTOM_T) for s in ("l", "r")]
    o.append(Outline("battery_hatch", *P.BATT_HATCH, P.BOTTOM_T))
    return o
