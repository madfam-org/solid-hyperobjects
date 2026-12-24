"""
Torsion Pendulum — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The pendulum of the clocks that run a year on one winding. Four balls hang from a thin ribbon and
turn slowly one way and back: it is the twist of the ribbon that returns them, not gravity. A fork
near the top of the ribbon tells the escapement when to let a tooth go. Turning the balls inward
makes it quicker.

Parts:
  - ball_pendulum: a hub with its arms and balls
  - ribbon: the thin strip that twists, with a block at each end
  - ribbon_fork: it clips on the ribbon and holds the pin of the pallets between its tines
  - ribbon_hanger: it holds the top block, and turns on its screw to set the beat

Model frame: millimetres, every part hanging where it works on the z axis, z up: the middle of the
balls lies on z = 0. The ribbon's flat side faces ±y, and the fork reaches along +x.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write torsion-pendulum`.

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


target_part = str(PARAM(lambda: target_part, "ball_pendulum"))
balls = int(PARAM(lambda: balls, 4))
ball_dia = float(PARAM(lambda: ball_dia, 22))
swing_dia = float(PARAM(lambda: swing_dia, 58))
strip_long = float(PARAM(lambda: strip_long, 120))
strip_wide = float(PARAM(lambda: strip_wide, 3))
strip = float(PARAM(lambda: strip, 0.6))
pin_dia = float(PARAM(lambda: pin_dia, 1.6))
tine = float(PARAM(lambda: tine, 14))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_wheels

HUB = 0.24 * ball_dia + strip_wide + 2.0               # of the hub, radius
BLOCK = (strip_wide + 2.0 * pin_dia, strip + 2.0 * max(1.0, pin_dia), 3.2 * pin_dia + 2.0)      # wide, thick, high
STEM = BLOCK[1] / 2.0 + 0.6 * pin_dia + 1.5            # the column over the hub, radius
FOOT = 0.42 * ball_dia + 2.0                           # underside of the lower block
LOW = FOOT + BLOCK[2]                                  # where the ribbon begins
HIGH = LOW + strip_long
FORK = HIGH - 0.16 * strip_long - 2.0 * pin_dia        # height of the fork


def across(x, z, diameter, long, y=0.0):
    """A pin or a hole along y."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(long).translate((x, y + long / 2.0, z))


def ball_pendulum():
    r = ball_dia / 2.0
    ball = cq.Workplane("XY").sphere(r).intersect(disc(3.0 * r, 1.985 * r, -0.9925 * r))        # a small flat above and below
    body = disc(2.0 * HUB, 0.5 * ball_dia, -0.25 * ball_dia)
    for k in range(balls):
        a = 360.0 * k / balls + 180.0 / balls
        x, y = swing_dia / 2.0 * math.cos(math.radians(a)), swing_dia / 2.0 * math.sin(math.radians(a))
        rod = cq.Workplane("YZ").circle(0.11 * ball_dia).extrude(swing_dia / 2.0 - 0.6 * r - 0.3 * HUB).translate((0.3 * HUB, 0, 0)).rotate((0, 0, 0), (0, 0, 1), a)
        body = body.union(rod).union(ball.rotate((0, 0, 0), (0, 0, 1), a).translate((x, y, 0)))
    wide = BLOCK[0] + 2.0 * play
    column = cq.Workplane("XY").box(wide + 3.0, 2.0 * STEM, LOW, centered=(True, True, False)).intersect(disc(2.0 * max(HUB, 0.62 * wide + 1.5), LOW))
    slot = cq.Workplane("XY").box(wide, BLOCK[1] + 2.0 * play, BLOCK[2] + 1.0, centered=(True, True, False)).translate((0, 0, FOOT - play))
    return body.union(column).cut(slot).cut(across(0.0, FOOT + BLOCK[2] / 2.0, pin_dia, 6.0 * STEM))


def block(z):
    body = cq.Workplane("XY").box(BLOCK[0], BLOCK[1], BLOCK[2], centered=(True, True, False)).translate((0, 0, z))
    return body.cut(across(0.0, z + BLOCK[2] / 2.0, pin_dia + 0.2, 2.0 * BLOCK[1]))


def ribbon():
    strip_ = cq.Workplane("XY").box(strip_wide, strip, strip_long + 2.0, centered=(True, True, False)).translate((0, 0, LOW - 1.0))
    return strip_.union(block(FOOT)).union(block(HIGH))


def ribbon_fork():
    """It goes on from the -x side; the screw that closes it stands beside the ribbon."""
    thick = strip + 2.0 * max(1.4, pin_dia)
    back, front = strip_wide / 2.0 + 2.8 * pin_dia, strip_wide / 2.0 + 2.0
    high = 2.4 * pin_dia + 1.0
    body = cq.Workplane("XY").box(back + front, thick, high, centered=(False, True, True)).translate((-back, 0, FORK))
    body = body.cut(cq.Workplane("XY").box(back + strip_wide / 2.0 + 0.1, strip + 0.1, high + 2.0, centered=(False, True, True)).translate((-back, 0, FORK)))
    gap, wide = pin_dia + 2.0 * play, max(1.0, 0.8 * pin_dia)
    root = cq.Workplane("XY").box(wide + 1.0, gap + 2.0 * wide, wide, centered=(False, True, True)).translate((front - 1.0, 0, FORK))
    body = body.union(root)
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("XY").box(tine - front + 1.0, wide, wide, centered=(False, True, True)).translate((front - 1.0, s * (gap + wide) / 2.0, FORK)))
    return body.cut(across(-strip_wide / 2.0 - 1.4 * pin_dia, FORK, pin_dia, 3.0 * thick))


def ribbon_hanger():
    wide, thick = BLOCK[0] + 2.0, BLOCK[1] + 2.0 * play
    cheek = max(1.6, pin_dia)
    top = HIGH + BLOCK[2] + 1.0
    body = cq.Workplane("XY").box(wide, thick + 2.0 * cheek, BLOCK[2] + 1.0 + 2.0 * cheek, centered=(True, True, False)).translate((0, 0, HIGH))
    body = body.cut(cq.Workplane("XY").box(wide + 2.0, thick, BLOCK[2] + 2.0, centered=(True, True, False)).translate((0, 0, HIGH - 1.0)))
    body = body.cut(across(0.0, HIGH + BLOCK[2] / 2.0, pin_dia, 4.0 * thick + 4.0 * cheek))
    reach = thick / 2.0 + cheek + 2.6 * pin_dia + 2.0  # the ear at the back, with the screw on which it turns
    ear = cq.Workplane("XY").box(2.6 * pin_dia + 2.0, reach, cheek, centered=(True, False, False)).translate((0, 0, top + cheek))
    ear = ear.union(disc(2.6 * pin_dia + 2.0, cheek, top + cheek, 0.0, reach))
    return body.union(ear).cut(disc(1.25 * pin_dia, 4.0 * cheek, top, 0.0, reach))


MAKERS = {"ball_pendulum": ball_pendulum, "ribbon": ribbon, "ribbon_fork": ribbon_fork, "ribbon_hanger": ribbon_hanger}
result = MAKERS.get(target_part, ball_pendulum)()
