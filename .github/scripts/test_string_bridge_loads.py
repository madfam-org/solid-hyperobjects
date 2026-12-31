"""string-bridge: the string loads of docs/loads.json, worked out again another way.

The file states T = 4 mu L^2 f^2 in SI units. Here the pull comes from the string maker's own
form, T[lb] = UW (2 L F)^2 / 386.4 with UW in lb/in and L in inches, and the forces on a
standing bridge from the two string directions as vectors. Stdlib only, no kernel.
"""

import json
import math
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[2] / "string-bridge"
MANIFEST = json.loads((HERE / "project.json").read_text())
LOADS = json.loads((HERE / "docs" / "loads.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = {p["id"]: {**DEFAULTS, **p["values"]} for p in MANIFEST["presets"]}
NEWTON = 4.4482216  # one pound-force
LIMITS = LOADS["limits_mpa"]


def pounds(string):
    unit_weight = string["unit_mass_g_per_m"] / 1000 * 0.0254 / 0.45359237
    hertz = 27.5 * 2 ** ((string["note"] - 21) / 12)
    return unit_weight * (2 * string["length_mm"] / 25.4 * hertz) ** 2 / 386.4


def test_every_preset_has_its_loads():
    assert set(LOADS["presets"]) == set(PRESETS)
    for key, load in LOADS["presets"].items():
        assert len(load["strings"]) == PRESETS[key]["string_count"]


def test_the_published_example():
    """The chart prints 23.3 lb for the plain steel .012 at e', 25.5 in."""
    string = {"unit_mass_g_per_m": 3.190e-5 * 0.45359237 / 0.0254 * 1000, "length_mm": 647.7, "note": 64}
    assert pounds(string) == pytest.approx(23.3, abs=0.1)


@pytest.mark.parametrize("key", sorted(PRESETS))
def test_pull(key):
    load = LOADS["presets"][key]
    for string in load["strings"]:
        if string["unit_mass_g_per_m"] is not None:
            assert pounds(string) * NEWTON == pytest.approx(string["pull_n"], rel=0.005)
    assert sum(s["pull_n"] for s in load["strings"]) == pytest.approx(load["pull_n"], abs=0.5)


@pytest.mark.parametrize("key", sorted(PRESETS))
def test_forces_and_limits(key):
    load, v = LOADS["presets"][key], PRESETS[key]
    over_top = v["string_height_saddle"] - v["slot_width"] / 2 - v["top_level"]
    if load["mode"] == "flat":
        # Bending stress on the glued rectangle: moment over its section modulus.
        modulus = v["base_width"] * v["base_length"] ** 2 / 6
        assert load["pull_n"] * over_top / modulus == pytest.approx(load["top_lifting_mpa"], abs=0.002)
        area = v["base_width"] * v["base_length"]
        assert load["pull_n"] / area == pytest.approx(load["glue_shear_mpa"], abs=0.002)
        assert load["top_lifting_mpa"] <= LIMITS["top_lifting"]
        assert load["glue_shear_mpa"] <= LIMITS["glue_shear"]
        return
    # Each string pulls the crest along both of its directions; add the downward parts.
    down = 0.0
    for run, fall in ((v["scale_length"], v["string_height_saddle"]), (v["anchor_offset"], v["anchor_drop"])):
        down += load["pull_n"] * fall / math.hypot(run, fall)
    assert down == pytest.approx(load["press_on_top_n"], abs=0.3)
    feet = 2 if load["mode"] == "arched_bridge" else v["foot_count"]
    pressing = down / (feet * v["foot_width"] * v["foot_length"])
    assert pressing == pytest.approx(load["top_pressing_mpa"], abs=0.005)
    # A beam on two neighbouring feet with the whole load in the middle.
    step = (v["foot_span"] - v["foot_width"]) / max(feet - 1, 1)
    deep = over_top - v["arch_height"]
    bending = (down * step / 4) / (v["saddle_thickness"] * deep ** 2 / 6)
    assert bending == pytest.approx(load["bridge_bending_mpa"], rel=0.01)
    assert load["top_pressing_mpa"] <= LIMITS["top_pressing"]
    assert load["bridge_bending_mpa"] <= LIMITS["hardwood_bending"]


def test_limits_follow_from_the_published_strengths():
    """Wood Handbook table 5-3a at 12 % moisture, 60 % left after ten years, then our factor."""
    assert LIMITS["top_lifting"] == pytest.approx(2.6 * 0.6 / 3, abs=0.005)
    assert LIMITS["glue_shear"] == pytest.approx(7.9 * 0.6 / 3, abs=0.005)
    assert LIMITS["top_pressing"] == pytest.approx(4.0 * 0.6 / 1.5, abs=0.005)
    assert LIMITS["hardwood_bending"] == pytest.approx(109 * 0.6 / 3, abs=0.05)
