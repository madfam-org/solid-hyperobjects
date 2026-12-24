"""Geometry probes for lighthouse-lamp; no electrical or thermal qualification.

Run from the repository root with the pinned keystone installed:
    python -m pytest lighthouse-lamp/tests -q
"""

import json
from pathlib import Path

import cadquery as cq
import pytest

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE / "main.py"
MANIFEST = json.loads((HERE / "project.json").read_text())


def build(**parameters):
    namespace = {"cq": cq, "__name__": "__main__"}
    namespace.update(parameters)
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), namespace)
    return namespace


def solids(namespace):
    return namespace["result"].solids().vals()


def assert_one_valid_body(namespace):
    found = solids(namespace)
    assert len(found) == 1
    assert found[0].isValid()
    assert found[0].Volume() > 0


def inside(namespace, point):
    return solids(namespace)[0].isInside(cq.Vector(*point))


DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = [p["values"] for p in MANIFEST["presets"]]
CORNERS = [
    {"tower_h": 120, "base_dia": 90, "top_dia": 56, "bands": 8, "bulb_dia": 70, "bulb_len": 120,
     "lens_rings": 12, "wall": 4.0},
    {"tower_h": 260, "base_dia": 180, "top_dia": 120, "bands": 0, "bulb_dia": 35, "bulb_len": 55,
     "lens_rings": 0, "wall": 1.6},
]


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", ["tower", "lantern"])
def test_every_part_is_one_valid_body(values, part):
    assert_one_valid_body(build(target_part=part, **values))


@pytest.mark.parametrize("tower_h", [120, 144, 168, 192, 216, 240])
def test_rise_frames_build(tower_h):
    for part in ("tower", "lantern"):
        assert_one_valid_body(build(target_part=part, tower_h=tower_h))


@pytest.mark.parametrize("rings", range(0, 13, 2))
def test_lens_frames_build(rings):
    assert_one_valid_body(build(target_part="lantern", lens_rings=rings))


def test_source_defaults_match_the_manifest():
    n = build(target_part="tower")
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


def test_lamp_nipple_hole_goes_through_the_deck():
    n = build(target_part="tower")
    deck_mid = n["tower_h"] + n["DECK_T"] / 2.0
    assert not inside(n, (0, 0, deck_mid))
    assert inside(n, (n["nipple_dia"] / 2.0 + 2.0, 0, deck_mid))


def test_the_tower_is_hollow_and_open_below():
    n = build(target_part="tower")
    assert not inside(n, (0, 0, 1.0))
    assert not inside(n, (0, 0, n["tower_h"] / 2.0))


def test_lantern_clears_the_bulb_and_sits_in_its_ring():
    n = build(target_part="lantern")
    assert n["lantern_ri"] >= n["bulb_dia"] / 2.0 + 8.0
    assert n["ring_ri"] - n["lantern_ro"] == pytest.approx(n["fit"])
    # Nothing printed where the bulb's top sits.
    bulb_top = n["deck_top"] + n["HOLDER_H"] + n["bulb_len"] - n["BASE_IN_HOLDER"]
    assert not inside(n, (0, 0, bulb_top))
    low = solids(n)[0].BoundingBox().zmin
    assert low == pytest.approx(n["deck_top"] + n["LIFT"], abs=1e-3)


def test_more_lens_rings_add_glass():
    few = solids(build(target_part="lantern", lens_rings=0))[0].Volume()
    many = solids(build(target_part="lantern", lens_rings=12))[0].Volume()
    assert many > few
