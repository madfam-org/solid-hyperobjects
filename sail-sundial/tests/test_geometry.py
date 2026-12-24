"""Geometry probes for sail-sundial; no timekeeping accuracy is measured.

Run from the repository root with the pinned keystone installed:
    python -m pytest sail-sundial/tests -q
"""

import json
import math
from pathlib import Path

import cadquery as cq
import pytest

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE / "main.py"
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = [p["values"] for p in MANIFEST["presets"]]
CORNERS = [
    {"latitude": 0, "sail": 60, "sail_t": 3, "mast_d": 3, "fit": 0.05, "half_hours": False},
    {"latitude": 66, "sail": 160, "sail_t": 6, "mast_d": 8, "fit": 0.4},
]
PARTS = ["stand", "sail", "mast"]


def build(**parameters):
    namespace = {"cq": cq, "__name__": "__main__"}
    namespace.update(parameters)
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), namespace)
    return namespace


def body(namespace):
    found = namespace["result"].solids().vals()
    assert len(found) == 1
    assert found[0].isValid() and found[0].Volume() > 0
    return found[0]


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", PARTS)
def test_every_part_is_one_valid_body(values, part):
    body(build(target_part=part, **values))


@pytest.mark.parametrize("latitude", [0, 10, 20, 30, 40, 50, 60])
def test_latitude_frames_never_touch(latitude):
    bodies = [body(build(target_part=p, latitude=latitude)) for p in PARTS]
    for i, a in enumerate(bodies):
        for b in bodies[i + 1:]:
            assert a.intersect(b).Volume() == pytest.approx(0.0, abs=1e-6)
    # The sail stays clear of the base.
    assert bodies[1].BoundingBox().zmin > 6.0


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


@pytest.mark.parametrize("latitude", [0, 19.4, 45, 60])
def test_mast_points_at_the_pole_and_sail_is_square_to_it(latitude):
    n = build(target_part="mast", latitude=latitude)
    a = n["A"]
    assert math.degrees(math.atan2(a[2], a[1])) == pytest.approx(latitude)
    sail = body(build(target_part="sail", latitude=latitude))
    # The sail's broad faces are normal to the mast.
    big = max(sail.Faces(), key=lambda f: f.Area())
    normal = big.normalAt()
    assert abs(normal.x * a[0] + normal.y * a[1] + normal.z * a[2]) == pytest.approx(1.0, abs=1e-6)


def test_noon_line_is_where_the_noon_shadow_falls():
    n = build(target_part="sail", latitude=40)
    sail = body(n)
    c, w = n["C"], n["W"]
    r = 0.3 * n["sail"]
    half = n["sail_t"] / 2.0 - 0.3
    a = n["A"]
    # On the noon line, just under the north face: cut away. Off it, at 07:30-ish: solid.
    on = cq.Vector(c[0] + w[0] * r + a[0] * half, c[1] + w[1] * r + a[1] * half, c[2] + w[2] * r + a[2] * half)
    assert not sail.isInside(on)
    off = cq.Vector(c[0] - w[0] * r + a[0] * half, c[1] - w[1] * r + a[1] * half, c[2] - w[2] * r + a[2] * half)
    assert sail.isInside(off)
