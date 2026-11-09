import layout as L


def vitamin_names():
    return ([f"V_{b.name}" for b in L.control_bodies()] + [f"V_{b.name}" for b in L.sub_pcbs()]
            + [f"V_{b.name}" for b in L.inner_parts()])


def test_design_builds_clean(build_report):
    bad = [line for line in build_report.splitlines() if line.startswith(("FAIL", "WARN", "SKETCH"))]
    assert not bad, bad


def test_vitamin_bodies_present(bodies):
    missing = [n for n in vitamin_names() if n not in bodies]
    assert not missing, missing


def test_vitamins_follow_layout(bodies):
    for b in L.control_bodies() + L.sub_pcbs() + L.inner_parts():
        box = bodies[f"V_{b.name}"]["bbox"]
        assert abs(box["min"][0] - b.x0) < 0.05 and abs(box["max"][1] - b.y1) < 0.05, b.name
