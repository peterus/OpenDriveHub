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
    flat = L.housing_footprint(tilt_deg=10)
    steep = L.housing_footprint(tilt_deg=25)
    assert flat[1] < steep[1]           # a steeper face reaches less far toward the user
    assert flat[3] == steep[3] == P.PANEL_D / 2 + P.HOUSING_OVERHANG


def test_cable_opening_under_housing():
    hx0, hy0, hx1, hy1 = L.housing_footprint(tilt_deg=25)
    x0, y0, x1, y1 = L.cable_opening()
    assert hx0 < x0 and x1 < hx1 and hy0 < y0 and y1 < P.PANEL_D / 2 - P.LEDGE_W


def boxes_overlap(a, b, gap=0.0):
    return a.x0 < b.x1 + gap and b.x0 < a.x1 + gap and a.y0 < b.y1 + gap and b.y0 < a.y1 + gap


def test_seam_posts_under_seam_screws():
    seam = [s for s in L.plate_screws() if s.support == "seam_rib"]
    posts = [p for p in L.supports() if p.carries == "plates"]
    for s in seam:
        assert any(p.x0 + 2 < s.x < p.x1 - 2 and p.y0 + 2 < s.y < p.y1 - 2 for p in posts), s


def test_sticks_centred_on_their_plates():
    # owner: the sticks belong in the middle of each plate (across), not out at the edges
    for j in joysticks():
        assert abs(abs(j.x) - P.PANEL_W / 4) < 1e-6, j.name


def test_nothing_to_press_at_the_belly_edge():
    # owner: buttons and encoders so far forward that you press against your belly
    for c in L.cutouts():
        if c.kind in ("illum", "encoder", "toggle"):
            assert c.y >= -P.PANEL_D / 2 + 35, c.name


def test_illum_buttons_above_the_stick():
    # owner: let go of the stick and the fingers land on the buttons (not under the hand ball)
    for side in ("l", "r"):
        j = next(c for c in joysticks() if c.name.endswith(side))
        row = sorted((c for c in L.cutouts() if c.kind == "illum" and c.surface == f"plate_{side}"),
                     key=lambda c: c.x)
        assert len({round(c.y, 6) for c in row}) == 1                       # one horizontal row
        assert abs(sum(c.x for c in row) / 3 - j.x) < 1e-6                  # centred on the stick
        assert row[0].y > j.y + P.JS_RING_D / 2                             # behind (above) the stick


def test_housing_rear_flush_with_the_case():
    # owner: flush with the back (no step behind it, nothing hanging over without a bottom)
    _, _, _, y1 = L.housing_footprint()
    assert abs(y1 - (P.PANEL_D / 2 + P.WALL_T)) < 1e-9


def test_housing_rear_not_too_tall():
    # owner: the angle was too steep and the back stood too high
    from math import radians, sin
    rear = P.HOUSING_FRONT_H + L.housing_face_len() * sin(radians(P.TILT_DEG))
    assert P.TILT_DEG <= 15 and rear <= 40, rear


def test_every_control_on_the_top_has_a_cable_channel():
    # owner: guides that lead the cables to the main PCB, no strain relief.
    # test_pcb_fit.py checks the other end
    channels = {b.name[8:]: b for b in L.cable_channels()}
    rect = lambda b: (b.x0, b.y0, b.x1, b.y1)  # noqa: E731
    point = lambda x, y: (x, y, x, y)  # noqa: E731
    for c in on_plates():
        tag = c.surface[-1]
        start = "side" if c.kind in ("toggle", "encoder") else "front"
        # the stick is 50 mm deep in plan view and has the buttons between it and the channel
        assert gap(point(c.x, c.y), rect(channels[f"{start}_{tag}"])) <= (50 if c.kind == "joystick" else 15), c.name
    for tag in "rl":
        for start in ("front", "side"):
            assert gap(rect(channels[f"{start}_{tag}"]), rect(channels[f"main_{tag}"])) <= 11, (start, tag)


@pytest.mark.parametrize("size", ((248, 185), (250, 190), (280, 195)))
def test_cable_channels_fit_under_the_plates(monkeypatch, size):
    monkeypatch.setattr(P, "PANEL_W", size[0])
    monkeypatch.setattr(P, "PANEL_D", size[1])
    grow = lambda x, y, w, d: (x - w / 2, y - d / 2, x + w / 2, y + d / 2)  # noqa: E731
    box = lambda b: (b.x0, b.y0, b.x1, b.y1)  # noqa: E731
    sleeve = 2 * (P.SLEEVE_FIT + P.SLEEVE_WALL)
    pocket = {"toggle": (P.SW_BODY[0] + 2, P.SW_BODY[1] + 2), "encoder": (15, 15),
              "illum": (P.BTN_IL_BODY[0] + sleeve, P.BTN_IL_BODY[1] + sleeve)}
    others = [grow(c.x, c.y, *pocket[c.kind]) for c in on_plates() if c.kind in pocket]
    others += [box(b) for b in L.joystick_stiffeners() + [s for s in L.supports() if s.carries == "plates"]]
    others += [grow(s.x, s.y, 7, 7) for s in L.housing_screws() + L.plate_screws()] + [L.cable_opening()]
    walls, channels = L.cable_guides(), L.cable_channels()
    for i, a in enumerate(walls + channels):
        assert P.PANEL_W / 2 - P.LEDGE_W - 1 >= max(abs(a.x0), abs(a.x1)) and min(abs(a.x0), abs(a.x1)) >= 1, a.name
        assert P.PANEL_D / 2 - P.LEDGE_W - 1 >= max(abs(a.y0), abs(a.y1)), a.name
        for o in others:
            assert gap(box(a), o) >= 1, (a.name, o)
        for height in (44, 51):
            top = L.ev(a.ze, CASE_H=height)
            for b in L.inner_parts() + [L.battery_box()]:
                if gap(box(a), box(b)) < 0:
                    assert L.ev(b.ze, CASE_H=height) + b.h + 1.5 <= top, (a.name, b.name)
    for i, a in enumerate(walls):
        for b in channels:                                  # no wall stands in a channel
            assert gap(box(a), box(b)) >= 0 or abs(gap(box(a), box(b))) < 1e-6, (a.name, b.name)
        for b in walls[:i]:                                 # room for a cable between two walls
            assert gap(box(a), box(b)) >= 2.5, (a.name, b.name)


def test_joystick_stiffener_inside_plate():
    for r in L.joystick_stiffeners():
        assert -P.PANEL_W / 2 + P.LEDGE_W <= r.x0 and r.x1 <= P.PANEL_W / 2 - P.LEDGE_W, r.name
        assert -P.PANEL_D / 2 + P.LEDGE_W <= r.y0 and r.y1 <= P.PANEL_D / 2 - P.LEDGE_W, r.name


def test_front_rear_profiles_fit_the_bed_in_one_piece():
    o = {x.name: x for x in L.printed_outlines()}
    assert "profile_front" in o and "profile_rear" in o and "profile_front_l" not in o
    assert L.fits_bed(o["profile_front"].w, o["profile_front"].d, o["profile_front"].h)


def test_joystick_sweep_clears_housing():
    for j in joysticks():
        assert dist_to_rect(j.x, j.y, L.housing_footprint()) >= P.JS_SWEEP_R + P.MIN_GAP, j.name


def test_housing_screws_inside_footprint_at_tilt_ends():
    for tilt in (12, 25):
        hx0, hy0, hx1, hy1 = L.housing_footprint(tilt_deg=tilt)
        for s in L.housing_screws():
            x, y = L.ev(s.xe, TILT_DEG=tilt), L.ev(s.ye, TILT_DEG=tilt)
            assert hx0 + 5 <= x <= hx1 - 5 and hy0 + 6 <= y <= hy1 - 6, (tilt, s)


# --- inside: main board of pcb/main, battery box -----------------------------------------------

def part(name):
    return next(b for b in L.inner_parts() if b.name == name)


def z_range(b):
    return L.ev(b.ze), L.ev(b.ze) + b.h


def overlap_3d(a, b, gap=0.0):
    (a0, a1), (b0, b1) = z_range(a), z_range(b)
    return boxes_overlap(a, b, gap) and a0 < b1 + gap and b0 < a1 + gap


THROUGH_WALL = {"usb_plug", "sd_card", "power_button"}


def test_no_speaker_and_no_vibration_motor_in_v1():
    # owner: both dropped for the first version
    assert not {"speaker", "vib_motor"} & {b.name for b in L.inner_parts()}


def test_main_board_matches_the_routed_pcb():
    b = part("main_pcb")
    assert (b.w, b.d) == (150, 64) and b.x0 == -b.x1
    # USB-C and microSD face the rear wall, the battery connector faces the user
    assert abs(b.y1 - P.PANEL_D / 2) <= 0.5
    assert L.ev(L.on_main(L.USB_XB, 63.4)[1]) > L.ev(L.on_main(L.BATT_CONN_XB, 0)[1])


def test_inner_parts_clear_ledges():
    """Parts stay inside the ledges in plan view, or stand between bottom and top ledge and inside the wall."""
    ix, iy = P.PANEL_W / 2, P.PANEL_D / 2
    for b in (b for b in L.inner_parts() if b.name not in THROUGH_WALL):
        z0, z1 = z_range(b)
        w = 0 if z0 >= P.BOTTOM_T + P.LEDGE_T and z1 <= P.CASE_H - P.PLATE_T - P.LEDGE_T else P.LEDGE_W
        assert -ix + w <= b.x0 and b.x1 <= ix - w and -iy + w <= b.y0 and b.y1 <= iy - w, b.name


def test_main_board_corners_clear_the_rounded_wall():
    b, r = part("main_pcb"), P.CORNER_R - P.WALL_T
    assert b.x0 >= -P.PANEL_W / 2 + r and b.x1 <= P.PANEL_W / 2 - r


def test_inside_parts_do_not_overlap():
    parts = L.inner_parts() + [b for b in L.control_bodies()]
    for a, b in combinations(parts, 2):
        if {a.name, b.name} == {"power_button", "power_nut"}:
            continue
        assert not overlap_3d(a, b), (a.name, b.name)


def test_battery_box_clears_everything_but_its_plug():
    box = L.battery_box()
    for b in L.inner_parts() + L.control_bodies() + L.supports():
        if b.name not in ("battery", "battery_plug"):
            assert not overlap_3d(box, b, 0.2), b.name


def test_battery_box_clears_the_sticks_over_the_width_range():
    box = L.battery_box()
    for w in (248, 280):
        edge = L.ev("PANEL_W/4", PANEL_W=w) - P.JS_BOX / 2
        assert max(abs(box.x0), abs(box.x1)) + 0.5 <= edge, w


def test_battery_box_holds_pack_and_plug():
    box, batt, plug = L.battery_box(), part("battery"), part("battery_plug")
    w, g = P.BATT_BOX_WALL, P.BATT_BOX_GAP
    assert box.x0 + w + g <= batt.x0 + 1e-6 and batt.x1 <= box.x1 - w - g + 1e-6
    assert box.y0 + w + g <= batt.y0 + 1e-6
    # the board connector reaches through the wall, the plug has its own space beside the pack
    main = part("main_pcb")
    nose = main.y0 - 3.5
    assert box.y1 <= main.y0 and box.y1 - w - 2 <= nose <= box.y1 - w, (nose, box.y1)
    assert plug.y0 >= batt.y1 + 1 and box.x0 + w < plug.x0 and plug.x1 < box.x1 - w
    # hatch opening: the pack passes, and it reaches under the plug
    assert P.BATT_HOLE_X >= P.BATT[0] + 2 and P.BATT_HOLE_Y >= P.BATT[1] + 12


def test_tray_grid_clears_hatch_and_board():
    hx, hy = P.BATT_HATCH
    bx, by = L.ev(L.HATCH[0]), L.ev(L.HATCH[1])
    for x, y in L.tray_points():
        assert abs(x - bx) > hx / 2 + 5 or abs(y - by) > hy / 2 + 5, (x, y)
    assert z_range(part("main_pcb"))[0] >= P.TRAY_BOSS_H + 3        # 3 mm for the solder pins under the board


def test_board_supports():
    main = [s for s in L.supports() if s.carries == "main_pcb"]
    assert len(main) == 11
    # the four at the wall stand on the frame ledge, the others on the bottom, none across its seam
    assert sorted(s.base for s in main) == ["bottom"] * 7 + ["ledge"] * 4
    assert all(min(abs(s.x0), abs(s.x1)) >= 1 and s.x0 * s.x1 > 0 for s in main)


def test_supports_clear_ledges():
    ix, iy = P.PANEL_W / 2 - P.LEDGE_W, P.PANEL_D / 2 - P.LEDGE_W
    for b in (b for b in L.supports() if b.base == "bottom"):
        assert -ix < b.x0 and b.x1 < ix and -iy < b.y0 and b.y1 < iy, b.name


def test_wall_openings_hit_one_profile_between_the_ledges():
    for o in L.wall_openings():
        z0, z1 = z_range(o)
        assert z0 >= P.BOTTOM_T + P.LEDGE_T and z1 <= P.CASE_H - P.PLATE_T - P.LEDGE_T, o.name
        if o.surface == "profile_rear":
            assert max(abs(o.x0), abs(o.x1)) < P.PROFILE_FR_LEN / 2 - 2, o.name
        else:
            assert max(abs(o.y0), abs(o.y1)) < P.PANEL_D / 2 + P.WALL_T - P.CAP_LEN - 2, o.name


def test_power_button_and_antenna_have_a_place():
    b, a = part("power_button"), part("antenna")
    assert b.x0 < -P.PANEL_W / 2 and a.x0 <= -P.PANEL_W / 2 + 0.1       # left wall
    assert a.y0 > b.y1 and part("main_pcb").x0 - a.x1 >= 10              # antenna 10 mm clear of the board


def test_display_cable_has_slack():
    # half of the cable stays as slack, so that the top can be lifted off with the cable plugged in
    assert L.display_cable_straight() <= L.DISPLAY_CABLE_L / 2


def test_display_module_matches_the_waveshare_drawing():
    v = {b.name: b for b in L.housing_vitamins()}
    assert (v["display_glass"].w, v["display_glass"].d) == (92.44, 61)
    assert (v["display_pcb"].w, v["display_pcb"].d) == (83.44, 55.16)
    us = sorted({round(L.ev(b.ue), 2) for n, b in v.items() if n.startswith("display_nut")})
    assert abs((us[1] - us[0]) - (83.44 - 9.6)) < 0.01


def test_display_bars_clear_the_plates_at_flat_tilt():
    # lower bar plus screw head behind the tilted face, at the flattest tilt
    from math import cos, radians, sin
    t = radians(12)
    v = L.ev(L.DISP_V) - P.DISP_NUT_PITCH[1] / 2 - 5.5 / 2
    head = P.HOUSING_WALL + P.DISP_NUT_DEPTH + P.DISP_BAR[2] + 3
    assert P.HOUSING_FRONT_H + v * sin(t) - head * cos(t) >= 0.3


@pytest.mark.parametrize("height", (44, 51))
def test_inside_fits_over_the_height_range(monkeypatch, height):
    # the walk (test_walk.py) only checks that the design builds, not what touches what
    monkeypatch.setattr(P, "CASE_H", height)
    test_inner_parts_clear_ledges()
    test_inside_parts_do_not_overlap()
    test_battery_box_clears_everything_but_its_plug()
    test_wall_openings_hit_one_profile_between_the_ledges()
    test_display_cable_has_slack()
    joystick_bottom = min(L.ev(b.ze) for b in L.control_bodies() if b.name.startswith("joystick"))
    assert joystick_bottom >= P.TRAY_BOSS_H + 0.5
