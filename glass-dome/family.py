"""
Glass dome — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The bell of glass that keeps dust and draughts off an open movement: a skeleton clock, a torsion
clock, a mystery clock. It stands in the groove of a moulded base, on a soft cushion, round a
raised bed for the clock.

Parts:
  - dome: straight wall, round shoulder, small flat on top
  - plinth: moulded, with a groove for the glass
  - cushion: lies in the groove under the edge of the glass
  - bed: raised plate that carries the clock
  - bun_foot: three, under the base

Model frame: millimetres, +y up and +z toward the viewer, the upper face of the bed at y = 0 with
its middle at the origin

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write glass-dome`.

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


target_part = str(PARAM(lambda: target_part, "dome"))
clock_dia = float(PARAM(lambda: clock_dia, 150))
clock_high = float(PARAM(lambda: clock_high, 220))
air = float(PARAM(lambda: air, 8))
glass = float(PARAM(lambda: glass, 2.5))
base_high = float(PARAM(lambda: base_high, 26))
bed_high = float(PARAM(lambda: bed_high, 5))
foot_dia = float(PARAM(lambda: foot_dia, 18))
play = float(PARAM(lambda: play, 0.6))

# inline-parts: clock_wheels

# Everything is built standing, with z up, and turned at the end.
R = clock_dia / 2.0 + air                     # inner radius of the glass
GROOVE = 1.4 * glass + 1.0                    # depth of the groove
FLOOR = -bed_high                             # upper face of the base
EDGE = FLOOR - GROOVE + 0.9 * glass           # the glass stands here, on the cushion
TALL = clock_high + air                       # the glass clears the clock by this height
ROUND = min(R, 0.8 * TALL)                    # height of the round shoulder
FLAT = 0.12 * R                               # radius of the small flat on top
OUT = R + glass + play                        # outer radius of the groove
WIDE = OUT + 0.6 * base_high                  # radius of the base at its foot
LOW = FLOOR - base_high


def stand(body):
    """From z up to y up."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def dome():
    def shell(out):
        r, h = R + out, ROUND + out
        last = math.degrees(math.acos(FLAT / r))
        return [(r * math.cos(math.radians(last * k / 20.0)), TALL - ROUND + h * math.sin(math.radians(last * k / 20.0)) / math.sin(math.radians(last))) for k in range(21)]
    inside = shell(0.0)
    return stand(turned([(R, EDGE), (R + glass, EDGE)] + shell(glass) + [(0.0, TALL + glass), (0.0, TALL)] + inside[::-1]))


def plinth():
    b, inner = base_high, R - play
    side = [(WIDE, LOW), (WIDE, LOW + 0.24 * b), (WIDE - 0.08 * b, LOW + 0.32 * b), (WIDE - 0.3 * b, LOW + 0.5 * b), (WIDE - 0.36 * b, LOW + 0.66 * b), (WIDE - 0.2 * b, LOW + 0.76 * b), (WIDE - 0.2 * b, LOW + 0.9 * b), (WIDE - 0.3 * b, FLOOR)]
    body = turned([(0.0, LOW)] + side + [(OUT, FLOOR), (OUT, FLOOR - GROOVE), (inner, FLOOR - GROOVE), (inner, FLOOR), (0.0, FLOOR)])
    for k in range(3):
        body = body.cut(disc(0.4 * foot_dia, 0.3 * b, LOW - 0.01, *place(k)))
    return stand(body)


def place(k):
    a = math.radians(90.0 + 120.0 * k)
    r = WIDE - 0.6 * foot_dia
    return (r * math.cos(a), r * math.sin(a))


def cushion():
    a, b, h = R - play + 0.1, OUT - 0.1, 0.9 * glass
    z = FLOOR - GROOVE
    e = 0.25 * min(h, b - a)
    return stand(turned([(a + e, z), (b - e, z), (b, z + e), (b, z + h - e), (b - e, z + h), (a + e, z + h), (a, z + h - e), (a, z + e)]))


def bed():
    r = min(clock_dia / 2.0, R - play - 1.0)
    return stand(turned([(0.0, -bed_high), (r, -bed_high), (r, -0.6 * bed_high), (r - 0.3 * bed_high, -0.3 * bed_high), (r - 0.3 * bed_high, 0.0), (0.0, 0.0)]))


def bun_foot():
    r, h, peg = foot_dia / 2.0, 0.6 * foot_dia, 0.2 * foot_dia - 0.1
    x, y = place(0)
    shape = [(0.0, 0.0), (0.6 * r, 0.0), (0.95 * r, 0.2 * h), (r, 0.45 * h), (0.85 * r, 0.75 * h), (0.6 * r, h), (peg, h), (peg, h + 0.28 * base_high), (0.0, h + 0.28 * base_high)]
    return stand(turned(shape).translate((x, y, LOW - h)))


MAKERS = {"dome": dome, "plinth": plinth, "cushion": cushion, "bed": bed, "bun_foot": bun_foot}
result = MAKERS.get(target_part, dome)()
