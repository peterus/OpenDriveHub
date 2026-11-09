from itertools import combinations

import pytest

import case_params as P
import layout as L

PLATES = ("plate_l", "plate_r")


def rect(c):
    """Keep-out rectangle (x0, y0, x1, y1) of a cut-out."""
    return (c.x - c.keepout_w / 2, c.y - c.keepout_d / 2, c.x + c.keepout_w / 2, c.y + c.keepout_d / 2)


def gap(a, b):
    """Distance between two rectangles; negative when they overlap."""
    dx = max(a[0] - b[2], b[0] - a[2])
    dy = max(a[1] - b[3], b[1] - a[3])
    return max(dx, dy) if dx < 0 or dy < 0 else (dx * dx + dy * dy) ** 0.5


def on_plates():
    return [c for c in L.cutouts() if c.surface in PLATES]


def test_counts():
    kinds = [c.kind for c in L.cutouts()]
    assert {k: kinds.count(k) for k in set(kinds)} == {
        "joystick": 2, "toggle": 6, "illum": 6, "encoder": 2, "nav": 3}


def test_no_cutout_near_seam():
    for c in on_plates():
        x0, _, x1, _ = rect(c)
        assert min(abs(x0), abs(x1)) >= P.SEAM_CLEAR and x0 * x1 > 0, c.name


def test_sub_pcbs_clear_seam():
    for p in L.sub_pcbs():
        if p.surface in PLATES:
            assert p.x0 * p.x1 > 0 and min(abs(p.x0), abs(p.x1)) >= P.SEAM_CLEAR, p.name


def test_cutouts_on_their_own_plate():
    for c in on_plates():
        assert (c.x > 0) == (c.surface == "plate_r"), c.name


def test_cutouts_inside_plate_margin():
    for c in on_plates():
        x0, y0, x1, y1 = rect(c)
        assert max(abs(x0), abs(x1)) <= P.PANEL_W / 2 - P.EDGE_MARGIN, c.name
        assert y0 >= -P.PANEL_D / 2 + P.EDGE_MARGIN and y1 <= P.PANEL_D / 2 - P.EDGE_MARGIN, c.name


def test_cutouts_do_not_overlap():
    for a, b in combinations(L.cutouts(), 2):
        if a.surface == b.surface:
            assert gap(rect(a), rect(b)) >= P.MIN_GAP - 1e-9, (a.name, b.name)


def test_plate_cutouts_clear_housing():
    hx0, hy0, hx1, hy1 = L.housing_footprint()
    for c in on_plates():
        assert gap(rect(c), (hx0, hy0, hx1, hy1)) >= P.MIN_GAP, c.name


def test_nav_row_on_housing():
    nav = sorted((c for c in L.cutouts() if c.kind == "nav"), key=lambda c: c.x)
    assert all(c.surface == "housing" for c in nav)
    assert [round(b.x - a.x, 6) for a, b in zip(nav, nav[1:])] == [P.NAV_PITCH, P.NAV_PITCH]
    hx0, hy0, hx1, hy1 = L.housing_footprint()
    assert all(hx0 < c.x < hx1 and hy0 < c.y < hy1 for c in nav)


@pytest.mark.parametrize("kind, pitch", [("toggle", P.TOGGLE_PITCH), ("illum", P.ILLUM_PITCH)])
def test_cluster_pitches_kept(kind, pitch):
    for surface in PLATES:
        row = sorted((c for c in L.cutouts() if c.kind == kind and c.surface == surface), key=lambda c: c.x)
        assert len(row) == 3 and len({c.y for c in row}) == 1
        assert [round(b.x - a.x, 6) for a, b in zip(row, row[1:])] == [pitch, pitch]


def test_mirror_symmetric():
    left = {(c.kind, round(-c.x, 6), round(c.y, 6)) for c in L.cutouts() if c.surface == "plate_l"}
    right = {(c.kind, round(c.x, 6), round(c.y, 6)) for c in L.cutouts() if c.surface == "plate_r"}
    assert left == right


def test_screws_clear_cutouts():
    for s in L.plate_screws():
        assert abs(s.x) >= P.SEAM_CLEAR, s
        for c in on_plates():
            assert gap(rect(c), (s.x, s.y, s.x, s.y)) >= P.SCREW_CLEAR + s.d / 2, (s, c.name)


def test_screws_on_every_plate_edge():
    screws = L.plate_screws()
    for side in (-1, 1):
        mine = [s for s in screws if s.x * side > 0]
        assert any(abs(s.x) > P.PANEL_W / 2 - P.LEDGE_W for s in mine)        # outer side edge
        assert any(s.y < -P.PANEL_D / 2 + P.LEDGE_W for s in mine)            # front edge
        assert any(s.support == "seam_rib" for s in mine)                     # seam
        edge = sorted(s.y for s in mine if abs(s.x) > P.PANEL_W / 2 - P.LEDGE_W)
        assert all(b - a <= 80 for a, b in zip(edge, edge[1:]))


def test_printed_parts_fit_bed():
    for o in L.printed_outlines():
        assert sorted((o.w, o.d, o.h))[1] <= P.BED_USABLE, o.name


def test_housing_footprint_follows_tilt():
    flat = L.housing_footprint(tilt_deg=15)
    steep = L.housing_footprint(tilt_deg=35)
    assert flat[1] < steep[1]           # a steeper face reaches less far toward the user
    assert flat[3] == steep[3] == P.PANEL_D / 2 + P.HOUSING_OVERHANG
