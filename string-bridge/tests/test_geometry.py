"""Every setting of string-bridge changes the solid, and the ridge is where the strings end.

Needs CadQuery. Run from the repository root:
    python -m pytest string-bridge/tests -q
"""

import json
from pathlib import Path

import cadquery as cq
import pytest

HERE = Path(__file__).resolve().parents[1]
CODE = compile((HERE / "main.py").read_text(), "main.py", "exec")
MANIFEST = json.loads((HERE / "project.json").read_text())
PARAMETERS = {p["id"]: p for p in MANIFEST["parameters"]}
PARTS = {m["id"]: m["parts"] for m in MANIFEST["modes"]}
# What a setting needs to be in play, and a value to move to where 10 % would not be allowed.
NEEDS = {"course_spacing": {"course_size": 2}, "slot_width": {}, "waist_width": {"foot_width": 6}}
MOVES = {"string_count": 5, "course_size": 2, "crest_radius": 200, "top_level": -3, "foot_count": 2,
         "corner_radius": 2.0, "waist_width": 48}


def build(part, **values):
    names = {"cq": cq, "__name__": "__main__", "target_part": part, **values}
    exec(CODE, names)
    solids = names["result"].solids().vals()
    assert len(solids) == 1 and solids[0].isValid()
    return solids[0]


def measure(part, **values):
    solid = build(part, **values)
    box = solid.BoundingBox()
    return (solid.Volume(), box.xmin, box.xmax, box.ymin, box.ymax, box.zmin, box.zmax)


@pytest.mark.parametrize("key", sorted(PARAMETERS))
def test_setting_changes_the_solid(key):
    for mode in PARAMETERS[key].get("visible_in_modes") or list(PARTS):
        needs = NEEDS.get(key, {})
        moved = {**needs, key: MOVES.get(key, PARAMETERS[key]["default"] * 1.1)}
        assert any(
            max(abs(a - b) for a, b in zip(measure(part, **needs), measure(part, **moved))) > 0.01
            for part in PARTS[mode]
        ), f"{key} moves nothing in mode {mode}"


@pytest.mark.parametrize("treble,bass", [(1.0, 2.5), (0.0, 6.0)])
def test_the_ridge_is_at_the_compensated_length(treble, bass):
    """Just in front of and behind the ridge, the slot's floor is lower than at the ridge."""
    saddle = build("saddle", compensation_treble=treble, compensation_bass=bass)
    floor = 13.5 - 1.2 / 2
    for y, compensation in ((29.0, treble), (-29.0, bass)):
        x = 650.0 + compensation
        assert saddle.isInside(cq.Vector(x, y, floor - 0.02))
        assert not saddle.isInside(cq.Vector(x, y, floor + 0.02))
        assert not saddle.isInside(cq.Vector(x - 1.0, y, floor - 0.02))
        assert not saddle.isInside(cq.Vector(x + 1.0, y, floor - 0.02))
