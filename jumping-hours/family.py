"""
Jumping Hours — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The hour as a number in a window that changes all at once. A disc with twelve points carries the
hours. The minute hand's own arbor has a finger that moves it one point an hour, and a spring
finishes the jump in an instant.

Parts:
  - hour_disc: twelve points underneath, the hours on top
  - hour_finger: on the arbor of the minute hand
  - hour_jumper: holds the disc and finishes the jump
  - hour_plate: the window, and the circle of minutes round the finger's arbor

Model frame: millimetres, +z toward the viewer, every part where it works: the hour disc's axis at
the origin with the hour shown at the top, the minute arbor straight below it. The star lies on z
= 0 with its disc over it and the dial plate over both.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write jumping-hours`.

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


target_part = str(PARAM(lambda: target_part, "hour_disc"))
disc_dia = float(PARAM(lambda: disc_dia, 84))
figure_size = float(PARAM(lambda: figure_size, 12))
relief = float(PARAM(lambda: relief, 0.8))
disc_hours = int(PARAM(lambda: disc_hours, 12))
star_dia = float(PARAM(lambda: star_dia, 44))
finger_reach = float(PARAM(lambda: finger_reach, 22))
thickness = float(PARAM(lambda: thickness, 2))
bore = float(PARAM(lambda: bore, 5))
arbor_dia = float(PARAM(lambda: arbor_dia, 6))
blade = float(PARAM(lambda: blade, 1.2))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_wheels clock_jumps clock_marks

TIP = star_dia / 2.0
ROOT = TIP - 0.4 * 2.0 * math.pi * TIP / disc_hours
STEP = 2.0 * math.pi * TIP / disc_hours
NOSE = 0.7 * nose_for(disc_hours, TIP, ROOT)
HOLD = nose_place(disc_hours, TIP, ROOT, NOSE)
AXIS = finger_axis(disc_hours, TIP, finger_reach, 0.55 if disc_hours < 18 else 0.62)
WIDE = max(0.16 * STEP, 0.8)
GAP = 0.4
TOP = 2.0 * thickness + GAP                   # upper face of the hour disc
FACE = TOP + relief + GAP                     # lower face of the dial plate
RING = disc_dia / 2.0 - 0.95 * figure_size    # the circle of the figures


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def hour_disc():
    star = flat(star_points(disc_hours, TIP, ROOT), thickness + GAP + 0.2).rotate((0, 0, 0), (0, 0, 1), -90.0 + 180.0 / disc_hours)
    body = star.union(disc(disc_dia, thickness, thickness + GAP))
    body = body.union(dial_figures([str(k if k else disc_hours) for k in range(disc_hours)], RING, figure_size, relief + 0.2, TOP - 0.2, upright=False))
    return drill(body, bore)


def hour_finger():
    body = finger(arbor_dia, arbor_dia + 5.0, finger_reach, WIDE, thickness).rotate((0, 0, 0), (0, 0, 1), -90.0)
    return body.translate((0, -AXIS, 0))


SIDE = -90.0 + 360.0 / disc_hours * (disc_hours // 4)            # a gap at three o'clock


def hour_jumper():
    out = TIP + 0.7 * NOSE + blade
    return jumper(spot(HOLD, SIDE), spot(out, SIDE), spot(out + 0.6 * screw_dia, SIDE + 50.0), NOSE, blade, thickness, screw_dia)


def hour_plate():
    """A figure of eight: the disc's circle and the circle of the minutes, joined."""
    small = 0.5 * disc_dia + 3.0
    big = max(finger_reach + 6.0, 0.62 * disc_dia)
    body = capsule((0, 0), (0, -AXIS), 2.0 * small, thickness, FACE).union(disc(2.0 * big, thickness, FACE, 0.0, -AXIS))
    marks = dial_marks(60, big - 7.0, big - 3.0, 0.8, relief + 0.2, FACE + thickness - 0.2, 1, 5).add(dial_marks(12, big - 9.0, big - 3.0, 1.6, relief + 0.2, FACE + thickness - 0.2))
    body = body.union(marks.translate((0, -AXIS, 0)))
    wide, tall = 1.5 * figure_size, 1.25 * figure_size
    body = body.union(cq.Workplane("XY").rect(wide + 3.0, tall + 3.0).extrude(thickness).translate((0, RING, FACE)))
    body = body.cut(cq.Workplane("XY").rect(wide, tall).extrude(thickness + 2.0 * relief + 2.0).translate((0, RING, FACE - 1.0)))
    return drill(body, arbor_dia + 1.0, 0.0, -AXIS)


MAKERS = {"hour_disc": hour_disc, "hour_finger": hour_finger, "hour_jumper": hour_jumper, "hour_plate": hour_plate}
result = MAKERS.get(target_part, hour_disc)()
