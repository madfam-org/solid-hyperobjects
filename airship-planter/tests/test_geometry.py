"""Geometry probes for airship-planter; no load or horticultural qualification.

Run from the repository root with the pinned keystone installed:
    python -m pytest airship-planter/tests -q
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
    {"envelope_len": 120, "envelope_dia": 72, "wall": 4.0, "opening": 0.55, "gondola_len": 62,
     "gondola_h": 40, "gondola_gap": 30, "cord_hole": 8, "drain_dia": 8, "fit": 0.6},
    {"envelope_len": 260, "envelope_dia": 50, "wall": 1.6, "opening": 0.3, "gondola_len": 40,
     "gondola_h": 14, "gondola_gap": 8, "cord_hole": 3, "drain_dia": 3, "fit": 0.1},
]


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


def inside(namespace, point):
    return body(namespace).isInside(cq.Vector(*point))


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", ["envelope", "gondola"])
def test_one_valid_body(values, part):
    body(build(target_part=part, **values))


@pytest.mark.parametrize("length", [140, 160, 180, 200, 220, 240])
def test_stretch_frames_build(length):
    for part in ("envelope", "gondola"):
        body(build(target_part=part, envelope_len=length))


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


def test_stands_on_its_floor_and_holds_soil():
    n = build(target_part="envelope")
    assert body(n).BoundingBox().zmin == pytest.approx(n["Z_FLAT"], abs=1e-6)
    # Soil space above the floor; the floor itself between the drains.
    assert not inside(n, (0, 0, n["Z_FLAT"] + n["FLOOR"] + 2.0))
    assert inside(n, (n["PIN_X"] / 4.0, 0, n["Z_FLAT"] + n["FLOOR"] / 2.0))
    # Open on top over the middle.
    assert not inside(n, (0, 0, n["B"] - n["wall"] / 2.0))


def test_drains_and_snap_holes_go_through_the_floor():
    n = build(target_part="envelope")
    z = n["Z_FLAT"] + n["FLOOR"] / 2.0
    assert not inside(n, (0, 0, z))
    assert not inside(n, (n["PIN_X"], 0, z))


def test_snap_heads_pass_the_floor_and_hold():
    env = build(target_part="envelope")
    gon = build(target_part="gondola")
    hole_r = gon["NECK"] / 2.0 + gon["fit"]
    head_r = hole_r + 0.7
    assert head_r > hole_r
    # The gondola never intersects the envelope.
    overlap = body(env).intersect(body(gon))
    assert overlap.Volume() == pytest.approx(0.0, abs=1e-6)
