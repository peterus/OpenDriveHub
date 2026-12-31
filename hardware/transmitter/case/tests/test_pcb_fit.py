"""The real main PCB in the case, instead of its keep-out box. Exported from the KiCad board on every run."""

import pytest

import case_params as P
import layout as L
import main_pcb
from conftest import run_script
from test_design import PLATES, PRINTED, vitamin_names, housing_vitamin_names

BOARD = ["main_PCB", "JST_S2B_XH_A", "JST_B2B_XH_A", "JST_B3B_XH_A", "JST_B4B_XH_A", "JST_B5B_XH_A", "JST_GH_BM15B-GHS-TBT", "Keystone_500",
         "microSD_HC_Hirose_DM3AT-SF-PEJM5", "PinHeader_1x04_P254mm_Vertical",
         "USB-C-SMD_G-SWITCH_GT-USB-7010ASV (15)"]
REPLACED = {"V_main_pcb", "V_battery_plug", "V_usb_plug", "V_sd_card"}
# KiCad puts the board's top left corner at (x, -y) of main_pcb.ORIGIN; the board is turned by 180 degrees in the case
MATRIX = [-1, 0, 0, P.MAIN_X1 + main_pcb.ORIGIN[0], 0, -1, 0,
          L.ev(L.MAIN_Y0) - main_pcb.ORIGIN[1], 0, 0, 1, P.BOARD_Z + 0.02]


PIN_BELOW = 2.5             # how far solder pins reach below the board (the holder of the coin cell: 2.3)
LUG_BELOW = 0.8             # the shell of the USB socket ends inside the board: only solder below


def pin_probes():
    """A cylinder under every soldered pin, with its solder. SolidCraft checks only the first of several equal
    parts (the XH plugs), so these stand in for all of them; above the board the keep-out box does."""
    cmds, names = [], []
    for i, (xb, yb, d) in enumerate(h for h in main_pcb.holes(plated=True) if h[2] >= 0.6):      # no vias
        names.append(f"pin{i}")
        below = LUG_BELOW if abs(xb - L.USB_XB) < 5 and yb > 56 else PIN_BELOW
        cmds.append({"command": "solid.cylinder", "params": {
            "diameter": d + 0.8, "height": below, "base": [*(L.ev(e) for e in L.on_main(xb, yb)), P.BOARD_Z - below],
            "operation": "new", "name": names[-1], "body_name": names[-1]}})
    return cmds, names


def test_supports_and_holes_match():
    want = sorted((round(x, 2), round(y, 2)) for x, y, d in main_pcb.holes(plated=False) if d > 2)
    assert sorted((round(x, 2), round(y, 2)) for x, y in P.MAIN_HOLES) == want


def test_cables_hang_down_from_the_channel_next_to_their_plugs():
    places = main_pcb.places()
    channels = {c.name: c for c in L.cable_channels()}
    for tag, first in (("r", 701), ("l", 601)):                # 11 controls per side
        c = channels[f"channel_main_{tag}"]
        for ref in (f"J{n}" for n in range(first, first + 11)):
            x, y = (L.ev(e) for e in L.on_main(*places[ref]))
            assert max(c.x0 - x, x - c.x1) <= 10 and max(c.y0 - y, y - c.y1) <= 22, (ref, x, y)


@pytest.fixture(scope="module")
def fit(design):
    others = PRINTED + [n for n in vitamin_names() + housing_vitamin_names() if n not in REPLACED]
    pins, names = pin_probes()
    assert len(names) > 90
    under = [n for n in PRINTED if n not in PLATES]            # the pins end below the board, the plates are above it
    # The board against its own parts would take minutes and tells nothing: they are in separate queries.
    low = [n for n in others if n not in PLATES]
    parts = [["main_PCB", *low], ["main_PCB", *PLATES], [*BOARD[1:], *low], [*BOARD[1:], *PLATES]]
    res = run_script([
        *pins, {"command": "inspect.interference", "params": {"bodies": [*names, *under]}},
        {"command": "file.insert_step", "params": {"path": str(main_pcb.export()), "name": "mainpcb", "matrix": MATRIX}},
        {"command": "inspect.interference", "params": {"bodies": ["V_main_pcb", *BOARD[1:]]}},
        *({"command": "inspect.interference", "params": {"bodies": names}} for names in parts)])
    both = {k: [x for r in res[-len(parts):] for x in r[k]] for k in ("interferences", "unchecked")}
    return res[-len(parts) - 1], both, res[len(pins)]


def of_board(result):
    mine = set(BOARD)
    return [(h["a"], h["b"]) for h in result["interferences"] if (h["a"] in mine) != (h["b"] in mine)]


def test_board_is_where_the_keep_out_box_is(fit):
    """Guards the next test: every part of the board really lies in the zone kept free for it."""
    assert {n for pair in of_board(fit[0]) for n in pair} >= set(BOARD[1:])


def test_real_board_touches_nothing(fit):
    assert of_board(fit[1]) == []
    mine = set(BOARD)
    assert [u for u in fit[1].get("unchecked", []) if (u["a"] in mine) != (u["b"] in mine)] == []


def test_solder_pins_touch_nothing(fit):
    assert [(h["a"], h["b"]) for h in fit[2]["interferences"] if h["a"].startswith("pin") != h["b"].startswith("pin")] == []
    assert not fit[2].get("unchecked")
