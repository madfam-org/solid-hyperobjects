"""Rigid travel of the resolved keys, in mm, against the assembled keyboard bed."""

import json
import math
from pathlib import Path

import cadquery as cq
import hyperobjects_standard_parts
import pytest
from y4d_spec.assembly.collision import component_solid
from y4d_spec.assembly.resolvers import CompositeResolver
from y4d_spec.assembly.validate import validate_assembly
from y4d_spec.geometry import _exec_cartridge
from y4d_spec.instrument import resolve

HERE = Path(__file__).resolve().parents[1]
COMMONS = HERE.parent
KEY = json.loads((HERE / "project.json").read_text())
PARTS = Path(hyperobjects_standard_parts.__file__).parent / "parts"


def depression(values, fraction=1.0):
    """Solve vertical travel at the touch, including its height above the pivot."""
    (key,) = resolve(KEY, values)
    movement = key["movement"]
    assert movement["mode"] == "hinge" and movement["origin"] == [0, 0, 0]
    assert movement["direction"] == [1, 0, 0]
    x, y, t = key["contact"]["origin"]
    assert (x, y, t) == pytest.approx(
        (values["face_offset"], -0.86 * values["reach"], values["thickness"])
    )
    dip = movement["depth"] * fraction
    theta = math.atan2(t, -y) + math.asin((dip - t) / math.hypot(y, t))
    assert t - (t * math.cos(theta) + y * math.sin(theta)) == pytest.approx(dip)
    return math.degrees(theta)


def overlap(a, b):
    return sum(abs(s.Volume()) for s in a.intersect(b).Solids())


@pytest.mark.parametrize(
    "reach,cutback,dip", [(54, 8, 14), (54, 13, 14), (280, 175, 2)]
)
def test_limit_rails_and_ramp(reach, cutback, dip):
    """Even the shortest key at maximum dip should clear a centred 25 mm rail."""
    params = {p["id"]: p["default"] for p in KEY["parameters"]}
    params.update(reach=reach, cutback=cutback, dip=dip, thickness=8, face_offset=-2.5)
    body = _exec_cartridge(str(HERE / "main.py"), params).val()
    assert body.isValid() and len(body.Solids()) == 1
    rail = cq.Solid.makeBox(60, 25, 15, (-30, -12.5, -15))
    # Positive control for the collision test. A square underside jams.
    blank = cq.Solid.makeBox(4, 16, 8, (-2, -16, 0))
    theta = depression(params)
    assert overlap(blank.rotate((0, 0, 0), (1, 0, 0), theta), rail) > 1
    assert overlap(body.rotate((0, 0, 0), (1, 0, 0), theta), rail) < 1e-6
    assert body.distance(rail) < 1e-6
    assert body.isInside((0, 0, 0)) and body.isInside((-2.5, -reach * 0.86, 8))


def test_dip_changes_the_cut_and_preserves_the_touch():
    def body(dip):
        return _exec_cartridge(str(HERE / "main.py"), {"dip": dip}).val()

    shallow, deep = body(2), body(14)
    assert deep.Volume() < shallow.Volume()
    assert shallow.isInside((0, -5, 0.25)) and not deep.isInside((0, -5, 0.25))
    for key in (shallow, deep):
        assert key.isInside((0, -151 * 0.86, 20))
        assert key.isInside((0, 5, 0))


@pytest.mark.parametrize(
    "slug,count",
    [
        ("accordion", 25),
        ("celesta", 56),
        ("harpsichord", 61),
        ("piano", 88),
        ("pipe-organ", 49),
        ("reed-organ", 49),
        ("synthesizer", 37),
    ],
)
def test_seated_key_travel(slug, count):
    """The assembly mates are static. Sample actual dip separately for each lever."""
    doc = json.loads((COMMONS / "assemblies" / slug / "assembly.json").read_text())
    check = validate_assembly(doc, CompositeResolver.for_directories(COMMONS, [PARTS]))
    assert check.ok, check.errors
    sources = {c["id"]: c["source"].get("slug") for c in doc["components"]}
    keys = [name for name, part in sources.items() if part == "piano-key"]
    assert len(keys) == count
    (bed_id,) = [name for name, part in sources.items() if part == "keyboard-bed"]

    def solid(name):
        body, error = component_solid(check.components[name])
        assert body is not None, error
        assert body.isValid() and len(body.Solids()) == 1
        matrix = check.placements[name]
        # These manuals all have parallel +X pivots in the bed frame.
        for i in range(3):
            for j in range(3):
                assert matrix[i][j] == pytest.approx(float(i == j))
        return body, tuple(row[3] for row in matrix[:3])

    frame, origin = solid(bed_id)
    bed = frame.translate(origin)
    for name in keys:
        key, seat = solid(name)
        values = check.components[name].geometry["parameters"]
        assert key.translate(seat).distance(bed) < 1e-6
        for fraction in (0.25, 0.5, 0.75, 1.0):
            angle = depression(values, fraction)
            moved = key.rotate((0, 0, 0), (1, 0, 0), angle).translate(seat)
            assert overlap(moved, bed) < 1e-6, (name, fraction)
            assert moved.distance(bed) < 1e-6, (name, fraction)
