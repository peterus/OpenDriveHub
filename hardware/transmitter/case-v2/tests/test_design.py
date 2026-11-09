import layout as L


def vitamin_names():
    return [f"V_{b.name}" for b in L.control_bodies() + L.inner_parts()]


def test_design_builds_clean(build_report):
    bad = [line for line in build_report.splitlines() if line.startswith(("FAIL", "WARN", "SKETCH"))]
    assert not bad, bad


def test_no_sub_pcbs_left(bodies):
    assert [n for n in bodies if n.startswith("V_pcb_")] == []


def test_vitamin_bodies_present(bodies):
    missing = [n for n in vitamin_names() if n not in bodies]
    assert not missing, missing


def test_vitamins_follow_layout(bodies):
    for b in L.control_bodies() + L.inner_parts():
        box = bodies[f"V_{b.name}"]["bbox"]
        assert abs(box["min"][0] - b.x0) < 0.05 and abs(box["max"][1] - b.y1) < 0.05, b.name


import case_params as P

FRAME = ["cap_fl", "cap_fr", "cap_rl", "cap_rr", "profile_front_l", "profile_front_r",
         "profile_rear_l", "profile_rear_r", "profile_side_l", "profile_side_r"]


def fits_bed(body):
    lo, hi = body["bbox"]["min"], body["bbox"]["max"]
    return sorted(h - l for l, h in zip(lo, hi))[1] <= P.BED_USABLE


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


def test_frame_parts_do_not_overlap(interference):
    assert interference(FRAME) == []


def test_front_profile_split_at_seam(bodies):
    assert bodies["profile_front_l"]["bbox"]["max"][0] <= 0.01
    assert bodies["profile_front_r"]["bbox"]["min"][0] >= -0.01


def test_frame_pieces_are_single_solids(bodies):
    # a piece made of two disconnected lumps would print as two parts with one name
    for n in FRAME:
        lo, hi = bodies[n]["bbox"]["min"], bodies[n]["bbox"]["max"]
        assert min(hi[0] - lo[0], hi[1] - lo[1]) <= P.CAP_LEN + 0.05, n


def test_every_frame_piece_holds_a_plate_screw(bodies):
    owners = set()
    for s in (s for s in L.plate_screws() if s.support == "frame"):
        hits = [n for n in FRAME if bodies[n]["bbox"]["min"][0] <= s.x <= bodies[n]["bbox"]["max"][0]
                and bodies[n]["bbox"]["min"][1] <= s.y <= bodies[n]["bbox"]["max"][1]]
        assert len(hits) == 1, (s, hits)
        owners.add(hits[0])
    assert owners == set(FRAME)


def probes(diameter, top, depth, screws):
    """Probe cylinders standing in the pockets: names and the commands that make them."""
    cmds, names = [], []
    for i, s in enumerate(screws):
        names.append(f"probe{i}")
        cmds.append({"command": "solid.cylinder", "params": {
            "diameter": diameter, "height": depth, "base": [s.x, s.y, top - depth - 0.5],
            "operation": "new", "name": f"probe{i}", "body_name": f"probe{i}"}})
    return cmds, names


def test_frame_has_plate_insert_pockets(design):
    from conftest import run_script
    screws = [s for s in L.plate_screws() if s.support == "frame"]
    top = P.CASE_H - P.PLATE_T
    for diameter, should_hit in ((P.M3_POCKET_D - 0.8, False), (P.M3_POCKET_D + 2, True)):
        cmds, names = probes(diameter, top, P.M3_POCKET_H - 1, screws)
        res = run_script(cmds + [{"command": "inspect.interference", "params": {"bodies": names + FRAME}}])[-1]
        hit = {n for pair in res["interferences"] for n in (pair["a"], pair["b"]) if n.startswith("probe")}
        assert hit == (set(names) if should_hit else set()), (diameter, sorted(hit))


PLATES = ["plate_l", "plate_r"]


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


def test_plates_inside_frame(interference):
    assert interference(PLATES + FRAME) == []


def test_printed_parts_clear_vitamins(interference):
    names = vitamin_names()
    hits = [h for h in interference(PLATES + FRAME + names)
            if (h["a"] in names) != (h["b"] in names)]
    assert hits == [], [(h["a"], h["b"]) for h in hits]


def test_plate_holes_open(design):
    """A probe standing in every cut-out and screw hole of the plates touches no plate."""
    from conftest import run_script
    pts = [(c.x, c.y, min(c.w, c.d or c.w) - 1) for c in L.cutouts() if c.surface != "housing"]
    pts += [(s.x, s.y, P.M3_CLEAR_D - 1) for s in L.plate_screws() + L.housing_screws()]
    cmds, names = [], []
    for i, (x, y, d) in enumerate(pts):
        names.append(f"hp{i}")
        cmds.append({"command": "solid.cylinder", "params": {"diameter": d, "height": P.PLATE_T + 2,
                     "base": [x, y, P.CASE_H - P.PLATE_T - 1], "operation": "new", "name": f"hp{i}",
                     "body_name": f"hp{i}"}})
    res = run_script(cmds + [{"command": "inspect.interference", "params": {"bodies": names + PLATES}}])[-1]
    assert [(h["a"], h["b"]) for h in res["interferences"]] == []


def housing_vitamin_names():
    return [f"V_{b.name}" for b in L.housing_vitamins()]


def test_housing_present_and_fits_bed(bodies):
    assert "housing" in bodies and fits_bed(bodies["housing"])


def test_housing_spans_seam(bodies):
    lo, hi = bodies["housing"]["bbox"]["min"], bodies["housing"]["bbox"]["max"]
    assert lo[0] < 0 < hi[0] and abs(lo[2] - P.CASE_H) < 0.05


def test_housing_vitamins_present(bodies):
    assert [n for n in housing_vitamin_names() if n not in bodies] == []


def test_housing_clears_vitamins(design):
    # The housing stands on the plates. SolidCraft 0.30.1 reports that face contact as a large
    # bogus overlap (its intersect returns a body spanning both parts), so lift the housing by
    # 0.01 mm first; a real overlap is far deeper than that.
    from conftest import run_script
    names = vitamin_names() + housing_vitamin_names()
    res = run_script([{"command": "solid.move", "params": {"bodies": ["housing"], "translate": [0, 0, 0.01]}},
                      {"command": "inspect.interference", "params": {"bodies": ["housing"] + PLATES + FRAME + names}}])
    hits = [h for h in res[-1]["interferences"]
            if "housing" in (h["a"], h["b"]) or (h["a"] in names) != (h["b"] in names)]
    assert hits == [], [(h["a"], h["b"]) for h in hits]


def test_housing_tilt_follows_parameter(design):
    from math import radians, sin
    from conftest import run_script
    cmds = []
    for tilt in (15, 35, 25):
        cmds += [{"command": "parameters.change", "params": {"name": "TILT_DEG", "expression": f"{tilt} deg"}},
                 {"command": "document.inspect", "params": {"measure": True}}]
    res = run_script(cmds)
    face = L.housing_face_len()
    for k, tilt in enumerate((15, 35, 25)):
        h = {b["name"]: b for b in res[2 * k + 1]["bodies"]}["housing"]
        top = P.CASE_H + P.HOUSING_FRONT_H + face * sin(radians(tilt))
        assert abs(h["bbox"]["max"][2] - top) < 0.1, (tilt, h["bbox"])
        assert abs(h["bbox"]["min"][1] - L.housing_footprint(tilt_deg=tilt)[1]) < 0.1, tilt
