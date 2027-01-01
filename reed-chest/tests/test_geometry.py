"""Blind bass guides through a full button stroke, in assembly millimetres."""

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
BUTTON = json.loads((COMMONS / "bass-button/project.json").read_text())
PARTS = Path(hyperobjects_standard_parts.__file__).parent / "parts"


def overlap(a, b):
    return sum(abs(s.Volume()) for s in a.intersect(b).Solids())


@pytest.mark.parametrize("preset", MANIFEST["presets"], ids=lambda p: p["id"])
def test_pressure_wall(preset):
    v = preset["values"]
    assert v["bass_guides"]

    def body(flag):
        return _exec_cartridge(str(HERE / "main.py"), v | {"bass_guides": flag}).val()

    plain, guided = body(False), body(True)
    assert guided.isValid() and len(guided.Solids()) == 1
    assert plain.Volume() - guided.Volume() == pytest.approx(
        12 * math.pi * 3.1**2 * 3, abs=1e-6
    )
    remaining = v["wall"] - 3
    assert remaining >= 1
    for i in range(12):
        x = (i - 5.5) * v["width"] / 12
        h = v["height"] / 2
        guide = cq.Solid.makeCylinder(3.1, 3, (x, 0, h), (0, 1, 0))
        assert overlap(plain, guide) == pytest.approx(guide.Volume(), abs=1e-6)
        assert overlap(guided, guide) < 1e-6
        back = cq.Solid.makeCylinder(3.1, remaining, (x, 3, h), (0, 1, 0))
        assert overlap(guided, back) == pytest.approx(back.Volume(), abs=1e-6)


def test_all_bass_buttons():
    doc = json.loads((COMMONS / "assemblies/accordion/assembly.json").read_text())
    sources = {p["id"]: p["source"] for p in doc["components"]}
    # This cartridge can be tested before a consuming assembly opts in.
    sources["bass"]["parameters"]["bass_guides"] = True
    report = validate_assembly(doc, CompositeResolver.for_directories(COMMONS, [PARTS]))
    assert report.ok, report.errors
    assert not report.components["treble"].geometry["parameters"]["bass_guides"]
    seat, error = component_solid(report.components["bass"])
    assert seat is not None, error
    fixed = _placed(seat, report.placements["bass"])
    ids = [name for name, p in sources.items() if p.get("slug") == "bass-button"]
    assert len(ids) == 12
    for name in ids:
        button, error = component_solid(report.components[name])
        assert button is not None, error
        params = report.components[name].geometry["parameters"]
        (target,) = resolve(BUTTON, params)
        motion = target["movement"]
        assert motion["axis"] == "-z"
        stroke = motion["depth"]
        assert 3.1 - 0.24 * params["diameter"] == pytest.approx(0.22)
        assert 3 - stroke == pytest.approx(0.4)
        for fraction in (0, 0.25, 0.5, 0.75, 1):
            moved = button.translate((0, 0, -fraction * stroke))
            live = _placed(moved, report.placements[name])
            assert overlap(live, fixed) < 1e-6, (name, fraction)
            assert live.distance(fixed) >= 0.22 - 1e-6
