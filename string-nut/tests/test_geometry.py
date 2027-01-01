"""Resolve the catalog wire end faces in the assembly frame. All lengths in mm."""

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
from y4d_spec.twin import read_preset

HERE = Path(__file__).resolve().parents[1]
COMMONS = HERE.parent
PARTS = Path(hyperobjects_standard_parts.__file__).parent / "parts"
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = {p["id"]: p["values"] for p in MANIFEST["presets"]}


def solid(report, name):
    body, error = component_solid(report.components[name])
    assert body is not None and body.isValid(), error
    return _placed(body, report.placements[name])


def overlap(a, b):
    return sum(abs(p.Volume()) for p in a.intersect(b).Solids())


def bad(settings):
    return [
        msg for level, msg in broken_constraints(MANIFEST, settings) if level == "error"
    ]


@pytest.mark.parametrize(
    "slug", ["classical-guitar", "electric-guitar", "bass-guitar", "ukulele"]
)
def test_contacts_on_catalogue_end_faces(slug):
    folder = COMMONS / "assemblies" / slug
    doc = json.loads((folder / "assembly.json").read_text())
    sources = {c["id"]: c["source"] for c in doc["components"]}
    if slug == "classical-guitar":
        preset = read_preset(folder / "classical-650.preset.json")
        for name, values in preset["components"].items():
            sources[name]["parameters"].update(values)
    nut = sources["nut"]["parameters"]
    values = PRESETS["seated-" + slug]
    assert all(nut[k] == v for k, v in values.items() if k in nut)
    if nut.get("fit_strings"):
        resolved = DEFAULTS | nut
        assert all(resolved[k] == v for k, v in values.items())
    resolver = CompositeResolver.for_directories(COMMONS, [PARTS])
    nut["fit_strings"] = False
    plain = validate_assembly(doc, resolver)
    assert plain.ok, plain.errors
    guide = solid(plain, "nut")
    nut.update(values)
    report = validate_assembly(doc, resolver)
    assert report.ok, report.errors
    assert not bad(DEFAULTS | values)
    for name in sources:
        np.testing.assert_allclose(
            report.placements[name], plain.placements[name], atol=1e-9, rtol=0
        )

    body = solid(report, "nut")
    board = "fingerboard" if slug == "classical-guitar" else "board"
    assert len(body.Solids()) == 1
    assert body.Volume() > guide.Volume()
    assert (
        values["board_thickness"]
        == report.components[board].geometry["parameters"]["board_thickness"]
    )
    for name in "neck", board:
        adjacent = solid(report, name)
        assert overlap(body, adjacent) < 1e-8
        assert body.distance(adjacent) < 1e-6

    strings = [k for k, v in sources.items() if v.get("key") == "instrument-string"]
    assert len(strings) == values["string_count"]
    up = np.array([0, 0, 1])
    for name in strings:
        wire = solid(report, name)
        radius = sources[name]["parameters"]["diameter_mm"] / 2
        assert values["gauge_" + name.split("_")[-1]] == 2 * radius
        # The lower rim lies along the downward direction projected into
        # the circular end plane. Its forward offset is positive on a rising line.
        pose = np.asarray(report.placements[name])
        axis = pose[:3, 0]
        centre = pose[:3, 3]
        radial = axis * np.dot(axis, up) - up
        point = centre + radius * radial / np.linalg.norm(radial)
        tip = cq.Vertex.makeVertex(*point)
        assert point[0] > 0
        assert wire.distance(tip) < 1e-6
        assert body.distance(tip) < 1e-6
        assert wire.distance(guide) > 0.017
        assert wire.distance(body) < 1e-6
        assert overlap(wire, body) < 1e-8


def test_five_level_strings_and_inactive_gauge():
    values = DEFAULTS | {
        "fit_strings": True,
        "string_count": 5,
        "gauge_6": 2.1,
        "string_height_saddle": 7.7,
    }
    assert not bad(values)
    nut = _exec_cartridge(str(HERE / "main.py"), values).val()
    assert nut.isValid() and len(nut.Solids()) == 1
    assert nut.BoundingBox().xmax == pytest.approx(0, abs=1e-6)
    for i in range(5):
        r = values[f"gauge_{i + 1}"] / 2
        y = values["string_spread_nut"] * (0.5 - i / 4)
        wire = cq.Solid.makeCylinder(r, 10, (0, y, 7.7), (1, 0, 0))
        assert wire.distance(nut) < 1e-6
        assert overlap(wire, nut) < 1e-8


@pytest.mark.parametrize(
    "changes",
    [
        {"board_thickness": 7.2},
        {"gauge_1": 1.2},
        {"string_height_saddle": 7.1},
        {"string_height_nut": 7.5},
        {"string_height_nut": 9},
    ],
)
def test_fitting_limits_are_optional(changes):
    assert not bad(DEFAULTS | changes)
    assert bad(DEFAULTS | changes | {"fit_strings": True})
