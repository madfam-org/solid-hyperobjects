"""Measure the illustrated outline, window and screw centres only."""

import json
from pathlib import Path

import pytest
from y4d_spec.geometry import _exec_cartridge

HERE = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}


def build(part, **params):
    body = _exec_cartridge(str(HERE / "main.py"), {**params, "target_part": part}).val()
    assert body.isValid() and len(body.Solids()) == 1
    return body.Solids()[0]


def size(body):
    box = body.BoundingBox()
    return box.xlen, box.ylen, box.zlen


def test_rocker_outline_preserves_window_and_screw_centres():
    [preset] = [p for p in MANIFEST["presets"] if p["id"] == "rocker_outline"]
    assert preset["visible_in_modes"] == [preset["mode"]] == ["single_gang"]
    assert preset["values"].keys() == DEFAULTS.keys()
    body = build(preset["mode"], **preset["values"])
    assert size(body) == pytest.approx((81.28, 123.698, 5.08))
    for sign in (-1, 1):
        for z in (0.2, 2.54, 4.8):
            assert not body.isInside((0, sign * 41.67, z))
            assert body.isInside((4, sign * 41.67, z))
            assert not body.isInside((sign * 13, 0, z))
            assert body.isInside((sign * 13.4, 0, z))
            assert not body.isInside((0, sign * 33, z))
            assert body.isInside((0, sign * 33.7, z))


@pytest.mark.parametrize("part", ["single_gang", "blank_plate", "eu_round"])
def test_optional_total_width(part):
    assert DEFAULTS["extra_width"] == 0
    old = {k: v for k, v in DEFAULTS.items() if k != "extra_width"}
    before, default = build(part, **old), build(part, **DEFAULTS)
    assert not before.cut(default).Solids() and not default.cut(before).Solids()
    wide = build(part, **old, extra_width=20)
    if part == "eu_round":
        assert not before.cut(wide).Solids() and not wide.cut(before).Solids()
    else:
        assert size(before) == pytest.approx((69.85, 114.3, 3))
        assert size(wide) == pytest.approx((89.85, 114.3, 3))
        assert wide.Center().x == pytest.approx(0)
