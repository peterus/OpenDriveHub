"""Every driving parameter to both ends of its range and back, in one session, one edit at a time as
in the app's parameter table.

Not `parameters.change {changes: {...}}`: in SolidCraft 0.30.1 setting PANEL_W 280 and PANEL_D 120
together breaks the frame's BottomPocket cut ("lumps: shell boundaries intersect or touch"), while
the same values set one after the other, or a fresh build with them, are clean."""

import os

import pytest

import case_params as P
from conftest import run_script
from test_design import PRINTED, fits_bed

STATES = {
    "low": {"PANEL_W": "240 mm", "PANEL_D": "180 mm", "TILT_DEG": "10 deg", "DISP_PCB_W": "100 mm",
            "DISP_PCB_D": "62 mm"},
    "high": {"PANEL_W": "280 mm", "PANEL_D": "195 mm", "TILT_DEG": "25 deg", "DISP_PCB_W": "112 mm",
             "DISP_PCB_D": "74 mm"},
    "default": {"PANEL_W": f"{P.PANEL_W} mm", "PANEL_D": f"{P.PANEL_D} mm", "TILT_DEG": f"{P.TILT_DEG} deg",
                "DISP_PCB_W": f"{P.DISP_PCB_W} mm", "DISP_PCB_D": f"{P.DISP_PCB_D} mm"},
}


# WALK=low or WALK=high runs only that end and the way back (each fits a 10-minute command limit)
ONLY = os.environ.get("WALK")
RUN = [ONLY, "default"] if ONLY else list(STATES)


@pytest.fixture(scope="module")
def walk(design) -> dict:
    cmds = []
    for changes in (STATES[k] for k in RUN):
        cmds += [{"command": "parameters.change", "params": {"name": n, "expression": e}} for n, e in changes.items()]
        cmds.append({"command": "document.inspect", "params": {"measure": True, "sketches": False}})
    res = run_script(cmds)
    inspections = [r for c, r in zip(cmds, res) if c["command"] == "document.inspect"]
    return dict(zip(RUN, inspections))


@pytest.mark.parametrize("state", RUN)
def test_parameter_walk(walk, state):
    inspection = walk[state]
    # A "Boolean retry" warning means the kernel nudged a tool; the result may still be right, so it
    # is allowed here and the mirrored left/right parts must then have the same volume instead.
    broken = [(f["name"], f.get("error") or f.get("warning")) for f in inspection["timeline"]
              if f.get("error") or (f.get("warning") and not f["warning"].startswith("Boolean retry"))]
    assert broken == []
    bodies = {b["name"]: b for b in inspection["bodies"]}
    for n in PRINTED:
        assert n in bodies and bodies[n]["volume_mm3"] > 0 and bodies[n].get("closed", True), (state, n)
    for n in PRINTED:
        # bottom halves carry different mounts, the left side profile the USB-C opening
        if n.endswith("_l") and n[:-2] + "_r" in bodies and not n.startswith(("bottom", "profile_side")):
            vl, vr = bodies[n]["volume_mm3"], bodies[n[:-2] + "_r"]["volume_mm3"]
            assert abs(vl - vr) <= 1e-4 * vr, (state, n, vl, vr)


@pytest.mark.skipif(ONLY == "low", reason="the high end is not walked")
def test_bed_fit_at_range_ends(walk):
    bodies = {b["name"]: b for b in walk["high"]["bodies"]}
    assert [n for n in PRINTED if not fits_bed(bodies[n])] == []
