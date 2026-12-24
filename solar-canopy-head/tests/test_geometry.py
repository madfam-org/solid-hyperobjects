"""Geometry probes for solar-canopy-head; no wind, load or electrical rating.

Run from the repository root with the pinned keystone installed:
    python -m pytest solar-canopy-head/tests -q
"""

import json
from pathlib import Path

import cadquery as cq
import pytest

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE / "main.py"
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = [p["values"] for p in MANIFEST["presets"]]
CORNERS = [
    {"tilt": 0, "pipe_od": 16, "panel_l": 200, "panel_w": 150, "frame_t": 15, "fit": 0.1, "bolt_d": 5, "post_len": 60},
    {"tilt": 60, "pipe_od": 34, "panel_l": 700, "panel_w": 550, "frame_t": 40, "fit": 0.8, "bolt_d": 8, "post_len": 600},
]
PARTS = {"cap": 1, "hinge_block": 1, "clamps": 2, "crossbar": 1, "post": 1, "panel": 1}


def build(**parameters):
    namespace = {"cq": cq, "__name__": "__main__"}
    namespace.update(parameters)
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), namespace)
    return namespace


def bodies(namespace):
    found = namespace["result"].solids().vals()
    assert all(s.isValid() and s.Volume() > 0 for s in found)
    return found


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", sorted(PARTS))
def test_every_part_has_its_declared_bodies(values, part):
    assert len(bodies(build(target_part=part, **values))) == PARTS[part]


@pytest.mark.parametrize("tilt", [0, 10, 20, 30, 40, 50, 60])
@pytest.mark.parametrize("values", [{}, CORNERS[0], CORNERS[1]])
def test_no_two_bodies_touch_at_any_tilt(tilt, values):
    values = dict(values, tilt=tilt)
    found = [s for p in PARTS for s in bodies(build(target_part=p, **values))]
    for i, a in enumerate(found):
        for b in found[i + 1:]:
            assert a.intersect(b).Volume() == pytest.approx(0.0, abs=1e-6)


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


def test_panel_faces_south_by_the_tilt():
    n = build(target_part="panel", tilt=30)
    panel = bodies(n)[0]
    big = max(panel.Faces(), key=lambda f: f.Area())
    normal = big.normalAt()
    # The panel's face tips towards -Y (south) by the tilt.
    assert abs(normal.z) == pytest.approx(0.8660254, abs=1e-6)
    assert abs(normal.y) == pytest.approx(0.5, abs=1e-6)


def test_hooks_reach_over_the_frame_and_not_the_cells():
    n = build(target_part="clamps", tilt=0)
    east = max(bodies(n), key=lambda s: s.BoundingBox().xmax)
    box = east.BoundingBox()
    assert box.xmin == pytest.approx(n["panel_l"] / 2.0 - 2.0 - n["CLAMP_L"], abs=1e-6)
    # The hook's inner reach is HOOK mm over the panel's end.
    z = n["H_AXIS"] + n["D_SADDLE"] + n["E_PANEL"] + n["GAP"] + n["frame_t"] + n["fit"] + 1.5
    assert east.isInside(cq.Vector(n["panel_l"] / 2.0 - n["HOOK"] + 0.5, 0, z))
    assert not east.isInside(cq.Vector(n["panel_l"] / 2.0 - n["HOOK"] - 0.5, 0, z))
