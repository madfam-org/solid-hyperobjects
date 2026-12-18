"""Geometry probes for greenhouse-lid; no horticultural or load qualification.

Run from the repository root with the pinned keystone installed:
    python -m pytest greenhouse-lid/tests -q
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
    {"tray_w": 250, "tray_l": 500, "tray_h": 40, "bays": 3, "wall_h": 30, "pitch": 25, "wall": 1.2,
     "vent": 0, "vent_depth": 30, "clear": 0.8, "fit": 0.1},
    {"tray_w": 300, "tray_l": 560, "tray_h": 80, "bays": 6, "wall_h": 100, "pitch": 45, "wall": 3.0,
     "vent": 60, "vent_depth": 80, "clear": 3.0, "fit": 0.5},
]
PARTS = ["sides", "ridges", "vents", "gables", "tray"]


def build(**parameters):
    namespace = {"cq": cq, "__name__": "__main__"}
    namespace.update(parameters)
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), namespace)
    return namespace


def bodies(namespace):
    found = namespace["result"].solids().vals()
    assert all(s.isValid() and s.Volume() > 0 for s in found)
    return found


def expected(part, bays):
    return {"sides": 2 * bays, "ridges": bays, "vents": bays, "gables": 4, "tray": 1}[part]


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", PARTS)
def test_every_part_has_its_declared_bodies(values, part):
    n = build(target_part=part, **values)
    assert len(bodies(n)) == expected(part, n["bays"])


@pytest.mark.parametrize("vent", [0, 10, 20, 30, 40, 50, 60])
def test_no_two_bodies_touch_at_any_vent_angle(vent):
    found = [s for p in PARTS for s in bodies(build(target_part=p, vent=vent))]
    for i, a in enumerate(found):
        box_a = a.BoundingBox()
        for b in found[i + 1:]:
            box_b = b.BoundingBox()
            if (box_a.xmax < box_b.xmin or box_b.xmax < box_a.xmin or box_a.ymax < box_b.ymin
                    or box_b.ymax < box_a.ymin or box_a.zmax < box_b.zmin or box_b.zmax < box_a.zmin):
                continue
            assert a.intersect(b).Volume() == pytest.approx(0.0, abs=1e-6)


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


@pytest.mark.parametrize("values", [{}] + PRESETS)
def test_every_piece_fits_a_256_mm_bed(values):
    for part in ("sides", "ridges", "vents", "gables"):
        for s in bodies(build(target_part=part, **values)):
            dims = sorted([s.BoundingBox().xlen, s.BoundingBox().ylen, s.BoundingBox().zlen])
            assert dims[1] <= 256.0 and dims[2] <= 256.0 * 1.415, (part, dims)


def test_lid_rests_on_the_rim_and_vents_open_the_window():
    n = build(target_part="sides", vent=60)
    found = bodies(n)
    # The ledges sit just above the rim; the skirt hangs below it, outside the tray.
    assert min(s.BoundingBox().zmin for s in found) == pytest.approx(n["Z0"], abs=1e-6)
    shut = sum(s.Volume() for s in bodies(build(target_part="vents", vent=0)))
    open_ = sum(s.Volume() for s in bodies(build(target_part="vents", vent=60)))
    assert open_ == pytest.approx(shut, rel=1e-6)
    top_shut = max(s.BoundingBox().zmax for s in bodies(build(target_part="vents", vent=0)))
    top_open = max(s.BoundingBox().zmax for s in bodies(build(target_part="vents", vent=60)))
    assert top_open > top_shut + 10.0
