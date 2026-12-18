"""Geometry probes for terrace-planter; no load or horticultural qualification.

Run from the repository root with the pinned keystone installed:
    python -m pytest terrace-planter/tests -q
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
    {"base": 120, "step": 15, "tiers": 3, "tier_h": 35, "wall": 4.0, "drain_dia": 10, "fit": 0.6},
    {"base": 250, "step": 23, "tiers": 5, "tier_h": 100, "wall": 1.6, "drain_dia": 3, "fit": 0.1},
]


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
def test_stack_has_one_body_per_tier(values):
    n = build(target_part="stack", **values)
    assert len(bodies(n)) == n["tiers"]


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
def test_every_tier_is_one_body(values):
    tiers = build(target_part="stack", **values)["tiers"]
    for k in range(tiers):
        assert len(bodies(build(target_part="tier", tier_index=k, **values))) == 1


@pytest.mark.parametrize("count", [1, 2, 3, 4])
def test_rise_frames_build(count):
    assert len(bodies(build(target_part="stack", tiers=count))) == count


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


@pytest.mark.parametrize("values", [{}, {"base": 240, "step": 20, "tiers": 5}])
def test_tiers_never_touch_and_pins_pass_the_floor_above(values):
    n = build(target_part="stack", **values)
    found = bodies(n)
    for a, b in zip(found, found[1:]):
        assert a.intersect(b).Volume() == pytest.approx(0.0, abs=1e-6)
    # A pin of tier 0 reaches above the floor of tier 1.
    if n["tiers"] > 1:
        q = n["side"](1) / 2.0 - n["INSET"]
        z = n["tier_h"] + n["GAP"] + n["FLOOR"] + 1.0
        assert found[0].isInside(cq.Vector(q, q, z))
        assert not found[1].isInside(cq.Vector(q, q, z - 2.0))


def test_tier_prints_flat_and_drains():
    n = build(target_part="tier", tier_index=1)
    found = bodies(n)[0]
    assert found.BoundingBox().zmin == pytest.approx(0.0, abs=1e-6)
    assert not found.isInside(cq.Vector(0, 0, n["FLOOR"] / 2.0))
