"""Native arm sections. These tests measure geometry only.

With the pinned geometry extra installed, run from the repository root
    python -m pytest shelf-bracket/tests -q
"""

import json
import math
from pathlib import Path

import cadquery as cq
import pytest
from y4d_spec.constraint_dialect import broken_constraints
from y4d_spec.geometry import _exec_cartridge

HERE = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}


def build(**settings):
    body = _exec_cartridge(str(HERE / "main.py"), {**DEFAULTS, **settings}).val()
    assert isinstance(body, cq.Shape) and body.isValid()
    assert len(body.Solids()) == (2 if settings.get("target_part") == "bracket_pair" else 1)
    return body


def section(body, x, axis, position, thickness, diameter):
    """Probe both plate faces and the mid-plane, on each side of the nominal radius."""
    r = diameter / 2
    for depth in (0.1, thickness / 2, thickness - 0.1):
        for offset in (0, -r + 0.1, r - 0.1, -r - 0.1, r + 0.1):
            y, z = (position, depth) if axis == "horizontal" else (depth, position)
            assert body.isInside((x + offset, y, z)) == (abs(offset) > r), (axis, position, offset, depth)


@pytest.mark.parametrize("part,centers", [("bracket", [0]), ("bracket_pair", [-20, 20])])
def test_unbraced_both_arms(part, centers):
    body = build(brace=False, target_part=part)
    undrilled = build(brace=False, target_part=part, holes_per_arm=0)
    for x in centers:
        for pos in (12, 68):
            section(body, x, "horizontal", pos, 5, 4.5)
            section(body, x, "vertical", pos, 5, 4.5)
            assert undrilled.isInside((x, pos, 2.5))
            assert undrilled.isInside((x, 2.5, pos))
    assert undrilled.Volume() - body.Volume() == pytest.approx(len(centers) * 4 * math.pi * 2.25**2 * 5)


@pytest.mark.parametrize("arm", ["arm_h", "arm_v"])
@pytest.mark.parametrize("length,count", [(20, 2), (27, 2), (28, 2), (32, 3), (36, 4)])
def test_single_fallback_on_short_arm_only(arm, length, count):
    settings = {**DEFAULTS, arm: length, "screw_d": 4, "brace": False, "holes_per_arm": count}
    body = build(**settings)
    axis = "horizontal" if arm == "arm_h" else "vertical"
    section(body, 0, axis, (length + 5) / 2, 5, 4)
    full = build(holes_per_arm=0, **{arm: length}, brace=False)
    assert full.Volume() - body.Volume() == pytest.approx((count + 1) * math.pi * 2**2 * 5)
    alerts = [
        (rule.get("applies_to"), rule["severity"])
        for rule in MANIFEST["constraints"]
        if broken_constraints({"constraints": [rule]}, settings)
    ]
    assert alerts == [([arm], "warning")]


@pytest.mark.parametrize("arm", ["arm_h", "arm_v"])
def test_first_separated_pitch_keeps_both_holes(arm):
    settings = {**DEFAULTS, arm: 29, "screw_d": 4, "brace": False}
    assert not broken_constraints(MANIFEST, settings)
    body = build(**settings)
    axis = "horizontal" if arm == "arm_h" else "vertical"
    for position in (12, 17):
        section(body, 0, axis, position, 5, 4)


@pytest.mark.parametrize("preset", MANIFEST["presets"], ids=lambda p: p["id"])
def test_preset_fields_keep_their_centers(preset):
    values = {**DEFAULTS, **preset["values"]}
    assert not broken_constraints(MANIFEST, values)
    body = build(**values, target_part=preset["mode"])
    centers = [-25, 25] if preset["mode"] == "bracket_pair" else [0]
    h, v = {
        "light_shelf": ([12, 48], [12, 48]),
        "heavy_pair": ([15.5, 60, 104.5], [15.5, 50, 84.5]),
        "slim_no_brace": ([12, 78], [12, 58]),
    }[preset["id"]]
    for x in centers:
        for axis, positions in [("horizontal", h), ("vertical", v)]:
            for pos in positions:
                section(body, x, axis, pos, values["thickness"], values["screw_d"])


def test_gusset_obstruction_is_a_separate_review_hold():
    """A plate bore can end inside the gusset. Do not infer a clear passage from a plate section."""
    body = build()
    for pos in (12, 68):
        section(body, 0, "horizontal", pos, 5, 4.5)
        section(body, 0, "vertical", pos, 5, 4.5)
    assert body.isInside((0, 12, 7)) and body.isInside((0, 7, 12))
    assert not body.isInside((0, 68, 7)) and not body.isInside((0, 7, 68))


@pytest.mark.parametrize(
    "horizontal,width,thickness,tangent",
    [
        (80, 12, 20, 43),  # width limits the plate
        (40, 80, 20, 52),  # horizontal arm limits it
        (100, 80, 20, 64),  # vertical arm limits it
        (120, 80, 12, 56),  # requested thickness is unchanged
    ],
)
def test_upright_warning_respects_effective_thickness(horizontal, width, thickness, tangent):
    [rule] = [r for r in MANIFEST["constraints"] if r.get("applies_to") == ["arm_v"]]
    settings = dict(
        DEFAULTS, arm_h=horizontal, width=width, thickness=thickness, holes_per_arm=3, screw_d=8
    )
    for delta in (-1, 0, 1):
        problems = broken_constraints({"constraints": [rule]}, dict(settings, arm_v=tangent + delta))
        assert bool(problems) == (delta <= 0)
