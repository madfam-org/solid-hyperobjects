"""Every setting of string-bridge changes the solid, and the ridge is where the strings end.

Needs CadQuery. Run from the repository root:
    python -m pytest string-bridge/tests -q
"""

import json
from functools import lru_cache
from pathlib import Path

import cadquery as cq
import pytest

HERE = Path(__file__).resolve().parents[1]
CODE = compile((HERE / "main.py").read_text(), "main.py", "exec")
MANIFEST = json.loads((HERE / "project.json").read_text())
PARAMETERS = {p["id"]: p for p in MANIFEST["parameters"]}
PARTS = {m["id"]: m["parts"] for m in MANIFEST["modes"]}
# What a setting needs to be in play, and a value to move to where 10 % would not be allowed.
NEEDS = {"course_spacing": {"course_size": 2}}
MOVES = {"string_count": 5, "course_size": 2, "crest_radius": 200, "top_level": -3, "foot_count": 2,
         "corner_radius": 2.0, "waist_width": 48}


def build(part, **values):
    names = {"cq": cq, "__name__": "__main__", "target_part": part, **values}
    exec(CODE, names)
    solids = names["result"].solids().vals()
    assert len(solids) == 1 and solids[0].isValid()
    return solids[0]


@lru_cache(maxsize=None)
def cached(part, values):
    return build(part, **dict(values))


def differ(part, before, after):
    """By volume or box, or else by what one solid has and the other has not: a slot that only
    moves sideways keeps both."""
    a, b = (cached(part, tuple(sorted(v.items()))) for v in (before, after))
    p, q = a.BoundingBox(), b.BoundingBox()
    if max(abs(a.Volume() - b.Volume()), abs(p.xmin - q.xmin), abs(p.xmax - q.xmax),
           abs(p.ymax - q.ymax), abs(p.zmin - q.zmin), abs(p.zmax - q.zmax)) > 0.01:
        return True
    return a.cut(b).Volume() + b.cut(a).Volume() > 0.01


@pytest.mark.parametrize("key", sorted(PARAMETERS))
def test_setting_changes_the_solid(key):
    for mode in PARAMETERS[key].get("visible_in_modes") or list(PARTS):
        needs = NEEDS.get(key, {})
        moved = {**needs, key: MOVES.get(key, PARAMETERS[key]["default"] * 1.1)}
        assert any(differ(part, needs, moved) for part in PARTS[mode]), f"{key}: nothing in {mode}"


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
