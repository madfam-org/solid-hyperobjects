"""Every setting changes the solid, and the node graph follows the script there too.

`y4d-spec check --parity` compares script and graph at the defaults and the presets. This test
moves one setting at a time to each end of its range. It needs cadquery; the comparison with the
graph also needs y4d_spec and is skipped without it.

    python -m pytest tone-hole-pipe/tests/test_geometry.py -k "scale or bore"   # a few of them
"""

import json
import math
from pathlib import Path

import pytest

cq = pytest.importorskip("cadquery")
HERE = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((HERE / "project.json").read_text(encoding="utf-8"))
PARAMETERS = {p["id"]: p for p in MANIFEST["parameters"]}
DEFAULTS = {k: p["default"] for k, p in PARAMETERS.items()}
PARTS = [p["id"] for p in MANIFEST["parts"]]
SCRIPT = compile((HERE / "main.py").read_text(encoding="utf-8"), "main.py", "exec")


def solid(code, part, values):
    scope = {"cq": cq, "math": math, **DEFAULTS, **values, "target_part": part}
    exec(code, scope)
    shape = scope["result"].val()
    assert shape.isValid() and len(shape.Solids()) == 1, (part, values)
    box, centre = shape.BoundingBox(), shape.Center()
    return (shape.Volume(), centre.x, centre.y, centre.z,
            box.xmin, box.xmax, box.ymin, box.ymax, box.zmin, box.zmax)


@pytest.fixture(scope="module")
def graph():
    render = pytest.importorskip("y4d_spec.graph_render")
    path = HERE / "tone-hole-pipe.graph.json"
    return compile(render.transpile_graph(path, MANIFEST), "graph", "exec")


@pytest.fixture(scope="module")
def usual():
    return {part: solid(SCRIPT, part, {}) for part in PARTS}


def ends(setting):
    p = PARAMETERS[setting]
    if p["type"] == "select":
        return [o["value"] for o in p["options"] if o["value"] != p["default"]]
    if p["type"] == "checkbox":
        return [not p["default"]]
    return [v for v in (p["min"], p["max"]) if v != p["default"]]


# What must move with a setting for the pipe to stay possible.
WITH = {("bore", "min"): {"hole_diameter": 6}, ("bore_foot", "min"): {"hole_diameter": 6},
        ("lowest_note", "min"): {"finger_reach": 120}, ("hole_diameter", "max"): {"bore": 21, "bore_foot": 21},
        ("head_length", "max"): {"lowest_note": 62, "finger_reach": 38},
        ("groove_depth", "max"): {"wall": 5}, ("top_correction", "max"): {"head_length": 30}}


def settings(name, value):
    end = "min" if value == PARAMETERS[name].get("min") else "max"
    return {name: value, **WITH.get((name, end), {})}


@pytest.mark.parametrize("name", PARAMETERS)
def test_the_setting_changes_a_part_and_the_graph_agrees(name, usual, graph):
    moved = False
    for value in ends(name):
        values = settings(name, value)
        others = {k: v for k, v in values.items() if k != name}
        for part in PARTS:
            made = solid(SCRIPT, part, values)
            before = solid(SCRIPT, part, others) if others else usual[part]
            moved |= any(abs(a - b) > 1e-3 for a, b in zip(made, before))
            drawn = solid(graph, part, values)
            assert abs(drawn[0] - made[0]) < 1e-3 * made[0], (part, values)
            assert all(abs(a - b) < 0.01 for a, b in zip(drawn[1:], made[1:])), (part, values)
    assert moved, f"{name} changes nothing"
