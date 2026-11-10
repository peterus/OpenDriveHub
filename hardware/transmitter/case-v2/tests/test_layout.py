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
        "joystick": 2, "toggle": 6, "illum": 6, "encoder": 2, "nav": 4}


def test_no_cutout_near_seam():
    for c in on_plates():
        x0, _, x1, _ = rect(c)
        assert min(abs(x0), abs(x1)) >= P.SEAM_CLEAR and x0 * x1 > 0, c.name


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
    # evenly spread under the screen: equal gaps, centred, spanning the active area
    gaps = [round(b.x - a.x, 6) for a, b in zip(nav, nav[1:])]
    assert len(set(gaps)) == 1 and abs(nav[0].x + nav[-1].x) < 1e-9
    assert abs((nav[-1].x - nav[0].x) - P.DISP_AA[0] * 3 / 4) < 1e-6
    hx0, hy0, hx1, hy1 = L.housing_footprint()
    assert all(hx0 < c.x < hx1 and hy0 < c.y < hy1 for c in nav)


def test_proportions_closer_to_square():
    # owner: not a long "lunch box" — closer to an RC transmitter, but not square
    w, d = P.PANEL_W + 2 * P.WALL_T, P.PANEL_D + 2 * P.WALL_T
    assert 1.25 <= w / d <= 1.5, w / d


def test_bed_fit_rejects_a_plate_too_deep():
    assert not L.fits_bed(150, 200, 3) and L.fits_bed(150, 190, 3) and L.fits_bed(9, 45, 190)


def dist_to_rect(px, py, r):
    dx = max(r[0] - px, 0, px - r[2])
    dy = max(r[1] - py, 0, py - r[3])
    return (dx * dx + dy * dy) ** 0.5


def joysticks():
    return [c for c in L.cutouts() if c.kind == "joystick"]


def test_toggles_clear_joystick_sweep():
    for j in joysticks():
        for t in (c for c in L.cutouts() if c.kind == "toggle"):
            assert dist_to_rect(j.x, j.y, rect(t)) >= P.JS_SWEEP_R, (j.name, t.name)


@pytest.mark.parametrize("disp_w", [P.DISP_PCB_W, 112])
def test_joystick_sweep_clears_housing(disp_w):
    hx0, hy0, hx1, hy1 = (L.ev(e, DISP_PCB_W=disp_w) for e in
                          (f"-({L.HOUSING_HALF_W})", L.HOUSING_Y0, L.HOUSING_HALF_W, L.HOUSING_Y1))
    for j in joysticks():
        assert dist_to_rect(j.x, j.y, (hx0, hy0, hx1, hy1)) >= P.JS_SWEEP_R + P.MIN_GAP, j.name


def test_joystick_uses_datasheet_size():
    for j in joysticks():
        assert (j.w, j.keepout_w) == (41, 53.5)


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
        assert L.fits_bed(o.w, o.d, o.h), o.name


def test_housing_footprint_follows_tilt():
    flat = L.housing_footprint(tilt_deg=15)
    steep = L.housing_footprint(tilt_deg=35)
    assert flat[1] < steep[1]           # a steeper face reaches less far toward the user
    assert flat[3] == steep[3] == P.PANEL_D / 2 + P.HOUSING_OVERHANG


def test_housing_screws_inside_footprint_at_tilt_ends():
    for tilt in (15, 35):
        hx0, hy0, hx1, hy1 = L.housing_footprint(tilt_deg=tilt)
        for s in L.housing_screws():
            x, y = L.ev(s.xe, TILT_DEG=tilt), L.ev(s.ye, TILT_DEG=tilt)
            assert hx0 + 5 <= x <= hx1 - 5 and hy0 + 20 <= y <= hy1 - 6, (tilt, s)


def test_cable_opening_under_housing():
    hx0, hy0, hx1, hy1 = L.housing_footprint(tilt_deg=35)
    x0, y0, x1, y1 = L.cable_opening()
    assert hx0 < x0 and x1 < hx1 and hy0 < y0 and y1 < P.PANEL_D / 2 - P.LEDGE_W


def test_inner_parts_clear_ledges():
    """Inside parts stay within the ledges, except the USB-C socket, which sits in a side profile."""
    ix, iy = P.PANEL_W / 2 - P.LEDGE_W, P.PANEL_D / 2 - P.LEDGE_W
    for b in L.inner_parts():
        if b.name == "usb_c":
            side = P.PANEL_D / 2 + P.WALL_T - P.CAP_LEN       # side profile spans |y| < side
            assert -side < b.y0 and b.y1 < side, b.name
        else:
            assert -ix < b.x0 and b.x1 < ix and -iy < b.y0 and b.y1 < iy, b.name


def boxes_overlap(a, b, gap=0.0):
    return a.x0 < b.x1 + gap and b.x0 < a.x1 + gap and a.y0 < b.y1 + gap and b.y0 < a.y1 + gap


def test_tray_grid_clears_hatch():
    hx, hy = P.BATT_HATCH
    bx, by = L.ev(L.BATTERY[0]), L.ev(L.BATTERY[1])
    for x, y in L.tray_points():
        assert abs(x - bx) > hx / 2 + 5 or abs(y - by) > hy / 2 + 5, (x, y)


def test_supports_clear_board_zones():
    """Standoffs and seam posts never stand inside another board's zone in plan view."""
    zones = {b.name: b for b in L.inner_parts()}
    for sup in L.supports():
        for name in ("io_pcb", "main_pcb", "battery"):
            if sup.carries != name:
                assert not boxes_overlap(sup, zones[name]), (sup.name, name)


def test_seam_posts_under_seam_screws():
    seam = [s for s in L.plate_screws() if s.support == "seam_rib"]
    posts = [p for p in L.supports() if p.carries == "plates"]
    for s in seam:
        assert any(p.x0 + 2 < s.x < p.x1 - 2 and p.y0 + 2 < s.y < p.y1 - 2 for p in posts), s


def test_supports_clear_ledges():
    ix, iy = P.PANEL_W / 2 - P.LEDGE_W, P.PANEL_D / 2 - P.LEDGE_W
    for b in L.supports():
        assert -ix < b.x0 and b.x1 < ix and -iy < b.y0 and b.y1 < iy, b.name
