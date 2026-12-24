"""
Motion Work — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The three small parts behind every dial that make one arbor drive two hands. The cannon pinion
sits on the centre arbor and carries the minute hand; it turns a minute wheel off to one side; and
the minute wheel's own pinion turns the hour wheel, whose pipe rides on the cannon and carries the
hour hand, once in twelve hours or once in twenty-four.

Parts:
  - cannon_pinion: friction-tight on the centre arbor, with the seat of the minute hand on top
  - minute_wheel: the wheel off to one side, with its own pinion
  - hour_wheel: the wheel whose pipe carries the hour hand

Model frame: millimetres, every part on its own axis, all at the heights they work at: z = 0 is
the lower face of the cannon pinion and of the minute wheel. In both wheels a tooth stands on +x,
and in both pinions a leaf.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write motion-work`.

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


target_part = str(PARAM(lambda: target_part, "cannon_pinion"))
dial_hours = int(PARAM(lambda: dial_hours, 12))
module = float(PARAM(lambda: module, 1.2))
cannon_leaves = int(PARAM(lambda: cannon_leaves, 12))
minute_leaves = int(PARAM(lambda: minute_leaves, 10))
thickness = float(PARAM(lambda: thickness, 2.5))
arbor_dia = float(PARAM(lambda: arbor_dia, 4))
post_dia = float(PARAM(lambda: post_dia, 3))
wall = float(PARAM(lambda: wall, 1.2))
play = float(PARAM(lambda: play, 0.2))
hour_pipe = float(PARAM(lambda: hour_pipe, 8))
minute_seat = float(PARAM(lambda: minute_seat, 4))

# inline-parts: clock_teeth clock_wheels

FIRST, SECOND = (3, 4) if dial_hours < 18 else (4, 6)
MINUTE_TEETH, HOUR_TEETH = FIRST * cannon_leaves, SECOND * minute_leaves
APART = module * (cannon_leaves + MINUTE_TEETH) / 2.0       # centre arbor to post
INNER = 2.0 * APART / (minute_leaves + HOUR_TEETH)          # module of the second pair
GAP = 0.6                                                   # between the two levels
UP = thickness + GAP                                        # lower face of the hour wheel
CANNON = arbor_dia + 2.0 * wall
TOP = UP + thickness + hour_pipe                            # top of the hour pipe


def cannon_pinion():
    body = flat(clock_pinion_outline(cannon_leaves, module, MINUTE_TEETH), thickness)
    body = body.union(disc(CANNON, TOP + minute_seat - thickness / 2.0, thickness / 2.0))
    flat_at = CANNON / 2.0 - 0.45 * wall
    for side in (-1.0, 1.0):
        body = body.cut(cq.Workplane("XY").box(wall, 2.0 * CANNON, minute_seat, centered=(True, True, False)).translate((side * (flat_at + wall / 2.0), 0, TOP + 0.4)))
    return drill(body, arbor_dia)


def minute_wheel():
    body = flat(clock_wheel_outline(MINUTE_TEETH, module, cannon_leaves), thickness)
    leaves = flat(clock_pinion_outline(minute_leaves, INNER, HOUR_TEETH), 1.5 * thickness + GAP + 0.4, thickness / 2.0)
    return drill(body.union(leaves), post_dia + play)


def hour_wheel():
    body = flat(clock_wheel_outline(HOUR_TEETH, INNER, minute_leaves), thickness, UP)
    pipe = CANNON + 2.0 * play + 2.0 * wall
    return drill(body.union(disc(pipe, thickness / 2.0 + hour_pipe, UP + thickness / 2.0)), CANNON + 2.0 * play)


MAKERS = {"cannon_pinion": cannon_pinion, "minute_wheel": minute_wheel, "hour_wheel": hour_wheel}
result = MAKERS.get(target_part, cannon_pinion)()
