"""Export the printed parts, turned the way they are printed, to export/ (not in Git).

    python3 export.py            # case.json -> export/<part>.stl, export/case.step

Every STL stands on z = 0, centred on the origin, in mm. CI does the same on every change and attaches
the files to a release, see README.md.
"""

import struct
import sys
from pathlib import Path

import case_params as P
import layout as L
import sc

OUT = sc.HERE / "export"

# body -> (file name, rotation about the X or Y axis in degrees that puts its print face down)
UP, FACE_DOWN = ("X", 0), ("X", 180)
PARTS = {
    **{f"cap_{c}": (f"cap_{c}", UP) for c in ("fl", "fr", "rl", "rr")},          # standing
    "profile_front": ("profile_front", ("X", 90)),                               # outer face down
    "profile_rear": ("profile_rear", ("X", -90)),
    "profile_side_l": ("profile_side_l", ("Y", -90)),
    "profile_side_r": ("profile_side_r", ("Y", 90)),
    "plate_l": ("plate_l", FACE_DOWN),                                           # top face down
    "plate_r": ("plate_r", FACE_DOWN),
    "bottom_l": ("bottom_l", UP),
    "bottom_r": ("bottom_r", UP),
    "battery_hatch": ("battery_hatch", UP),
    "housing": ("housing", ("X", 180 - P.TILT_DEG)),                             # screen face down
    "display_bar_lo": ("display_bar_print_2x", ("X", -P.TILT_DEG)),              # both bars are the same
}
TEST_PIECE = "cable_channel_test"         # not a part of the case, see channel_test_piece()
AXES = {"X": [1, 0, 0], "Y": [0, 1, 0]}


def triangles(path: Path) -> list[tuple]:
    """Triangles of a binary STL, each three (x, y, z) points."""
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 80)[0]
    if len(data) != 84 + 50 * count:
        raise ValueError(f"{path.name} is not a binary STL")
    out = []
    for i in range(count):
        v = struct.unpack_from("<9f", data, 84 + 50 * i + 12)
        out.append((v[0:3], v[3:6], v[6:9]))
    return out


def place_on_bed(path: Path) -> tuple:
    """Shift the STL to z = 0 and centre it on the origin; its size."""
    points = [p for t in triangles(path) for p in t]
    lo = [min(p[i] for p in points) for i in range(3)]
    hi = [max(p[i] for p in points) for i in range(3)]
    shift = (-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])
    data = bytearray(path.read_bytes())
    for i in range(struct.unpack_from("<I", data, 80)[0]):
        at = 84 + 50 * i + 12
        v = struct.unpack_from("<9f", data, at)
        struct.pack_into("<9f", data, at, *(c + shift[k % 3] for k, c in enumerate(v)))
    path.write_bytes(data)
    return tuple(h - l for l, h in zip(lo, hi))


def channel_test_piece() -> list:
    """Commands that cut a small piece out of plate_r, 2 mm thick, to try the cable channel before a whole
    plate is printed: the channel over the plugs and the start of the one from the side."""
    c = next(c for c in L.cable_channels() if c.name == "channel_main_r")
    x0, x1, y0, y1 = c.x0 - 3, c.x1 + 23, c.y0 - 1.5, c.y1 + 0.5
    z0, z1 = L.ev(c.ze) - 1, L.ev(c.ze) + P.GUIDE_H + 2
    axis, angle = FACE_DOWN
    return [{"command": "solid.box", "params": {"length": x1 - x0, "width": y1 - y0, "height": z1 - z0, "corner": [x0, y0, z0],
                                                "operation": "new", "name": TEST_PIECE, "body_name": TEST_PIECE}},
            {"command": "solid.combine", "params": {"target": TEST_PIECE, "tools": ["plate_r"], "operation": "intersect",
                                                    "keep_tools": True}},
            {"command": "solid.move", "params": {"bodies": [TEST_PIECE], "axis": AXES[axis], "angle": f"{angle} deg"}}]


def export(out: Path = OUT, design: Path = sc.DESIGN) -> dict[str, tuple]:
    """Write every file; the size of each printed part."""
    out.mkdir(exist_ok=True)
    for old in [*out.glob("*.stl"), *out.glob("*.step")]:
        old.unlink()
    names = {body: name for body, (name, _) in PARTS.items()} | {TEST_PIECE: TEST_PIECE}
    printed = [o.name for o in L.printed_outlines()]
    cmds = [{"command": "file.export", "params": {"path": str(out / "case.step"), "bodies": printed}}]
    cmds += channel_test_piece()
    for body, (_, (axis, angle)) in PARTS.items():
        if angle:
            cmds.append({"command": "solid.move", "params": {"bodies": [body], "axis": AXES[axis], "angle": f"{angle} deg"}})
    cmds += [{"command": "file.export", "params": {"path": str(out / f"{name}.stl"), "bodies": [body], "quality": "fine"}}
             for body, name in names.items()]
    sc.run(cmds, design=design)
    return {name: place_on_bed(out / f"{name}.stl") for name in names.values()}


if __name__ == "__main__":
    sizes = export()
    for part, size in sizes.items():
        print(f"{part:22}" + " x ".join(f"{s:.1f}" for s in size) + " mm")
    too_big = [n for n, s in sizes.items() if not (max(s[:2]) <= P.BED_USABLE and s[2] <= P.BED_Z)]
    if too_big:
        sys.exit(f"does not fit the bed: {', '.join(too_big)}")
