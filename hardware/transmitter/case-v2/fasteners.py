"""Screws, heat-set inserts and panel nuts as simple keep-out bodies, with real standard lengths.

Every fastener is a cylinder along Z (screw: shank plus head). Heights are numbers at the default
parameters, positions are layout expressions. Bodies sit 0.01 mm off the faces they rest on: the
kernel reports flush contact between bodies as a bogus overlap.
"""

from collections import Counter
from dataclasses import dataclass

import case_params as P
import layout as L

STANDARD = (4, 5, 6, 8, 10, 12, 14, 16, 20)
INSERT_LEN = {"M3": 4.0, "M2": 4.0, "M4": P.M4_INSERT_LEN}
SHANK_D = {"M2": 2.0, "M3": 3.0, "M2.5": 2.5, "M4": 4.0}
HEAD = {"M3": (5.5, 3.0), "M2.5": (4.5, 2.5), "M2": (3.8, 2.0)}   # socket head cap screw (ISO 4762): diameter, height
POCKET_D = {"M3": P.M3_POCKET_D, "M2": P.M2_POCKET_D}
POCKET_H = {"M3": P.M3_POCKET_H, "M2": P.M2_POCKET_H}
EPS = 0.01


@dataclass(frozen=True)
class Fastener:
    name: str
    kind: str           # screw | insert | nut
    size: str
    xe: str
    ye: str
    z0: float           # lowest point of the shank / insert / nut
    length: float
    d: float
    head: str = ""      # shcs
    head_z0: float = 0.0
    direction: str = ""  # down: driven from above, up: from below
    mate: str = ""      # the insert (or bought part) the screw threads into


def longest(clamp: float, pocket: float) -> int:
    """Longest standard length that ends inside the pocket."""
    return max(n for n in STANDARD if n <= clamp + pocket)


def _pair(name, xe, ye, seat, clamp, insert_z0, direction, size="M3"):
    """A screw whose head rests on `seat` (z of the face under the head), through `clamp` mm of material
    into an insert starting at insert_z0."""
    insert = Fastener(f"{name}_i", "insert", size, xe, ye, insert_z0 + EPS, INSERT_LEN[size] - 2 * EPS,
                      POCKET_D[size] - 0.1)
    n = longest(clamp, POCKET_H[size])
    hd, hh = HEAD[size]
    if direction == "down":
        screw = Fastener(f"{name}_s", "screw", size, xe, ye, seat - n, n, SHANK_D[size], "shcs", seat + EPS,
                         "down", insert.name)
    else:
        screw = Fastener(f"{name}_s", "screw", size, xe, ye, seat, n, SHANK_D[size], "shcs", seat - hh - EPS,
                         "up", insert.name)
    return [screw, insert]


def fasteners():
    out = []
    plate_top, plate_bottom = P.CASE_H, P.CASE_H - P.PLATE_T
    seat_top = plate_top - P.CBORE_DEPTH                  # counterbore floor in the plate
    for i, s in enumerate(L.plate_screws()):               # top plates into frame ledges and seam posts
        out += _pair(f"F_plate{i}", s.xe, s.ye, seat_top, P.PLATE_T - P.CBORE_DEPTH,
                     plate_bottom - INSERT_LEN["M3"], "down")
    for i, s in enumerate(x for x in L.plate_screws() if x.support == "frame"):   # bottom into frame ledges
        out += _pair(f"F_bottom{i}", s.xe, s.ye, P.CBORE_DEPTH, P.BOTTOM_T - P.CBORE_DEPTH, P.BOTTOM_T, "up")
    for i, s in enumerate(L.housing_screws()):             # from below through the plate into the housing
        out += _pair(f"F_housing{i}", s.xe, s.ye, plate_bottom, P.PLATE_T + 0.2, P.CASE_H + 0.2, "up")
    for i, s in enumerate(x for x in L.supports() if x.carries in ("main_pcb", "io_pcb")):
        top = L.ev(s.ze) + s.h                             # through the board (1.6) into the standoff
        out += _pair(f"F_board{i}", s.xe, s.ye, top + P.BOARD_T, P.BOARD_T, top - INSERT_LEN["M2"], "down", "M2")
    hx, by = L.HATCH
    for i, sx in enumerate((1, -1)):                       # hatch: sunk from below like the bottom
        out += _pair(f"F_hatch{i}", f"({hx}) + {sx}*(BATT_HATCH_X/2 - 5)", by, P.CBORE_DEPTH, P.HATCH_T - P.CBORE_DEPTH,
                     P.HATCH_T, "up")
    for c in (c for c in L.cutouts() if c.kind == "joystick"):   # M2.5 x 14 into the joystick box (datasheet)
        for k, (dx, dy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
            out.append(Fastener(f"F_js_{c.name}{k}", "screw", "M2.5", f"({c.xe}) + {dx}*JS_MOUNT/2",
                                f"({c.ye}) + {dy}*JS_MOUNT/2", plate_top - 14, 14, SHANK_D["M2.5"], "shcs",
                                plate_top + EPS, "down", f"V_{c.name}"))
    for i, (x, y) in enumerate(L.tray_points()):          # tray interface, no screw in phase 1
        out.append(Fastener(f"F_tray{i}_i", "insert", "M4", str(x), str(y), EPS, P.M4_INSERT_LEN - EPS,
                            P.M4_INSERT_OD - 0.2))
    for c in (c for c in L.cutouts() if c.kind in ("toggle", "encoder")):   # panel nuts on the plate
        af, h = (P.SW_NUT_AF, 2.5) if c.kind == "toggle" else (P.EC_NUT_AF, 1.5)
        out.append(Fastener(f"F_nut_{c.name}", "nut", c.kind, c.xe, c.ye, plate_top + EPS, h, af / 0.866))
    return out


def face_fasteners():
    """The same for the tilted display housing, in the frame of its face (z = w, along the normal)."""
    out = []
    bar_front = L.ev(L.BAR_W0)
    bar_back = bar_front - P.DISP_BAR[2]
    for i, (u, v) in enumerate(L.bar_bosses()):            # bars into the housing
        out += _pair(f"F_bar{i}", u, v, bar_back, P.DISP_BAR[2], bar_front, "up")
    for i, (u, v) in enumerate(L.display_nuts()):          # bars into the spacers of the module
        n = longest(P.DISP_BAR[2], P.DISP_NUT[1])
        out.append(Fastener(f"F_disp{i}_s", "screw", "M3", u, v, bar_back, n, SHANK_D["M3"], "shcs",
                            bar_back - HEAD["M3"][1] - EPS, "up", f"V_display_nut{i}"))
    nav_top = -P.HOUSING_WALL - P.TACT_BODY[2]             # nav carrier
    for i, sx in enumerate((-1, 1)):
        out += _pair(f"F_nav{i}", f"{sx}*NAV_BOARD_HOLE", "NAV_ROW_FROM_FRONT", nav_top - P.NAV_BOARD[2], P.NAV_BOARD[2],
                     nav_top, "up", "M2")
    return out


def bom() -> Counter:
    """(kind, size, length, head) -> count. Nuts come with their switches; their size is the part."""
    count = Counter()
    for f in fasteners() + face_fasteners():
        if f.kind == "screw":
            count[("screw", f.size, int(f.length), f.head)] += 1
        elif f.kind == "insert":
            count[("insert", f.size, int(INSERT_LEN[f.size]), "")] += 1
        else:
            count[("nut", f.size, 0, "")] += 1
    return count
