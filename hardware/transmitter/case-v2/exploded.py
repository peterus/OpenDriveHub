"""Exploded view of transmitter case v2 (render only; the design is not changed).

    python3 exploded.py  ->  renders/exploded.png
"""

import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import fasteners as F
import layout as L

HERE = Path(__file__).resolve().parent

# how far each group moves (mm)
BOTTOM, HATCH, BOTTOM_SCREWS, HATCH_SCREWS = -70, -105, -125, -150
PLATES, PLATE_SCREWS, HOUSING_SCREWS, HOUSING = 75, 125, 50, 165
SPREAD = 22                                      # frame pieces outward

CAPS = {"cap_fl": (-1, -1), "cap_fr": (1, -1), "cap_rl": (-1, 1), "cap_rr": (1, 1)}
PROFILES = {"profile_front": (0, -1), "profile_rear": (0, 1), "profile_side_l": (-1, 0), "profile_side_r": (1, 0)}

COLOURS = {"cap": "#1c1c1e", "profile": "#8e9196", "plate": "#a9acb0", "housing": "#a9acb0",
           "bottom": "#6f7277", "hatch": "#6f7277", "screw": "#d02020", "insert": "#d4a017"}


def moves():
    """(bodies, [dx, dy, dz]) per group."""
    out = [(["bottom_l", "bottom_r"], [0, 0, BOTTOM]), (["battery_hatch"], [0, 0, HATCH]),
           (["plate_l", "plate_r"], [0, 0, PLATES]), (["housing"], [0, 0, HOUSING]),
           (["display_bar_lo", "display_bar_hi"], [0, 0, HOUSING - 25])]
    out += [([n], [sx * SPREAD, sy * SPREAD, 0]) for n, (sx, sy) in {**CAPS, **PROFILES}.items()]
    screws = L.plate_screws()
    groups = {}
    for f in F.fasteners():
        names = [f.name] + ([f"{f.name}h"] if f.kind == "screw" and f.head else [])
        if f.name.startswith("F_plate"):
            seam = screws[int(f.name[7:].split("_")[0])].support == "seam_rib"
            key = "plate_screws" if f.kind == "screw" else ("bottom" if seam else "frame")
        elif f.name.startswith("F_bottom"):
            key = "bottom_screws" if f.kind == "screw" else "frame"
        elif f.name.startswith("F_housing"):
            key = "housing_screws" if f.kind == "screw" else "housing"
        elif f.name.startswith("F_hatch"):
            key = "hatch_screws" if f.kind == "screw" else "bottom"
        elif f.name.startswith("F_tray"):
            key = "bottom"
        else:
            continue                              # board screws, joystick screws, nuts: not shown
        groups.setdefault(key, []).extend(names)
    shift = {"plate_screws": PLATE_SCREWS, "bottom": BOTTOM, "bottom_screws": BOTTOM_SCREWS,
             "housing_screws": HOUSING_SCREWS, "housing": HOUSING, "hatch_screws": HATCH_SCREWS}
    for key, names in groups.items():
        if key == "frame":
            continue                              # frame inserts move with their frame piece below
        out.append((names, [0, 0, shift[key]]))
    return out, groups.get("frame", [])


def frame_insert_owner(name):
    """The frame piece a frame insert sits in (nearest piece by plan position)."""
    f = next(f for f in F.fasteners() if f.name == name)
    x, y = L.ev(f.xe), L.ev(f.ye)
    cap_x = L.ev("PANEL_W/2 + WALL_T - CAP_LEN")
    cap_y = L.ev("PANEL_D/2 + WALL_T - CAP_LEN")
    if abs(x) > cap_x and abs(y) > cap_y:
        return f"cap_{'r' if y > 0 else 'f'}{'r' if x > 0 else 'l'}"
    if abs(y) > cap_y:
        return "profile_rear" if y > 0 else "profile_front"
    return "profile_side_r" if x > 0 else "profile_side_l"


def script():
    cmds = json.loads((HERE / "build.json").read_text())["commands"]
    group_moves, frame_inserts = moves()
    spread = {n: d for n, d in {**CAPS, **PROFILES}.items()}
    for n in frame_inserts:
        sx, sy = spread[frame_insert_owner(n)]
        group_moves.append(([n], [sx * SPREAD, sy * SPREAD, 0]))
    for i, (bodies, d) in enumerate(group_moves):
        cmds.append({"command": "solid.move", "params": {"bodies": bodies, "translate": d, "name": f"Explode{i}"}})
    shown = {n for bodies, _ in group_moves for n in bodies}
    hidden = [f"V_{b.name}" for b in L.control_bodies() + L.inner_parts() + L.housing_vitamins()]
    for f in F.fasteners() + F.face_fasteners():
        for n in [f.name] + ([f"{f.name}h"] if f.kind == "screw" and f.head else []):
            if n not in shown:
                hidden.append(n)
    cmds.append({"command": "browser.visibility", "params": {"visible": False, "items": hidden}})
    cmds.append({"command": "browser.visibility", "params": {"visible": False, "folder": "origin"}})
    pbr = {"metallic": 0, "roughness": 0.6, "dielectric_ior": 1.5}
    paint = {}
    for n in list(CAPS):
        paint.setdefault(COLOURS["cap"], []).append(n)
    for n in PROFILES:
        paint.setdefault(COLOURS["profile"], []).append(n)
    paint.setdefault(COLOURS["plate"], []).extend(["plate_l", "plate_r", "housing", "display_bar_lo", "display_bar_hi"])
    paint.setdefault(COLOURS["bottom"], []).extend(["bottom_l", "bottom_r", "battery_hatch"])
    for f in F.fasteners():
        names = [f.name] + ([f"{f.name}h"] if f.kind == "screw" and f.head else [])
        if f.kind in ("screw", "insert") and f.name in shown:
            paint.setdefault(COLOURS[f.kind], []).extend(names)
    for colour, bodies in paint.items():
        cmds.append({"command": "appearance.assign", "params": {"bodies": bodies, "color": colour, "pbr": pbr}})
    cam = {"target": [0, 0, 15], "yaw": -0.55, "pitch": 0.40, "distance": 1050, "fov": 0.5}
    cmds.append({"command": "render.settings.set", "params": {"name": "exploded",
                 "set": {"camera": cam, "width": 1600, "height": 1300}}})
    return {"commands": cmds}


def main():
    (HERE / "renders").mkdir(exist_ok=True)
    with TemporaryDirectory() as tmp:
        out = Path(tmp) / "exploded.json"
        out.write_text(json.dumps(script()))
        subprocess.run(["solidcraft-cli", "render", out, "--out", HERE / "renders/exploded.png", "--setup", "exploded",
                        "--width", "1600", "--height", "1300", "--progressive", "--samples", "96", "--overwrite"],
                       check=True, capture_output=True)


if __name__ == "__main__":
    main()
