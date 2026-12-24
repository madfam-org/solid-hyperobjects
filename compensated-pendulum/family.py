"""
Compensated Pendulum — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Two ways to keep a pendulum the same length in summer and winter. A steel rod grows when it warms,
and the clock loses. In the gridiron, steel rods let the bob down while brass rods, which grow
more, lift it back up: with the right lengths nothing moves. In the mercury pendulum the bob is a
jar, and the mercury climbs in it as the rod grows. The lengths come from how much each metal
grows.

Parts:
  - outer_down: steel: it hangs from the suspension and carries the rest
  - outer_up: brass: it stands on the outer frame
  - inner_down: steel: it hangs from the outer pair
  - inner_up: brass: it stands on the inner pair
  - centre_rod: steel: it hangs from the last pair and carries the bob
  - jar: for the mercury, with a line at the height that keeps time
  - jar_stirrup: it holds the jar under a steel rod

Model frame: millimetres, drawn hanging, +y up and +z toward the viewer. The top of the outer
frame lies on y = 0, and the middle of the bob, or of the mercury, on y = −`length`. All the rods
lie in the plane z = 0.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write compensated-pendulum`.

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


target_part = str(PARAM(lambda: target_part, "outer_down"))
length = float(PARAM(lambda: length, 360))
rod_dia = float(PARAM(lambda: rod_dia, 5))
bar = float(PARAM(lambda: bar, 6))
play = float(PARAM(lambda: play, 0.3))
down_growth = int(PARAM(lambda: down_growth, 115))
up_growth = int(PARAM(lambda: up_growth, 190))
jar_dia = float(PARAM(lambda: jar_dia, 46))
glass = float(PARAM(lambda: glass, 1.8))

# inline-parts: clock_wheels

GAP = 1.2 * bar                                        # between one cross bar and the next
STEP = bar + GAP
SEAT = 0.3 * bar                                       # the brass feet stand this deep
SIDE = 1.75 * rod_dia                                  # from one rod to the next
DEEP = 1.7 * rod_dia                                   # of the bars, front to back
BRASS = length * down_growth / float(up_growth - down_growth)      # in the way down to the bob
DROP = BRASS / 2.0 + 2.0 * STEP - SEAT                 # from the top of the grid to the top of its lowest bar
HEAD = 0.8 * GAP
MERCURY = 2.0 * down_growth * length / (1820.0 - 2.0 * 90.0 - down_growth)      # height of the column; glass grows 90, and mercury, in volume, 1820
FLOOR = -length - MERCURY / 2.0                        # inside of the jar's bottom
BASE = max(1.5 * glass, 2.5)                           # bottom of the jar
TALL = 1.3 * MERCURY + 4.0                             # inside of the jar


def beam(half, top, height=None):
    """A cross bar whose upper face lies at y = `top`."""
    return cq.Workplane("XY").box(2.0 * half, height or bar, DEEP).translate((0, top - (height or bar) / 2.0, 0))


def rod(x, top, low, diameter=None):
    return cq.Workplane("XZ").circle((diameter or rod_dia) / 2.0).extrude(top - low).translate((x, top, 0))


def notch(x, top, low):
    """Room for a rod that comes in from the front."""
    w = rod_dia + 2.0 * play
    slot = cq.Workplane("XY").box(w, top - low, DEEP, centered=(True, False, False)).translate((x, low, 0))
    return rod(x, top, low, w).union(slot)


def outer_down():
    half = 4.0 * SIDE + 0.9 * rod_dia
    body = beam(half, 0.0).union(beam(half, -DROP))
    for x in (-4.0 * SIDE, 4.0 * SIDE):
        body = body.union(rod(x, -0.5 * bar, -DROP - 0.5 * bar))
    for x in (-3.0 * SIDE, 3.0 * SIDE):
        body = body.cut(notch(x, 1.0 - DROP, -DROP - SEAT))
    body = body.cut(notch(0.0, 1.0 - DROP, -DROP - bar - 1.0))
    eye = cq.Workplane("XY").box(3.0 * rod_dia, 3.0 * rod_dia, DEEP, centered=(True, False, True)).translate((0, -0.5 * bar, 0))
    body = body.union(eye).cut(cq.Workplane("XY").box(0.35 * rod_dia, 2.4 * rod_dia, 2.0 * DEEP, centered=(True, False, True)).translate((0, max(0.0, 0.6 * rod_dia), 0)))
    return body.cut(cq.Workplane("YZ").circle(0.25 * rod_dia).extrude(4.0 * rod_dia).translate((-2.0 * rod_dia, 3.0 * rod_dia - 0.5 * bar - 0.7 * rod_dia, 0)))


def rising(side, top, foot):
    """A pair that stands on its feet, with a notch where the next pair hangs."""
    body = beam(side * SIDE + 0.9 * rod_dia, top)
    for x in (-side * SIDE, side * SIDE):
        body = body.union(rod(x, top - 0.5 * bar, foot))
    for x in ((-SIDE * (side - 1), SIDE * (side - 1)) if side > 1 else (0.0,)):
        body = body.cut(notch(x, top + 1.0, top - bar - 1.0))
    return body


def outer_up():
    return rising(3, -STEP, -DROP - SEAT)


def inner_up():
    return rising(1, -2.0 * STEP, -(DROP - STEP) - SEAT)


def hung(x, top, low):
    return rod(x, top + 0.5, low).union(rod(x, top + HEAD, top, 1.6 * rod_dia))


def inner_down():
    top = -(DROP - STEP)
    body = beam(2.0 * SIDE + 0.9 * rod_dia, top)
    for x in (-2.0 * SIDE, 2.0 * SIDE):
        body = body.union(hung(x, -STEP, top - 0.5 * bar))
    for x in (-SIDE, SIDE):
        body = body.cut(notch(x, top + 1.0, top - SEAT))
    return body.cut(notch(0.0, top + 1.0, top - bar - 1.0))


def centre_rod():
    return hung(0.0, -2.0 * STEP, -length - 8.0 * rod_dia)


def jar():
    r = jar_dia / 2.0
    s = r - glass
    round_ = 0.25 * r
    body = turned([(0.0, -BASE), (r - round_, -BASE), (r - 0.3 * round_, -BASE + 0.3 * round_), (r, -BASE + round_), (r, TALL), (s, TALL), (s, round_), (s - 0.3 * round_, 0.3 * round_), (s - round_, 0.0), (0.0, 0.0)])
    line = tube(2.0 * r + 1.0, 2.0 * r - 0.6 * glass, 0.25 * glass, MERCURY - 0.125 * glass)
    return upright(body.cut(line))


def upright(shape):
    """From a part turned about z to one that stands along y with the jar's floor in its place."""
    return shape.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, FLOOR, 0))


def jar_stirrup():
    r = jar_dia / 2.0 + play
    x = r + 0.5 + rod_dia / 2.0
    low, high = -BASE - bar, TALL + 0.6 * bar
    plate = 2.0 * (x + 0.9 * rod_dia)
    body = disc(jar_dia + 0.12 * jar_dia + 3.0, bar + 0.25 * BASE, low).union(cq.Workplane("XY").box(plate, 2.0 * rod_dia, bar, centered=(True, True, False)).translate((0, 0, low)))
    body = body.cut(disc(2.0 * r, bar + BASE, -BASE))
    body = body.union(cq.Workplane("XY").box(plate, 2.0 * rod_dia, bar, centered=(True, True, False)).translate((0, 0, high)))
    body = body.union(disc(2.6 * rod_dia, 2.0 * bar, high))
    for s in (-1.0, 1.0):
        body = body.union(disc(rod_dia, high - low, low + 0.5 * bar, s * x, 0.0))
    return upright(body.cut(disc(rod_dia + 0.2, 1.6 * bar + 1.0, high + 0.4 * bar)))


MAKERS = {"outer_down": outer_down, "outer_up": outer_up, "inner_down": inner_down, "inner_up": inner_up, "centre_rod": centre_rod, "jar": jar, "jar_stirrup": jar_stirrup}
result = MAKERS.get(target_part, outer_down)()
