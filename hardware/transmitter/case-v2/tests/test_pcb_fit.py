"""The real main PCB (parts/pcb_main_actual.step, KiCad export) in the case, instead of its keep-out box."""

import pytest

import case_params as P
import layout as L
from conftest import run_script
from test_design import PRINTED, vitamin_names, housing_vitamin_names

STEP = L.__file__.replace("case-v2/layout.py", "parts/pcb_main_actual.step")
BOARD = ["main_PCB", "JST_S2B_XH_A", "JST_B2B_XH_A", "JST_B5B_XH_A", "JST_GH_BM15B-GHS-TBT", "Keystone_500",
         "microSD_HC_Hirose_DM3AT-SF-PEJM5", "PinHeader_1x04_P254mm_Vertical",
         "USB-C-SMD_G-SWITCH_GT-USB-7010ASV (15)"]
REPLACED = {"V_main_pcb", "V_battery_plug", "V_usb_plug", "V_sd_card"}
# KiCad puts the board's top left corner at (100, -100); the board is turned by 180 degrees in the case
MATRIX = [-1, 0, 0, P.MAIN_X1 + 100, 0, -1, 0, L.ev(L.MAIN_Y0) - 100, 0, 0, 1, P.BOARD_Z + 0.02]
# The 3D model of J302 sits 1.04 mm further in than its footprint (its legs miss the slots by that much),
# so the socket is checked as a box at the footprint's position: 0.6 mm inside the board edge.
USB_BOX = {"length": 8.94, "width": 7.35, "height": 3.2, "operation": "new", "name": "J302", "body_name": "J302",
           "corner": [P.MAIN_X1 - 38.47, L.ev(L.MAIN_Y0) + 56.06, P.BOARD_Z + P.BOARD_T]}


@pytest.fixture(scope="module")
def fit(design):
    others = PRINTED + [n for n in vitamin_names() + housing_vitamin_names() if n not in REPLACED]
    res = run_script([
        {"command": "file.insert_step", "params": {"path": STEP, "name": "mainpcb", "matrix": MATRIX}},
        {"command": "solid.box", "params": USB_BOX},
        {"command": "inspect.interference", "params": {"bodies": ["V_main_pcb", *BOARD[1:]]}},
        {"command": "inspect.interference", "params": {"bodies": ["J302", *BOARD, *others]}}])
    return res[2], res[3]


def of_board(result):
    mine = {"J302", *BOARD}
    return [(h["a"], h["b"]) for h in result["interferences"] if (h["a"] in mine) != (h["b"] in mine)]


def test_board_is_where_the_keep_out_box_is(fit):
    """Guards the next test: every part of the board really lies in the zone kept free for it."""
    assert {n for pair in of_board(fit[0]) for n in pair} >= set(BOARD[1:])


def test_real_board_touches_nothing(fit):
    assert of_board(fit[1]) == []
    mine = {"J302", *BOARD}
    assert [u for u in fit[1].get("unchecked", []) if (u["a"] in mine) != (u["b"] in mine)] == []
