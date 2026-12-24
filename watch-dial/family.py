"""
Watch and Clock Dial — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The plate a clock is read from. The plain dial carries raised minute and hour marks and, if asked,
figures in the numerals of either script, for twelve hours or for twenty-four, with a window for
the date. The regulator dial gives each hand its own circle, minutes outside, seconds above, hours
below, as in the clocks watchmakers set the others by.

Parts:
  - dial: one centre for all the hands
  - regulator_dial: a circle for each hand

Model frame: millimetres, the centre of the dial at the origin, its back at z = 0 and its face
toward +z, twelve o'clock toward +y.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write watch-dial`.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "dial"))
dial_dia = float(PARAM(lambda: dial_dia, 120))
thickness = float(PARAM(lambda: thickness, 2))
relief = float(PARAM(lambda: relief, 0.8))
centre_bore = float(PARAM(lambda: centre_bore, 10))
feet = float(PARAM(lambda: feet, 3))
dial_hours = int(PARAM(lambda: dial_hours, 12))
mark_length = float(PARAM(lambda: mark_length, 6))
mark_width = float(PARAM(lambda: mark_width, 2))
numerals = int(PARAM(lambda: numerals, 2))
figure_size = float(PARAM(lambda: figure_size, 11))
date_window = int(PARAM(lambda: date_window, 0))

# inline-parts: clock_wheels clock_marks

ROMAN = ("XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI")
EDGE = dial_dia / 2.0 - 2.0                   # outer end of the marks
UP = thickness - 0.2                          # marks and figures start inside the plate


def plate():
    body = disc(dial_dia, thickness)
    if feet > 0:
        for clock in (315.0, 135.0):
            body = body.union(disc(2.5, feet + 0.5, -feet, *dial_point(0.36 * dial_dia, clock)))
    return body


def strings():
    """The figures in clockwise order from the top."""
    if numerals == 0:
        return []
    if numerals == 3 and dial_hours < 18:
        out = list(ROMAN)
    else:
        out = [str(k if k else dial_hours) for k in range(dial_hours)]
    if numerals == 1:
        out = [s if k % (dial_hours // 4) == 0 else "" for k, s in enumerate(out)]
    return out


def dial():
    high = relief + 0.2
    body = plate()
    body = body.union(dial_marks(60, EDGE - 0.5 * mark_length, EDGE, max(0.5, 0.35 * mark_width), high, UP, 1, 5))
    body = body.union(dial_marks(dial_hours, EDGE - mark_length, EDGE, mark_width, high, UP))
    texts = strings()
    ring = EDGE - mark_length - 0.85 * figure_size
    if date_window and texts:
        texts[dial_hours // 4] = ""
    if texts:
        body = body.union(dial_figures(texts, ring, figure_size * (0.8 if numerals == 3 else 1.0), high, UP, upright=numerals != 3))
    if date_window:
        wide = 1.5 * figure_size
        body = body.union(cq.Workplane("XY").rect(wide + 2.0, figure_size + 2.0).extrude(high).translate((ring, 0, UP)))
        body = body.cut(cq.Workplane("XY").rect(wide, figure_size).extrude(4.0 * thickness + 2.0 * relief).translate((ring, 0, -1.0)))
    return drill(body, centre_bore)


def circle_of(count, major, radius, width, height, z, labels, size):
    """A small dial round its own centre: marks, and figures inside them."""
    marks = dial_marks(count, radius - 0.12 * radius, radius, width, height, z)
    marks = marks.add(dial_marks(major, radius - 0.2 * radius, radius - 0.11 * radius, 1.6 * width, height, z))
    return marks.add(dial_figures(labels, 0.62 * radius, size, height, z))


def regulator_dial():
    high, away = relief + 0.2, 0.215 * dial_dia
    small = 0.155 * dial_dia
    body = plate()
    body = body.union(dial_marks(60, EDGE - 0.5 * mark_length, EDGE, max(0.5, 0.35 * mark_width), high, UP, 1, 5))
    body = body.union(dial_marks(12, EDGE - mark_length, EDGE, mark_width, high, UP))
    size = 0.3 * small
    seconds_ = circle_of(60, 12, small, max(0.4, 0.02 * small), high, UP, ["60", "", "15", "", "30", "", "45", ""], size)
    hours_ = circle_of(dial_hours, 4, small, max(0.5, 0.04 * small), high, UP, [str(dial_hours), "", str(dial_hours // 4), "", str(dial_hours // 2), "", str(3 * dial_hours // 4), ""], size)
    body = body.union(seconds_.translate((0, away, 0))).union(hours_.translate((0, -away, 0)))
    small_bore = min(centre_bore, 0.35 * small)
    return drill(drill(drill(body, small_bore), 0.6 * small_bore, 0.0, away), small_bore, 0.0, -away)


MAKERS = {"dial": dial, "regulator_dial": regulator_dial}
result = MAKERS.get(target_part, dial)()
