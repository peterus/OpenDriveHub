"""Design checks through solidcraft-cli.

They run on the finished bodies (conftest.geometry). Every interference and probe check shares a session
(fixtures `checks` and `probed`).
"""

from itertools import combinations

import pytest

import case_params as P
import fasteners as FA
import layout as L
from conftest import run_script

FRAME = ["cap_fl", "cap_fr", "cap_rl", "cap_rr", "profile_front", "profile_rear",
         "profile_side_l", "profile_side_r"]
PLATES = ["plate_l", "plate_r"]
BOTTOMS = ["bottom_l", "bottom_r", "battery_hatch"]
BARS = ["display_bar_lo", "display_bar_hi"]
PRINTED = FRAME + PLATES + ["housing"] + BARS + BOTTOMS


def vitamin_names():
    return [f"V_{b.name}" for b in L.control_bodies() + L.inner_parts()]


def housing_vitamin_names():
    return [f"V_{b.name}" for b in L.housing_vitamins()]


def all_vitamins():
    return vitamin_names() + housing_vitamin_names()


def fits_bed(body):
    lo, hi = body["bbox"]["min"], body["bbox"]["max"]
    return L.fits_bed(*(h - l for l, h in zip(lo, hi)))


# --- probes: cylinders standing where a hole or pocket must be ---------------------------------

def probes(key, diameter, top, depth, points):
    """Probe cylinders ending 0.5 short of `top` (depth > 0: below it, for a pocket opening upward;
    depth < 0: above it, for a pocket opening downward). Names and the commands that make them."""
    cmds, names = [], []
    z0 = top - depth - 0.5 if depth > 0 else top + 0.5
    for i, (x, y, *d) in enumerate(points):
        name = f"{key}{i}"
        names.append(name)
        cmds.append({"command": "solid.cylinder", "params": {
            "diameter": d[0] if d else diameter, "height": abs(depth), "base": [x, y, z0],
            "operation": "new", "name": name, "body_name": name}})
    return cmds, names


def frame_screws():
    return [(s.x, s.y) for s in L.plate_screws() if s.support == "frame"]


def seam_screws():
    return [(s.x, s.y) for s in L.plate_screws() if s.support == "seam_rib"]


def plate_holes():
    pts = [(c.x, c.y, min(c.w, c.d or c.w) - 1) for c in L.cutouts() if c.surface != "housing"]
    return pts + [(s.x, s.y, P.M3_CLEAR_D - 1) for s in L.plate_screws() + L.housing_screws()]


TOP = P.CASE_H - P.PLATE_T
NARROW = P.M3_POCKET_D - 0.8


def around(points, d):
    """Four points in the material around a pocket of diameter d at each (x, y, ...) point. Thin probes there
    find missing material on any side, and SolidCraft intersects them 40 times faster than wide ones."""
    e = d / 2 + 0.5
    return [(x + dx * e, y + dy * e, *rest) for x, y, *rest in points for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]


THIN = 0.5
PROBES = {   # key: (probe set, bodies it is checked against, every probe should hit)
    "plateins_n": (probes("plateins_n", NARROW, TOP, P.M3_POCKET_H - 1, frame_screws()), FRAME, False),
    "plateins_w": (probes("plateins_w", THIN, TOP, P.M3_POCKET_H - 1, around(frame_screws(), P.M3_POCKET_D)), FRAME, True),
    "botins_n": (probes("botins_n", NARROW, P.BOTTOM_T, -(P.M3_POCKET_H - 1), frame_screws()), FRAME, False),
    "botins_w": (probes("botins_w", THIN, P.BOTTOM_T, -(P.M3_POCKET_H - 1), around(frame_screws(), P.M3_POCKET_D)), FRAME, True),
    "seam_n": (probes("seam_n", NARROW, TOP, P.M3_POCKET_H - 1, seam_screws()), BOTTOMS, False),
    "seam_w": (probes("seam_w", THIN, TOP, P.M3_POCKET_H - 1, around(seam_screws(), P.M3_POCKET_D)), BOTTOMS, True),
    "tray_n": (probes("tray_n", P.M4_INSERT_OD - 1.2, 0, -(P.M4_INSERT_LEN - 1), L.tray_points()), BOTTOMS, False),
    "tray_w": (probes("tray_w", THIN, 0, -(P.M4_INSERT_LEN - 1), around(L.tray_points(), P.M4_INSERT_OD)), BOTTOMS, True),
    "holes": (probes("holes", 0, P.CASE_H + 1, P.PLATE_T + 2, plate_holes()), PLATES, False),
}
def cyl_probes(key, items):
    """Probe cylinders from (x, y, z0, diameter, height, axis) tuples."""
    cmds, names = [], []
    for i, (x, y, z, d, h, axis) in enumerate(items):
        name = f"{key}{i}"
        names.append(name)
        cmds.append({"command": "solid.cylinder", "params": {
            "diameter": d, "height": h, "base": [x, y, z], "axis": axis,
            "operation": "new", "name": name, "body_name": name}})
    return cmds, names


def ring_wall_points():
    pts = []
    ring = P.JS_BOX_POTS + 2 * (1 + P.STIFF_WALL)
    for b in (b for b in L.control_bodies() if b.name.startswith("joystick")):
        x, y = L.ev(b.xe), L.ev(b.ye)
        pts += [(x + ring / 2 - P.STIFF_WALL / 2, y), (x, y - ring / 2 + P.STIFF_WALL / 2)]
    return [(x, y, TOP - P.STIFF_DEPTH + 1, 1.2, P.STIFF_DEPTH - 2, "Z") for x, y in pts]


def nose_point(g):
    """A thin probe through the tip of a nose."""
    sign = 1 if g.nose[0] == "+" else -1
    along = sign * (P.GUIDE_WALL / 2 + g.nose_l - 0.5)
    dx, dy = (along, 0) if g.nose[1] == "X" else (0, along)
    return L.ev(g.xe) + dx, L.ev(g.ye) + dy, L.ev(g.ze) + 0.4, 0.5, 0.5, "Z"


def channel_axis(c, up, d):
    """A probe along the middle of a cable channel, `up` above its open side."""
    z = L.ev(c.ze) + up
    return (c.x0, L.ev(c.ye), z, d, c.w, "X") if c.w > c.d else (L.ev(c.xe), c.y0, z, d, c.d, "Y")


def hatch_screws():
    bx, by = L.ev(L.HATCH[0]), L.ev(L.HATCH[1])
    return [(bx + sx * (P.BATT_HATCH_X / 2 - 5), by) for sx in (1, -1)]


PROBES.update({
    "ring": (cyl_probes("ring", ring_wall_points()), PLATES, True),
    # cable channels: every wall and every nose is there, and the middle of each channel is free all along
    "guide_wall": (cyl_probes("guide_wall", [(L.ev(g.xe), L.ev(g.ye), L.ev(g.ze) + 0.5, 0.8, P.GUIDE_H - 1, "Z")
                                             for g in L.cable_guides()]), PLATES, True),
    "guide_nose": (cyl_probes("guide_nose", [nose_point(g) for g in L.cable_guides() if g.nose]), PLATES, True),
    "guide_free": (cyl_probes("guide_free", [channel_axis(c, 0.5, 0.6) for c in L.cable_channels()]), PLATES, False),
    "guide_deep": (cyl_probes("guide_deep", [channel_axis(c, P.GUIDE_H - 1.5, 2.6) for c in L.cable_channels()]), PLATES, False),
    # counterbores: a probe narrower than the bore but wider than the screw hole stands free in each
    "cbore_plate": (cyl_probes("cbore_plate", [(s.x, s.y, P.CASE_H - P.CBORE_DEPTH + 0.3, P.CBORE_D - 1, 2.5, "Z")
                                               for s in L.plate_screws()]), PLATES, False),
    "cbore_bottom": (cyl_probes("cbore_bottom", [(x, y, 0.3, P.CBORE_D - 1, 2.5, "Z") for x, y in frame_screws()]),
                     BOTTOMS, False),
    "hatch_csk": (cyl_probes("hatch_csk", [(x, y, 0.3, P.CBORE_D - 1, 2.5, "Z") for x, y in hatch_screws()]),
                  ["battery_hatch"], False),
    # thin pockets under switches, encoders and joysticks: plate only THIN_T thick there
    # joystick: diagonally into a pocket corner, outside the round hole
    "thin": (cyl_probes("thin", [(c.x + (18 if c.kind == "joystick" else 5.5) * (1 if c.x > 0 else -1),
                                  c.y + (18 if c.kind == "joystick" else 0),
                                  P.CASE_H - P.PLATE_T + 0.5, 1.2, P.PLATE_T - P.THIN_T - 1, "Z")
                                 for c in L.cutouts() if c.kind in ("toggle", "encoder", "joystick")]), PLATES, False),
})
def fastener_bodies(f):
    return [f.name, f"{f.name}h"] if f.kind == "screw" and f.head else [f.name]


def fastener_names():
    names = []
    for f in FA.fasteners() + FA.face_fasteners():
        names += fastener_bodies(f)
    return names


def fastener_hit_allowed(a, b):
    """Overlaps that are the point: a screw in its insert or in its head, an M2.5 screw in the joystick
    box (its thread), a board screw inside the board's zone."""
    if a.startswith("F_") and b.startswith("F_"):
        return True
    for f, other in ((a, b), (b, a)):
        if f.startswith("F_js_") and other.startswith(("V_joystick", "V_jsflange")):
            return True
        if f.startswith("F_disp") and other.startswith("V_display_nut"):
            return True
        if f.startswith("F_nav") and other == "V_nav_board":
            return True
        if f.startswith("F_board") and other == "V_main_pcb":
            return True
    return False


def battery_box_probes():
    """Cylinders inside walls, lip and pack stops, and one through the notch for the board connector."""
    box, batt = L.battery_box(), next(b for b in L.inner_parts() if b.name == "battery")
    plug = next(b for b in L.inner_parts() if b.name == "battery_plug")
    by, top, w = (box.y0 + box.y1) / 2, L.battery_box_top(), P.BATT_BOX_WALL
    walls = [(x, y, P.BOTTOM_T + 3, 1, 6, "Z") for x, y in
             ((box.x0 + w / 2, by), (box.x1 - w / 2, by), (-15, box.y0 + w / 2), (15, box.y1 - w / 2))]
    lip = [(15, box.y0 + w + P.BATT_LIP / 2, top - P.BATT_LIP_T + 0.5, 1, 1, "Z")]
    stops = [(x, batt.y1 + 3, P.BOTTOM_T + 3, 1, 6, "Z") for x in L.BATT_STOP_X]
    notch = [((plug.x0 + plug.x1) / 2, box.y1 - w - 1, L.ev(plug.ze) + 3.5, 6, w + 2, "Y"),
             ((plug.x0 + plug.x1) / 2, box.y1 - w / 2, top - 3, 1.5, 4, "Z")]     # open at the top
    return walls + lip + stops, notch


def opening_probes():
    """A cylinder through each opening of the frame wall, as wide as the opening is high (less 1 mm)."""
    out = []
    for o in L.wall_openings():
        x, y, z = (o.x0 + o.x1) / 2, (o.y0 + o.y1) / 2, L.ev(o.ze) + o.h / 2
        out.append((o.x0, y, z, o.h - 1, o.w, "X") if o.axis == "X" else (x, o.y0, z, o.h - 1, o.d, "Y"))
    return out


def board_support_probes(d):
    return [(L.ev(s.xe), L.ev(s.ye), P.BOARD_Z - P.M2_POCKET_H + 0.5, d, P.M2_POCKET_H - 1, "Z")
            for s in L.supports() if s.carries == "main_pcb"]


PROBES.update({
    "batt_walls": (cyl_probes("batt_walls", battery_box_probes()[0]), BOTTOMS, True),
    "batt_notch": (cyl_probes("batt_notch", battery_box_probes()[1]), BOTTOMS, False),
    "wall_open": (cyl_probes("wall_open", opening_probes()), FRAME, False),
    "board_n": (cyl_probes("board_n", board_support_probes(P.M2_POCKET_D - 0.8)), BOTTOMS + FRAME, False),
    "board_w": (cyl_probes("board_w", around(board_support_probes(THIN), P.M2_POCKET_D)), BOTTOMS + FRAME, True),
    # a screwdriver (and the 3.8 mm screw head) comes straight down to every screw of the board
    "driver": (cyl_probes("driver", [(L.ev(b.xe), L.ev(b.ye), P.BOARD_Z + P.BOARD_T + 0.2, 4.2, P.CASE_H - P.BOARD_Z, "Z")
                                     for b in L.supports() if b.carries == "main_pcb"]), BOTTOMS + FRAME, False),
})


def face_probes(key, beside):
    """Probes in the insert pockets behind the tilted face, built in its frame and moved there."""
    items = []
    for f in (f for f in FA.face_fasteners() if f.kind == "insert"):
        d = {"M3": P.M3_POCKET_D, "M2": P.M2_POCKET_D}[f.size]
        item = (L.ev(f.xe), L.ev(f.ye), f.z0 + 0.5, THIN if beside else d - 0.8, f.length - 1, "Z")
        items += around([item], d) if beside else [item]
    cmds, names = cyl_probes(key, items)
    cmds.append({"command": "solid.move", "params": {"bodies": names, "axis": [1, 0, 0], "angle": f"{P.TILT_DEG} deg"}})
    cmds.append({"command": "solid.move", "params": {"bodies": names, "translate": [
        0, L.ev(L.HOUSING_Y0), P.CASE_H + P.HOUSING_FRONT_H + 0.01]}})
    return cmds, names


PROBES.update({
    "face_n": (face_probes("face_n", False), ["housing"], False),
    "face_w": (face_probes("face_w", True), ["housing"], True),
})
GROUPS = {   # key: bodies checked against each other
    "frame": FRAME,
    "plates_frame": PLATES + FRAME,
    "vitamins": all_vitamins(),
    "all": PRINTED + all_vitamins(),
    "fasteners": fastener_names() + PRINTED + all_vitamins(),
}


# The housing stands on the plates; SolidCraft 0.30.1 reports that face contact as a large bogus
# overlap (its intersect returns a body spanning both parts). Lifted by 0.01 mm it reports none, and a
# real overlap is far deeper than that.
LIFT = {"command": "solid.move", "params": {
    "bodies": ["housing", *BARS, *housing_vitamin_names(),
               *(n for f in FA.face_fasteners() for n in fastener_bodies(f))], "translate": [0, 0, 0.01]}}


def interferences(cmds: list, keys: list) -> tuple[list, dict]:
    res = run_script(cmds)
    found = [r for c, r in zip(cmds, res) if c["command"] == "inspect.interference"]
    for r in found:
        assert not r.get("unchecked"), r.get("unchecked")
    return res, {k: r["interferences"] for k, r in zip(keys, found)}


@pytest.fixture(scope="module")
def checks(design) -> dict:
    """One session: measure, then intersect everything once. Slow pairs (top plates against bottom, each
    screw against its insert) are in one query only. Each group picks its pairs from the result."""
    every = GROUPS["fasteners"]
    assert all(set(names) <= set(every) for names in GROUPS.values())
    screws = [n for n in fastener_names() if n.endswith("_s")]
    inserts = [n for n in every if n.startswith("F_") and n not in screws]
    others = [n for n in every if n not in {*PLATES, *BOTTOMS, *screws, *inserts}]
    queries = [PLATES + BOTTOMS, [n for n in every if n not in PLATES], PLATES + screws + others, PLATES + inserts]
    covered = {pair for names in queries for pair in combinations(sorted(names), 2)}
    assert covered == set(combinations(sorted(every), 2))
    cmds = [{"command": "document.inspect", "params": {"measure": True}}, LIFT]
    cmds += [{"command": "inspect.interference", "params": {"bodies": names}} for names in queries]
    res, found = interferences(cmds, range(len(queries)))
    hits = {frozenset((h["a"], h["b"])): h for k in found for h in found[k]}
    out = {key: [h for pair, h in hits.items() if pair <= set(names)] for key, names in GROUPS.items()}
    out["bodies"] = {b["name"]: b for b in res[0]["bodies"]}
    return out


@pytest.fixture(scope="module")
def probed(design) -> dict:
    """One session: every probe set against its bodies."""
    cmds = [LIFT]
    for (make, names), against, _ in PROBES.values():
        cmds += make + [{"command": "inspect.interference", "params": {"bodies": names + against}}]
    return interferences(cmds, list(PROBES))[1]


@pytest.fixture(scope="module")
def bodies(checks) -> dict:
    return checks["bodies"]


def pairs(hits):
    return [(h["a"], h["b"]) for h in hits]


def probe_hits(probed, key):
    (_, names), _, _ = PROBES[key]
    return {n for h in probed[key] for n in (h["a"], h["b"]) if n in names}


# --- build and bought parts ----------------------------------------------------------------------

def test_design_builds_clean(build_problems):
    assert build_problems == []


def test_no_sub_pcbs_left(bodies):
    assert [n for n in bodies if n.startswith("V_pcb_")] == []


def test_vitamin_bodies_present(bodies):
    assert [n for n in all_vitamins() if n not in bodies] == []


def test_vitamins_follow_layout(bodies):
    for b in L.control_bodies() + L.inner_parts():
        box = bodies[f"V_{b.name}"]["bbox"]
        assert abs(box["min"][0] - b.x0) < 0.05 and abs(box["max"][1] - b.y1) < 0.05, b.name


def test_no_vitamin_collides(checks):
    hits = [p for p in pairs(checks["vitamins"]) if set(p) != {"V_power_button", "V_power_nut"}]
    assert hits == []


def test_all_printed_parts_clear_vitamins(checks):
    hits = [p for p in pairs(checks["all"]) if set(p) != {"V_power_button", "V_power_nut"}]
    assert hits == []


# --- frame ---------------------------------------------------------------------------------------

def test_frame_bodies_present(bodies):
    assert [n for n in FRAME if n not in bodies] == []


def test_frame_outer_bbox(bodies):
    lo = [min(bodies[n]["bbox"]["min"][i] for n in FRAME) for i in range(3)]
    hi = [max(bodies[n]["bbox"]["max"][i] for n in FRAME) for i in range(3)]
    ow, od = P.PANEL_W / 2 + P.WALL_T, P.PANEL_D / 2 + P.WALL_T
    for got, want in zip(lo + hi, [-ow, -od, 0, ow, od, P.CASE_H]):
        assert abs(got - want) < 0.05


def test_frame_parts_fit_bed(bodies):
    assert [n for n in FRAME if not fits_bed(bodies[n])] == []


def test_frame_parts_do_not_overlap(checks):
    assert pairs(checks["frame"]) == []


def test_front_and_rear_profiles_span_the_seam(bodies):
    # one piece across x = 0, so both plates and both bottom halves screw into the same part
    for n in ("profile_front", "profile_rear"):
        assert bodies[n]["bbox"]["min"][0] < -50 and bodies[n]["bbox"]["max"][0] > 50, n
        assert fits_bed(bodies[n]), n


def test_frame_pieces_are_single_solids(bodies):
    # a piece made of two disconnected lumps would print as two parts with one name
    for n in FRAME:
        lo, hi = bodies[n]["bbox"]["min"], bodies[n]["bbox"]["max"]
        assert min(hi[0] - lo[0], hi[1] - lo[1]) <= P.CAP_LEN + 0.05, n


def test_every_frame_piece_holds_a_plate_screw(bodies):
    owners = set()
    for x, y in frame_screws():
        hits = [n for n in FRAME if bodies[n]["bbox"]["min"][0] <= x <= bodies[n]["bbox"]["max"][0]
                and bodies[n]["bbox"]["min"][1] <= y <= bodies[n]["bbox"]["max"][1]]
        assert len(hits) == 1, (x, y, hits)
        owners.add(hits[0])
    assert owners == set(FRAME)


@pytest.mark.parametrize("key", ["plateins_n", "plateins_w", "botins_n", "botins_w"])
def test_frame_insert_pockets(probed, key):
    """A narrow probe stands free in every pocket; thin ones hit the material on its four sides."""
    (_, names), _, should_hit = PROBES[key]
    assert probe_hits(probed, key) == (set(names) if should_hit else set())


# --- plates --------------------------------------------------------------------------------------

def test_plates_present_and_flat(bodies):
    for n in PLATES:
        lo, hi = bodies[n]["bbox"]["min"], bodies[n]["bbox"]["max"]
        assert abs(hi[2] - P.CASE_H) < 0.05, n
        # flat top; the cable channels reach furthest below the plate
        assert hi[2] - lo[2] <= P.PLATE_T + max(P.SLEEVE_H, P.GUIDE_H) + 0.05, n


def test_plates_split_at_seam(bodies):
    assert bodies["plate_l"]["bbox"]["max"][0] <= -0.09
    assert bodies["plate_r"]["bbox"]["min"][0] >= 0.09


def test_plates_fit_bed(bodies):
    assert [n for n in PLATES if not fits_bed(bodies[n])] == []


def test_plates_inside_frame(checks):
    assert pairs(checks["plates_frame"]) == []


def test_plate_holes_open(probed):
    """A probe standing in every cut-out and screw hole of the plates touches no plate."""
    assert probe_hits(probed, "holes") == set()


# --- display housing -----------------------------------------------------------------------------

def test_housing_present_and_fits_bed(bodies):
    assert "housing" in bodies and fits_bed(bodies["housing"])


def test_housing_spans_seam(bodies):
    lo, hi = bodies["housing"]["bbox"]["min"], bodies["housing"]["bbox"]["max"]
    assert lo[0] < 0 < hi[0] and abs(lo[2] - P.CASE_H) < 0.05


def test_housing_vitamins_present(bodies):
    assert [n for n in housing_vitamin_names() if n not in bodies] == []


def test_bottom_bodies_present_and_fit_bed(bodies):
    assert [n for n in BOTTOMS if n not in bodies or not fits_bed(bodies[n])] == []


def test_bottom_outside_flat(bodies):
    for n in ("bottom_l", "bottom_r"):
        assert abs(bodies[n]["bbox"]["min"][2]) < 0.01, n
    assert min(b["bbox"]["min"][2] for b in bodies.values()) > -0.01


@pytest.mark.parametrize("key", ["tray_n", "tray_w", "seam_n", "seam_w"])
def test_bottom_insert_pockets(probed, key):
    """Tray inserts on the grid, plate inserts in the seam posts."""
    (_, names), _, should_hit = PROBES[key]
    assert probe_hits(probed, key) == (set(names) if should_hit else set())


@pytest.mark.parametrize("key", ["ring", "guide_wall", "guide_nose", "guide_free", "guide_deep", "hatch_csk", "cbore_plate", "cbore_bottom",
                                 "thin", "batt_walls", "batt_notch", "wall_open", "board_n", "board_w", "driver", "face_n", "face_w"])
def test_improvements_present(probed, key):
    """Stiffening ring under the plate, cable channels complete and free,
    countersinks open in the battery hatch."""
    (_, names), _, should_hit = PROBES[key]
    assert probe_hits(probed, key) == (set(names) if should_hit else set())


def test_battery_hatch_flush_and_thick(bodies):
    h = bodies["battery_hatch"]["bbox"]
    assert abs(h["min"][2]) < 0.01 and abs(h["max"][2] - P.HATCH_T) < 0.01


def test_fasteners_present(bodies):
    assert [n for n in fastener_names() if n not in bodies] == []


def test_fasteners_hit_nothing_they_should_not(checks):
    """Screw too long, head in the way, nut on top of a neighbour: any overlap other than the
    intended ones (screw in insert / thread / board zone) and other than printed vs bought parts."""
    printed = set(PRINTED)
    bad = [(h["a"], h["b"]) for h in checks["fasteners"]
           if (h["a"].startswith("F_") or h["b"].startswith("F_")) and not fastener_hit_allowed(h["a"], h["b"])]
    assert bad == []
