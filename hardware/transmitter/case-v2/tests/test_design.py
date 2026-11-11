"""Design checks through solidcraft-cli.

Loading the design rebuilds its whole timeline (tens of seconds), so every interference and probe
check runs in one session (the `checks` fixture); only the tilt walk needs a session of its own.
"""

from math import radians, sin

import pytest

import case_params as P
import fasteners as FA
import layout as L
from conftest import run_script

FRAME = ["cap_fl", "cap_fr", "cap_rl", "cap_rr", "profile_front", "profile_rear",
         "profile_side_l", "profile_side_r"]
PLATES = ["plate_l", "plate_r"]
BOTTOMS = ["bottom_l", "bottom_r", "battery_hatch"]
PRINTED = FRAME + PLATES + ["housing"] + BOTTOMS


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
NARROW, WIDE = P.M3_POCKET_D - 0.8, P.M3_POCKET_D + 2
PROBES = {   # key: (probe set, bodies it is checked against, every probe should hit)
    "plateins_n": (probes("plateins_n", NARROW, TOP, P.M3_POCKET_H - 1, frame_screws()), FRAME, False),
    "plateins_w": (probes("plateins_w", WIDE, TOP, P.M3_POCKET_H - 1, frame_screws()), FRAME, True),
    "botins_n": (probes("botins_n", NARROW, P.BOTTOM_T, -(P.M3_POCKET_H - 1), frame_screws()), FRAME, False),
    "botins_w": (probes("botins_w", WIDE, P.BOTTOM_T, -(P.M3_POCKET_H - 1), frame_screws()), FRAME, True),
    "seam_n": (probes("seam_n", NARROW, TOP, P.M3_POCKET_H - 1, seam_screws()), BOTTOMS, False),
    "seam_w": (probes("seam_w", WIDE, TOP, P.M3_POCKET_H - 1, seam_screws()), BOTTOMS, True),
    "tray_n": (probes("tray_n", P.M4_INSERT_OD - 1.2, 0, -(P.M4_INSERT_LEN - 1), L.tray_points()), BOTTOMS, False),
    "tray_w": (probes("tray_w", P.M4_INSERT_OD + 3, 0, -(P.M4_INSERT_LEN - 1), L.tray_points()), BOTTOMS, True),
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


def hatch_screws():
    bx, by = L.ev(L.BATTERY[0]), L.ev(L.BATTERY[1])
    return [(sx * (P.BATT_HATCH_X / 2 - 5), by) for sx in (1, -1)]


PROBES.update({
    "ring": (cyl_probes("ring", ring_wall_points()), PLATES, True),
    "anchor_slot": (cyl_probes("anchor_slot", [(L.ev(a.xe), L.ev(a.ye) - 2, P.BOTTOM_T + 0.4, 0.8, 4, "Y")
                                              for a in L.cable_anchors()]), BOTTOMS, False),
    "anchor_roof": (cyl_probes("anchor_roof", [(L.ev(a.xe), L.ev(a.ye), P.BOTTOM_T + P.ANCHOR_SLOT[1] + 0.3, 1,
                                                0.8, "Z") for a in L.cable_anchors()]), BOTTOMS, True),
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
def fastener_names():
    names = []
    for f in FA.fasteners():
        names.append(f.name)
        if f.kind == "screw" and f.head:
            names.append(f"{f.name}h")
    return names


def fastener_hit_allowed(a, b):
    """Overlaps that are the point: a screw in its insert or in its head, an M2.5 screw in the joystick
    box (its thread), a board screw inside the board's zone."""
    if a.startswith("F_") and b.startswith("F_"):
        return True
    for f, other in ((a, b), (b, a)):
        if f.startswith("F_js_") and other.startswith(("V_joystick", "V_jsflange")):
            return True
        if f.startswith("F_board") and other in ("V_main_pcb", "V_io_pcb"):
            return True
    return False


def battery_box_probes():
    box = L.battery_box()
    bx, by = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
    top, w = L.battery_box_top(), P.BATT_BOX_WALL
    walls = [(box.x0 + w / 2, by, P.BOTTOM_T + 3, 1, 6, "Z"), (bx - 15, box.y1 - w / 2, P.BOTTOM_T + 3, 1, 6, "Z"),
             (bx + 15, box.y0 + w / 2, P.BOTTOM_T + 3, 1, 6, "Z")]
    lip = [(box.x0 + w + P.BATT_LIP / 2, by, top - P.BATT_LIP_T + 0.5, 1, 1, "Z")]
    hz, hy = top - P.BATT_LIP_T - P.BATT_PLUG_HOLE[1] / 2, P.BATT_PLUG_HOLE[0]
    plug = [(box.x1 - w - 1, by, hz, hy - 3, w + 2, "X")]
    return walls + lip, plug


PROBES.update({
    "batt_walls": (cyl_probes("batt_walls", battery_box_probes()[0]), BOTTOMS, True),
    "batt_plug": (cyl_probes("batt_plug", battery_box_probes()[1]), BOTTOMS, False),
})
GROUPS = {   # key: bodies checked against each other
    "frame": FRAME,
    "plates_frame": PLATES + FRAME,
    "vitamins": all_vitamins(),
    "all": PRINTED + all_vitamins(),
    "fasteners": fastener_names() + PRINTED + all_vitamins(),
}


@pytest.fixture(scope="module")
def checks(design) -> dict:
    """One session: measure, then (housing lifted 0.01 mm) every probe set and group interference.

    The housing stands on the plates; SolidCraft 0.30.1 reports that face contact as a large bogus
    overlap (its intersect returns a body spanning both parts). Lifted by 0.01 mm it reports none,
    and a real overlap is far deeper than that."""
    cmds = [{"command": "document.inspect", "params": {"measure": True}},
            {"command": "solid.move", "params": {"bodies": ["housing"], "translate": [0, 0, 0.01]}}]
    keys = []
    for key, ((make, names), against, _) in PROBES.items():
        cmds += make + [{"command": "inspect.interference", "params": {"bodies": names + against}}]
        keys.append(key)
    for key, names in GROUPS.items():
        cmds.append({"command": "inspect.interference", "params": {"bodies": names}})
        keys.append(key)
    res = run_script(cmds)
    interferences = [r for c, r in zip(cmds, res) if c["command"] == "inspect.interference"]
    for r in interferences:
        assert not r.get("unchecked"), r.get("unchecked")
    out = {k: r["interferences"] for k, r in zip(keys, interferences)}
    out["bodies"] = {b["name"]: b for b in res[0]["bodies"]}
    return out


@pytest.fixture(scope="module")
def bodies(checks) -> dict:
    return checks["bodies"]


def pairs(hits):
    return [(h["a"], h["b"]) for h in hits]


def probe_hits(checks, key):
    (_, names), _, _ = PROBES[key]
    return {n for h in checks[key] for n in (h["a"], h["b"]) if n in names}


# --- build and bought parts ----------------------------------------------------------------------

def test_design_builds_clean(build_report):
    bad = [line for line in build_report.splitlines() if line.startswith(("FAIL", "WARN", "SKETCH"))]
    assert not bad, bad


def test_no_sub_pcbs_left(bodies):
    assert [n for n in bodies if n.startswith("V_pcb_")] == []


def test_vitamin_bodies_present(bodies):
    assert [n for n in all_vitamins() if n not in bodies] == []


def test_vitamins_follow_layout(bodies):
    for b in L.control_bodies() + L.inner_parts():
        box = bodies[f"V_{b.name}"]["bbox"]
        assert abs(box["min"][0] - b.x0) < 0.05 and abs(box["max"][1] - b.y1) < 0.05, b.name


def test_no_vitamin_collides(checks):
    assert pairs(checks["vitamins"]) == []


def test_all_printed_parts_clear_vitamins(checks):
    assert pairs(checks["all"]) == []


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
def test_frame_insert_pockets(checks, key):
    """A narrow probe stands free in every pocket; a wide one hits the material around it."""
    (_, names), _, should_hit = PROBES[key]
    assert probe_hits(checks, key) == (set(names) if should_hit else set())


# --- plates --------------------------------------------------------------------------------------

def test_plates_present_and_flat(bodies):
    for n in PLATES:
        lo, hi = bodies[n]["bbox"]["min"], bodies[n]["bbox"]["max"]
        assert abs(hi[2] - P.CASE_H) < 0.05, n
        # flat top; only the button sleeves reach below the plate
        assert hi[2] - lo[2] <= P.PLATE_T + P.SLEEVE_H + 0.05, n


def test_plates_split_at_seam(bodies):
    assert bodies["plate_l"]["bbox"]["max"][0] <= -0.09
    assert bodies["plate_r"]["bbox"]["min"][0] >= 0.09


def test_plates_fit_bed(bodies):
    assert [n for n in PLATES if not fits_bed(bodies[n])] == []


def test_plates_inside_frame(checks):
    assert pairs(checks["plates_frame"]) == []


def test_plate_holes_open(checks):
    """A probe standing in every cut-out and screw hole of the plates touches no plate."""
    assert probe_hits(checks, "holes") == set()


# --- display housing -----------------------------------------------------------------------------

def test_housing_present_and_fits_bed(bodies):
    assert "housing" in bodies and fits_bed(bodies["housing"])


def test_housing_spans_seam(bodies):
    lo, hi = bodies["housing"]["bbox"]["min"], bodies["housing"]["bbox"]["max"]
    assert lo[0] < 0 < hi[0] and abs(lo[2] - P.CASE_H) < 0.05


def test_housing_vitamins_present(bodies):
    assert [n for n in housing_vitamin_names() if n not in bodies] == []


def test_housing_tilt_follows_parameter(design):
    cmds = []
    for tilt in (10, 25, 15):
        cmds += [{"command": "parameters.change", "params": {"name": "TILT_DEG", "expression": f"{tilt} deg"}},
                 {"command": "document.inspect", "params": {"measure": True}}]
    res = run_script(cmds)
    face = L.housing_face_len()
    for k, tilt in enumerate((10, 25, 15)):
        h = {b["name"]: b for b in res[2 * k + 1]["bodies"]}["housing"]
        top = P.CASE_H + P.HOUSING_FRONT_H + face * sin(radians(tilt))
        assert abs(h["bbox"]["max"][2] - top) < 0.1, (tilt, h["bbox"])
        assert abs(h["bbox"]["min"][1] - L.housing_footprint(tilt_deg=tilt)[1]) < 0.1, tilt


# --- bottom --------------------------------------------------------------------------------------

def test_bottom_bodies_present_and_fit_bed(bodies):
    assert [n for n in BOTTOMS if n not in bodies or not fits_bed(bodies[n])] == []


def test_bottom_outside_flat(bodies):
    for n in ("bottom_l", "bottom_r"):
        assert abs(bodies[n]["bbox"]["min"][2]) < 0.01, n
    assert min(b["bbox"]["min"][2] for b in bodies.values()) > -0.01


@pytest.mark.parametrize("key", ["tray_n", "tray_w", "seam_n", "seam_w"])
def test_bottom_insert_pockets(checks, key):
    """Tray inserts on the grid, plate inserts in the seam posts."""
    (_, names), _, should_hit = PROBES[key]
    assert probe_hits(checks, key) == (set(names) if should_hit else set())


def test_vib_motor_sits_on_bottom(bodies):
    assert abs(bodies["V_vib_motor"]["bbox"]["min"][2] - P.BOTTOM_T) < 0.01


@pytest.mark.parametrize("key", ["ring", "anchor_slot", "anchor_roof", "hatch_csk", "cbore_plate", "cbore_bottom",
                                 "thin", "batt_walls", "batt_plug"])
def test_improvements_present(checks, key):
    """Stiffening ring under the plate, tie slots open under a roof,
    countersinks open in the battery hatch."""
    (_, names), _, should_hit = PROBES[key]
    assert probe_hits(checks, key) == (set(names) if should_hit else set())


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
