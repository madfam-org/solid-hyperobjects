"""The notes, worked out again by another method.

`main.py` places the holes with closed formulas. This test does not reuse them: it takes only the
finished sizes and follows the sound wave through the pipe in short steps, from the foot to the
sounding edge, with one matrix for each hole. The first resonance must be the note asked for.

Equations: Noreland, Kergomard, Laloë, Vergez, Guillemain and Guilloteau, "The logical clarinet"
(arXiv:1209.3637), eqs. 2 to 13 for the drag of the wall and the holes; Debut, Kergomard and Laloë
(arXiv:physics/0309051), eqs. 13 and 14 for the length of a hole along the pipe and its join.
Open end of the foot: 0.6133 times its radius (Levine and Schwinger).

    python -m pytest tone-hole-pipe/tests/test_acoustics.py
"""

import cmath
import json
import math
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((HERE / "project.json").read_text(encoding="utf-8"))
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = {p["id"]: p["values"] for p in MANIFEST["presets"]}
LIMIT_CENTS = 6.0
RHO, ETA = 1.204, 1.81e-5  # air at 20 °C, kg/m³ and Pa·s


def sizes(values):
    """Run the sound model of main.py, without the solid, and read the sizes it chose."""
    source = (HERE / "main.py").read_text(encoding="utf-8").split("# The solid.")[0]
    sys.modules.setdefault("cadquery", types.ModuleType("cadquery"))
    scope = {**DEFAULTS, **values}
    exec(compile(source, "main.py", "exec"), scope)
    n = scope["hole_count"]
    return scope, scope["place"][1:n + 1], scope["hole"][1:n + 1]


def notes(values):
    """The frequencies asked for: the lowest note, then one per hole, from the names alone."""
    p = {**DEFAULTS, **values}
    steps = {"0": (0, 2, 4, 5, 7, 9, 11, 12, 14), "1": (0, 2, 3, 5, 7, 8, 10, 12, 14),
             "2": (0, 2, 4, 7, 9, 12, 14, 16, 19), "3": (0, 3, 5, 7, 10, 12, 15, 17, 19)}
    lowest = p["pitch_a4"] * 2 ** ((p["lowest_note"] - 69) / 12)
    return [lowest * 2 ** (s / 12) for s in steps[str(p["scale"])][:p["hole_count"] + 1]]


def impedance(scope, places, radii, opened, f):
    """Input impedance at the acoustic top with the first `opened` holes, from the foot, open."""
    c = 343.2 + 0.585 * (scope["air_temperature"] - 20)
    w, k = 2 * math.pi * f, 2 * math.pi * f / c
    top, tip = scope["top_correction"], scope["tip"]

    def bore(at):
        along = max(0.0, at - top) / (tip - top)
        return (scope["bore"] + (scope["bore_foot"] - scope["bore"]) * along) / 2000

    def along(z, start, stop):
        n = max(1, math.ceil((start - stop) / 2))
        for m in range(n):
            a = bore(start - (m + 0.5) * (start - stop) / n)
            v = a * math.sqrt(RHO * w / ETA)
            g = k * (1.045 / v + 1.08 / v ** 2 + 1j * (1 + 1.045 / v))
            zc = RHO * c / (math.pi * a * a) * (1 + 0.369 / v - 1j * (0.369 / v + 1.149 / v ** 2))
            t = cmath.tanh(g * (start - stop) / n / 1000)
            z = zc * (z + zc * t) / (zc + z * t)
        return z

    a = bore(tip)
    z = RHO * c / (math.pi * a * a) * ((k * a) ** 2 / 4 + 1j * k * 0.6133 * a)
    at = tip
    for number, (x, r) in enumerate(zip(places, radii), start=1):
        z, at = along(z, at, x), x
        a, r = bore(x), r / 1000
        d, area = r / a, math.pi * r * r
        deep = scope["wall"] / 1000 + r * d / 8 * (1 + 0.207 * d ** 3)
        inside = r * (0.82 - 0.193 * d - 1.09 * d ** 2 + 1.27 * d ** 3 - 0.71 * d ** 4)
        bend = math.tanh(1.84 * deep / r)
        if number <= opened:
            series = -r * d * d / (1.78 * bend + 0.94 + 0.54 * d + 0.285 * d * d)
            side = 1j * (math.tan(k * (deep + 0.82 * r)) + k * inside) + (k * r) ** 2 / 4
        else:
            series = -r * d * d / (1.78 / bend + 0.94 + 0.54 * d + 0.285 * d * d)
            side = 1j * (k * inside - 1 / math.tan(k * deep))
        side *= RHO * c / area
        half = 1j * RHO * w * series / (math.pi * a * a) / 2
        z = half + 1 / (1 / side + 1 / (z + half))
    return along(z, at, 0.0)


def distance(scope, places, radii, opened, target):
    """How far, in cents, the resonance of a finished pipe is from the target note."""
    def lean(cents):
        z = impedance(scope, places, radii, opened, target * 2 ** (cents / 1200))
        return z.imag if scope["top_end"] == 2 else (1 / z).imag
    low, high = -100.0, 100.0
    assert lean(low) < 0 < lean(high), f"no resonance within a semitone of note {opened}"
    for _ in range(24):
        middle = (low + high) / 2
        low, high = (middle, high) if lean(middle) < 0 else (low, middle)
    return round(low, 1)


def error_in_cents(values):
    """The distance of every note, the lowest first."""
    finished = sizes(values)
    return [distance(*finished, opened, target) for opened, target in enumerate(notes(values))]


CASES = {**PRESETS,
         "natural minor": {"scale": "1"}, "major pentatonic": {"scale": "2", "hole_count": 5},
         "minor pentatonic": {"scale": "3", "hole_count": 5}, "warm air": {"air_temperature": 30},
         "low pitch": {"pitch_a4": 415}, "thick wall": {"wall": 5},
         "closed top": {"top_end": "4", "lowest_note": 62, "bore": 14, "bore_foot": 14, "wall": 4}}


@pytest.mark.parametrize("name", CASES)
def test_every_note_is_the_one_asked_for(name):
    errors = error_in_cents(CASES[name])
    assert max(map(abs, errors)) <= LIMIT_CENTS, errors


@pytest.mark.parametrize("name", CASES)
def test_the_holes_fit_the_hand(name):
    scope, places, _ = sizes(CASES[name])
    for i in range(1, len(places)):
        gap = places[i - 1] - places[i]
        thumb = scope["thumb_hole"] and i + 1 == len(places)
        assert thumb or gap >= scope["finger_width"] - 1e-6
        assert i == scope["lower_hand"] or gap <= scope["finger_reach"] + 1e-6


def test_the_check_would_notice_a_wrong_hole():
    scope, places, radii = sizes({})
    places[2] += 5.0  # the third hole, 5 mm too near the foot
    assert distance(scope, places, radii, 3, notes({})[3]) < -LIMIT_CENTS


if __name__ == "__main__":
    for case, values in CASES.items():
        scope, places, radii = sizes(values)
        print(case, "| foot", round(scope["tip"] - scope["top_correction"], 1), "| x",
              [round(p - scope["top_correction"], 1) for p in places], "| dia",
              [round(2 * r, 1) for r in radii], "| cents", error_in_cents(values))
