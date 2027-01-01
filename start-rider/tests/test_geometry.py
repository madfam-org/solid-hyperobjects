"""The inclined end of each catalogue wire must touch its own horizontal land."""

import json
from pathlib import Path

import cadquery as cq
import hyperobjects_standard_parts
import numpy as np
import pytest
from y4d_spec.assembly.collision import _placed, component_solid
from y4d_spec.assembly.resolvers import CompositeResolver
from y4d_spec.assembly.validate import validate_assembly
from y4d_spec.constraint_dialect import broken_constraints
from y4d_spec.geometry import _exec_cartridge

HERE = Path(__file__).resolve().parents[1]
COMMONS = HERE.parent
PARTS = Path(hyperobjects_standard_parts.__file__).parent / "parts"
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
COUNTS = {
    "violin": 4,
    "mandolin": 8,
    "lute": 11,
    "oud": 11,
    "sitar": 20,
    "lyre": 7,
    "banjo": 4,
    "dombra": 2,
    "balalaika": 3,
    "veena": 7,
    "zither": 32,
    "baglama": 7,
    "morin-khuur": 2,
    "shamisen": 3,
}


def constraints(values):
    return [
        msg for level, msg in broken_constraints(MANIFEST, values) if level == "error"
    ]


def solid(report, name):
    body, error = component_solid(report.components[name])
    assert body is not None and body.isValid(), error
    return _placed(body, report.placements[name])


@pytest.mark.parametrize("slug", COUNTS)
def test_assembled_wire_ends(slug):
    doc = json.loads((COMMONS / "assemblies" / slug / "assembly.json").read_text())
    src = {row["id"]: row["source"] for row in doc["components"]}
    resolver = CompositeResolver.for_directories(COMMONS, [PARTS])
    seats = {}
    for mate in doc["mates"]:
        name = mate["a"]["component"]
        if src[name].get("slug") != "start-rider":
            continue
        values = src[name]["parameters"]
        if values["rise"] <= 0:
            continue
        assert mate["a"]["interface"] == "line"
        wire = mate["b"]["component"]
        assert src[wire]["key"] == "instrument-string"
        assert src[wire]["parameters"]["diameter_mm"] == values["gauge"]
        seats[name] = wire
        values["fit_strings"] = False

    assert len(seats) == len(set(seats.values())) == COUNTS[slug]
    original = validate_assembly(doc, resolver)
    assert original.ok, original.errors
    for name in seats:
        values = src[name]["parameters"]
        values["fit_strings"] = True
        assert not constraints(DEFAULTS | values)

    fitted = validate_assembly(doc, resolver)
    assert fitted.ok, fitted.errors
    for name in src:
        np.testing.assert_allclose(
            original.placements[name], fitted.placements[name], atol=1e-9, rtol=0
        )

    for name, wire in seats.items():
        body = solid(fitted, name)
        string = solid(fitted, wire)
        old = solid(original, name)
        assert len(body.Solids()) == 1 and body.Volume() > old.Volume()
        assert old.distance(string) > 1e-5
        # Resolve the lowest rim point directly from the assembled wire basis,
        # independently of the projected scale and the profile construction.
        pose = np.asarray(fitted.placements[wire])
        axis = pose[:3, 0]
        radius = src[wire]["parameters"]["diameter_mm"] / 2
        radial = axis * axis[2] - np.array([0, 0, 1])
        low = pose[:3, 3] + radius * radial / np.linalg.norm(radial)
        tip = cq.Vertex.makeVertex(*low)
        assert string.distance(tip) < 1e-6
        assert body.distance(tip) < 1e-6
        assert string.distance(body) < 1e-6
        assert sum(abs(p.Volume()) for p in string.intersect(body).Solids()) < 1e-8
        top = max(body.Faces(), key=lambda f: f.Center().z)
        assert top.geomType() == "PLANE" and top.normalAt().z > 0.999999
        assert top.distance(tip) < 1e-6


@pytest.mark.parametrize(
    "changes",
    [
        {"gauge": 1, "width": 1},
        {"rise": 0},
        {"rise": -7},
        {"rise": 0.001, "scale_length": 2999},
        {"rise": 325},
        {"rise": 95, "height": 0.5},
    ],
)
def test_fitted_limits_leave_original_guide_available(changes):
    settings = DEFAULTS | changes
    assert not constraints(settings)
    assert constraints(settings | {"fit_strings": True})
    guide = _exec_cartridge(str(HERE / "main.py"), settings).val()
    assert guide.isValid() and len(guide.Solids()) == 1
    assert guide.BoundingBox().xmax == pytest.approx(0, abs=1e-7)
    assert guide.BoundingBox().zmax == pytest.approx(settings["height"], abs=1e-7)
