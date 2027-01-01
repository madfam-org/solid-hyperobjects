"""Continuous hinge limits and sampled solid clearance, in millimetres."""

import json
import math
from pathlib import Path

import cadquery as cq
import hyperobjects_standard_parts
import pytest
from y4d_spec.assembly.collision import _placed, component_solid
from y4d_spec.assembly.resolvers import CompositeResolver
from y4d_spec.assembly.validate import validate_assembly
from y4d_spec.geometry import _exec_cartridge
from y4d_spec.instrument import resolve

HERE = Path(__file__).resolve().parents[1]
COMMONS = HERE.parent
MANIFEST = json.loads((HERE / "project.json").read_text())
PARTS = Path(hyperobjects_standard_parts.__file__).parent / "parts"
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
CASES = {
    "defaults": DEFAULTS,
    **{row["id"]: DEFAULTS | row["values"] for row in MANIFEST["presets"]},
}


def angle(values, fraction):
    (target,) = resolve(MANIFEST, values)
    motion = target["movement"]
    assert motion["origin"] == [0, 0, 6]
    assert motion["direction"] == [-1, 0, 0]
    assert target["contact"]["normal"] == [0, 0, 1]
    x, reach, top = target["contact"]["origin"]
    assert (x, reach, top) == pytest.approx((0, 0.83 * values["reach"], values["rise"]))
    height = top - 6
    drop = fraction * motion["depth"]
    theta = math.atan2(height, reach) + math.asin(
        (drop - height) / math.hypot(reach, height)
    )
    assert reach * math.sin(theta) + height * (1 - math.cos(theta)) == pytest.approx(
        fraction * 0.61 * top
    )
    return theta


def rotate(solid, theta):
    return solid.rotate((0, 0, 6), (-1, 0, 6), math.degrees(theta))


def volume(a, b):
    return sum(abs(s.Volume()) for s in a.intersect(b).Solids())


@pytest.mark.parametrize("name", CASES)
def test_heel_arc(name):
    values = CASES[name]
    lever = _exec_cartridge(str(HERE / "main.py"), values).val()
    assert lever.isValid() and len(lever.Solids()) == 1
    deck = cq.Solid.makeBox(300, 500, 25, (-150, -50, -25))
    # The old flat underside crossed the mounting plane at the first press.
    flat = cq.Solid.makeBox(8, 28, 8, (-4, -16, 0))
    assert volume(rotate(flat, angle(values, 1)), deck) > 1
    theta = angle(values, 1)
    assert theta < 2 * math.atan(0.4 * values["rise"] / values["reach"])
    for fraction in (0, 0.01, 0.25, 0.5, 0.75, 1):
        moved = rotate(lever, angle(values, fraction))
        assert volume(moved, deck) < 1e-6
        assert moved.distance(deck) < 1e-6
        assert moved.isInside((0, 0, 0))


@pytest.mark.parametrize("slug,count", [("celesta", 1), ("cimbalom", 1), ("harp", 7)])
def test_assembly_support(slug, count):
    doc = json.loads((COMMONS / "assemblies" / slug / "assembly.json").read_text())
    report = validate_assembly(doc, CompositeResolver.for_directories(COMMONS, [PARTS]))
    assert report.ok, report.errors
    ids = [c["id"] for c in doc["components"] if c["source"].get("slug") == HERE.name]
    assert len(ids) == count
    for name in ids:
        lever, error = component_solid(report.components[name])
        assert lever is not None, error
        values = report.components[name].geometry["parameters"]
        (support,) = [
            b["component"]
            for mate in doc["mates"]
            for a, b in ((mate["a"], mate["b"]), (mate["b"], mate["a"]))
            if a["component"] == name and a["interface"] == "heel"
        ]
        mount, error = component_solid(report.components[support])
        assert mount is not None, error
        fixed = _placed(mount, report.placements[support])
        for fraction in (0, 0.25, 0.5, 0.75, 1):
            live = _placed(
                rotate(lever, angle(values, fraction)), report.placements[name]
            )
            assert volume(live, fixed) < 1e-6, (slug, name, fraction)
            assert live.distance(fixed) < 1e-6, (slug, name, fraction)
