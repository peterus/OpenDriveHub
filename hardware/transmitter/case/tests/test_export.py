"""The print files: complete, closed, on the bed and turned to their flat print face."""

from collections import Counter

import pytest

import case_params as P
import export as E
import layout as L
from conftest import geometry

STANDING = {"cap_fl", "cap_fr", "cap_rl", "cap_rr"}


def test_every_printed_part_is_exported():
    printed = {o.name for o in L.printed_outlines()}
    assert set(E.PARTS) == printed - {"display_bar_hi"}          # the same part as display_bar_lo


@pytest.fixture(scope="module")
def exported(design, tmp_path_factory):
    out = tmp_path_factory.mktemp("export")
    return out, E.export(out, geometry())


def test_parts_lie_on_the_bed(exported):
    _, sizes = exported
    assert [n for n, (x, y, z) in sizes.items() if max(x, y) > P.BED_USABLE or z > P.BED_Z] == []


@pytest.mark.parametrize("name", [name for name, _ in E.PARTS.values()] + [E.TEST_PIECE])
def test_mesh(exported, name):
    out, _ = exported
    tris = [[tuple(round(c, 3) for c in p) for p in t] for t in E.triangles(out / f"{name}.stl")]
    tris = [t for t in tris if len(set(t)) == 3]
    edges = Counter()
    for a, b, c in tris:
        for p, q in ((a, b), (b, c), (c, a)):
            edges[p, q] += 1
    assert [e for e, n in edges.items() if edges[e[::-1]] != n] == []          # closed, one orientation
    face = sum(abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2
               for a, b, c in tris if max(p[2] for p in (a, b, c)) < 0.01)
    xs, ys = [p[0] for t in tris for p in t], [p[1] for t in tris for p in t]
    box = (max(xs) - min(xs)) * (max(ys) - min(ys))
    # the caps stand on the ring of their wall; everything else lies on a large flat face
    assert face >= (0.05 if name in STANDING else 0.45) * box, (name, face / box)
