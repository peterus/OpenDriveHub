"""Screw lengths, thread engagement and the fastener list (pure Python, no SolidCraft)."""

import case_params as P
import fasteners as F
import layout as L

STANDARD = (4, 5, 6, 8, 10, 12, 14, 16, 20)


def screws():
    return [f for f in F.fasteners() + F.face_fasteners() if f.kind == "screw"]


def test_screws_have_standard_lengths():
    assert all(s.length in STANDARD for s in screws())


def test_every_m3_screw_bites_at_least_2_5_mm_into_its_insert():
    inserts = {f.name: f for f in F.fasteners() + F.face_fasteners() if f.kind == "insert"}
    for s in (s for s in screws() if s.size == "M3" and not s.mate.startswith("V_")):
        i = inserts[s.mate]
        lo, hi = max(s.z0, i.z0), min(s.z0 + s.length, i.z0 + i.length)
        assert hi - lo >= 2.5, (s.name, hi - lo)


def test_screw_tips_stay_inside_their_pockets():
    # the pocket reaches 0.5 past the insert; a longer screw would hit plastic
    inserts = {f.name: f for f in F.fasteners() + F.face_fasteners() if f.kind == "insert"}
    for s in (s for s in screws() if s.mate in inserts):
        i = inserts[s.mate]
        if s.direction == "down":
            assert s.z0 >= i.z0 - 0.5 - 1e-9, s.name
        else:
            assert s.z0 + s.length <= i.z0 + i.length + 0.5 + 1e-9, s.name


def test_display_screws_bite_into_the_module_spacers_without_reaching_its_board():
    top = -P.HOUSING_WALL - P.DISP_NUT_DEPTH
    mine = [s for s in screws() if s.mate.startswith("V_display_nut")]
    assert len(mine) == 4
    for s in mine:
        assert 2.5 <= s.z0 + s.length - top <= P.DISP_NUT[1], s.name


def test_bom_counts():
    bom = F.bom()
    plate = len(L.plate_screws())                       # frame + seam posts, from above
    frame = len([s for s in L.plate_screws() if s.support == "frame"])
    assert bom[("screw", "M3", 6, "shcs")] == plate + frame + 2 + 8      # + hatch + display bars
    assert bom[("screw", "M2", 6, "shcs")] == len(P.MAIN_HOLES) + 2      # main PCB, nav carrier
    assert bom[("insert", "M2", 4, "")] == len(P.MAIN_HOLES) + 2
    assert bom[("screw", "M3", 10, "shcs")] == len(L.housing_screws())
    assert bom[("screw", "M2.5", 14, "shcs")] == 8
    assert bom[("insert", "M4", 8, "")] == 4
    assert bom[("nut", "toggle", 0, "")] == 6 and bom[("nut", "encoder", 0, "")] == 2


def test_visible_heads_are_flush():
    """Owner: no heads standing proud, socket head cap screws sunk in counterbores (top and bottom)."""
    for s in screws():
        assert s.head == "shcs", s.name
        if s.name.startswith("F_plate"):
            assert s.head_z0 + F.HEAD["M3"][1] <= P.CASE_H + 1e-9, s.name
        if s.name.startswith(("F_bottom", "F_hatch")):
            assert s.head_z0 >= -1e-9, s.name
