"""Geometry probes for hex-tile-set; no thermal or load qualification.

Run from the repository root with the pinned keystone installed:
    python -m pytest hex-tile-set/tests -q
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
    {"tile_ff": 40, "tile_t": 4, "key_depth": 2, "inlay_depth": 0.8, "fit": 0.08},
    {"tile_ff": 150, "tile_t": 12, "key_depth": 10, "inlay_depth": 0, "fit": 0.4, "rings": 2},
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


def expected(rings):
    return 12 * rings * rings + 6 * rings + 1


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
def test_set_has_its_declared_bodies(values):
    n = build(target_part="set", **values)
    assert len(bodies(n)) == expected(n["rings"])


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", ["tile", "key"])
def test_tile_and_key_are_one_body(values, part):
    assert len(bodies(build(target_part=part, **values))) == 1


@pytest.mark.parametrize("explode", [1.0, 0.8, 0.6, 0.4, 0.2, 0.0, 0.05, 0.15, 0.3])
def test_no_two_bodies_touch_at_any_stage(explode):
    found = bodies(build(target_part="set", explode=explode))
    assert len(found) == expected(1)
    compound = cq.Compound.makeCompound(found)
    total = sum(s.Volume() for s in found)
    fused = cq.Workplane("XY").add(found[0])
    for s in found[1:]:
        fused = fused.union(cq.Workplane("XY").add(s))
    # Fusing disjoint bodies keeps every one and loses no volume.
    assert len(fused.solids().vals()) == len(found)
    assert sum(s.Volume() for s in fused.solids().vals()) == pytest.approx(total, rel=1e-6)
    assert compound.isValid()


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


def test_key_locks_against_pulling_apart():
    n = build()
    assert n["WIDE"] - 2 * n["fit"] > n["NECK"] + 2 * n["fit"]


def test_pockets_open_below_and_top_stays_whole():
    n = build(target_part="tile")
    tile = bodies(n)[0]
    a = n["tile_ff"] / 2.0
    # Under the +Y edge: a pocket at the underside, tile above it.
    assert not tile.isInside(cq.Vector(0, a - 2.0, 0.5))
    assert tile.isInside(cq.Vector(0, a - 2.0, n["tile_t"] - n["inlay_depth"] - 0.3))
