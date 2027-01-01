"""Check blind stem clearance and passage isolation on the native solids."""

import json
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
BUTTON = json.loads((COMMONS / "valve-button/project.json").read_text())
PARTS = Path(hyperobjects_standard_parts.__file__).parent / "parts"
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
CASES = {
    "defaults": DEFAULTS,
    **{row["id"]: DEFAULTS | row["values"] for row in MANIFEST["presets"]},
    "small": DEFAULTS
    | {"bore": 7, "wall": 0.5, "radius": 12, "reach": 11, "length": 20},
}


def overlap(a, b):
    return sum(abs(s.Volume()) for s in a.intersect(b).Solids())


@pytest.mark.parametrize("name", CASES)
def test_blind_guide_and_walls(name):
    v = CASES[name]
    body = _exec_cartridge(str(HERE / "main.py"), v).val()
    assert body.isValid() and len(body.Solids()) == 1
    r, L, w, m = v["bore"] / 2, v["length"], v["wall"], v["length"] / 2
    g, a, x = v["guide_diameter"] / 2, v["radius"], v["reach"]
    # Probe the blind guide, straight passage and two side sockets.
    guide = cq.Solid.makeCylinder(g, a + 4, (0, r + w, m), (0, 1, 0))
    bore = cq.Solid.makeCylinder(r, L, (0, 0, 0))
    lower = cq.Solid.makeCylinder(r, x, (0, -a, m), (1, 0, 0))
    upper = cq.Solid.makeCylinder(r, x - g - w, (g + w, a, m), (1, 0, 0))
    for void in (guide, bore, lower, upper):
        assert overlap(body, void) < 1e-6
    assert guide.distance(upper) == pytest.approx(w)
    assert guide.distance(bore) == pytest.approx(w)
    # Inspect actual material at both closest approaches, not just the tools.
    for web in (
        cq.Solid.makeBox(1, w, 1, (-0.5, r, m - 0.5)),
        cq.Solid.makeBox(w, 1, 1, (g, a - 0.5, m - 0.5)),
    ):
        assert overlap(body, web) == pytest.approx(web.Volume(), abs=1e-6)


@pytest.mark.parametrize(
    "slug,count", [("trumpet", 3), ("horn", 3), ("euphonium", 4), ("tuba", 4)]
)
def test_button_stroke(slug, count):
    doc = json.loads((COMMONS / "assemblies" / slug / "assembly.json").read_text())
    report = validate_assembly(doc, CompositeResolver.for_directories(COMMONS, [PARTS]))
    assert report.ok, report.errors
    ids = [c["id"] for c in doc["components"] if c["source"].get("slug") == HERE.name]
    assert len(ids) == count
    for name in ids:
        (key,) = [
            b["component"]
            for m in doc["mates"]
            for a, b in ((m["a"], m["b"]), (m["b"], m["a"]))
            if a["component"] == name and a["interface"] == "finger"
        ]
        case, error = component_solid(report.components[name])
        assert case is not None, error
        seated = _placed(case, report.placements[name])
        button, error = component_solid(report.components[key])
        assert button is not None, error
        params = report.components[key].geometry["parameters"]
        (target,) = resolve(BUTTON, params)
        motion = target["movement"]
        assert motion["axis"] == "-z"
        stroke = motion["depth"]
        v = report.components[name].geometry["parameters"]
        # Axis and radii are constant through the entire translation.
        assert v["guide_diameter"] / 2 - 0.17 * params["width"] >= 0.25
        assert v["radius"] + 4 > stroke
        assert params["rise"] - params["depth"] > stroke
        for fraction in (0, 0.25, 0.5, 0.75, 1):
            moved = button.translate((0, 0, -fraction * stroke))
            live = _placed(moved, report.placements[key])
            assert overlap(live, seated) < 1e-6, (slug, key, fraction)
            assert live.distance(seated) >= 0.25 - 1e-6
