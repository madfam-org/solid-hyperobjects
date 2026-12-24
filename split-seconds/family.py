"""
Split-Seconds Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A second stopwatch hand that can be stopped while the first one runs on, and then catches it up in
one jump. Pincers seize its wheel by the edge. When they let go, a small roller slides down the
side of a heart-shaped piece on the first hand's axis and brings the two hands together.

Parts:
  - split_wheel: carries the second hand; its thick rim is what the pincers hold
  - heart_piece: turns with the first hand; a hollow in its foot holds the roller
  - roller_lever: rides on the split wheel; its thin tail is its own spring
  - left_clamp: lower arm: its tail stands at the right of the switch
  - right_clamp: upper arm, the other way round

Model frame: millimetres, +z toward the viewer, the two hands' axis at the origin and the lower
face of the split wheel on z = 0. Drawn with the hands together and the pincers closed. The
pincers turn on one post below, and the switch stands below that.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write split-seconds`.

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


target_part = str(PARAM(lambda: target_part, "split_wheel"))
wheel_dia = float(PARAM(lambda: wheel_dia, 90))
ridges = int(PARAM(lambda: ridges, 120))
roller = float(PARAM(lambda: roller, 5))
spring = float(PARAM(lambda: spring, 1))
thickness = float(PARAM(lambda: thickness, 3))
gap = float(PARAM(lambda: gap, 0.6))
post_dia = float(PARAM(lambda: post_dia, 3))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels

R = wheel_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
ARM = 0.1 * R
HOLE = post_dia + play
CROSS = (0.0, -1.3 * R)                       # the pincers' post
SWITCH = (0.0, -2.05 * R)
RC = 0.4 * R                                  # the columns, as in chronograph-works
ON = RC + 0.5 * play
OPEN = 6.5                                    # degrees from closed to open
PAD = 0.07 * R
LOW, PULL = 0.11 * R, 0.071 * R               # the heart: its foot, and the leverage on its side
HOLLOW = 0.16 * roller
RIDE = LOW + roller / 2.0 - HOLLOW            # the roller's middle, seen from the axis
PIVOT = (0.55 * R, RIDE + 0.12 * R)
STOP = (0.2 * R, 0.72 * R)                    # the peg that the spring leans on
TOP = 2.0 * LEVEL                             # level of the heart


def swing(point, about, degrees):
    a = math.radians(degrees)
    x, y = point[0] - about[0], point[1] - about[1]
    return (about[0] + x * math.cos(a) - y * math.sin(a), about[1] + x * math.sin(a) + y * math.cos(a))


def solve(enough, top):
    """The smallest angle up to `top` for which `enough` holds."""
    low, high = 0.0, top
    for _ in range(40):
        middle = (low + high) / 2.0
        low, high = (low, middle) if enough(middle) else (middle, high)
    return high


def rod(points, z, width):
    out = None
    for a, b in zip(points, points[1:]):
        piece = capsule(a, b, width, T, z)
        out = piece if out is None else out.union(piece)
    return out


def split_wheel():
    """One thick wheel for both pincers, with two pegs for the roller lever."""
    deep = 0.35 * math.pi * wheel_dia / ridges
    body = flat(star_outline(ridges, R, R - deep), LEVEL + T, 0.0)
    body = body.cut(crossings(0.34 * R, 0.84 * R, 3, 0.3 * R, LEVEL + T + 2.0, -1.0).rotate((0, 0, 0), (0, 0, 1), 30.0))
    for x, y in (PIVOT, STOP):
        body = body.union(disc(2.4 * post_dia, LEVEL + T, 0.0, x, y)).union(capsule((x, y), (0.9 * R * x / math.hypot(x, y), 0.9 * R * y / math.hypot(x, y)), 1.6 * post_dia, LEVEL + T, 0.0))
        body = body.union(disc(post_dia, TOP + T - 0.5 * T, 0.5 * T, x, y))
    return drill(body, HOLE)


def heart_piece():
    """Its foot looks to +y; the edge is the involute of a circle."""
    end = solve(lambda d: math.radians(d) + math.atan2(PULL, LOW + PULL * math.radians(d)) >= math.pi, 180.0)
    half = []
    for i in range(33):
        d = end * i / 32.0
        a, h = math.radians(d), LOW + PULL * math.radians(d)
        half.append((h * math.sin(a) + PULL * math.cos(a), h * math.cos(a) - PULL * math.sin(a)))
    half[-1] = (0.0, half[-1][1])
    body = flat(half + [(-x, y) for x, y in reversed(half[:-1])], T, TOP)
    return drill(body.cut(disc(roller, T + 2.0, TOP - 1.0, 0.0, RIDE)), post_dia)


def roller_lever():
    """Drawn with the roller home. The roller is a pin in one piece with the arm."""
    body = disc(roller, T, TOP, 0.0, RIDE + 0.04).union(rod([(0.0, RIDE + 0.04), (0.2 * R, RIDE + 0.24 * R), PIVOT], TOP, 0.06 * R)).union(disc(2.2 * post_dia, T, TOP, *PIVOT))
    reach = math.hypot(PIVOT[0] - STOP[0], PIVOT[1] - STOP[1])
    along = ((STOP[0] - PIVOT[0]) / reach, (STOP[1] - PIVOT[1]) / reach)
    aside = ((post_dia + spring) / 2.0 + 0.06) * (1.0 + 0.9 * post_dia / reach)
    tip = (STOP[0] + 0.8 * post_dia * along[0] - aside * along[1], STOP[1] + 0.8 * post_dia * along[1] + aside * along[0])
    return drill(body.union(capsule(PIVOT, tip, spring, T, TOP)), HOLE, *PIVOT)


def pincer(z):
    """Its pad at the left and its tail at the right of the switch, drawn closed."""
    tip = swing((SWITCH[0] + ON, SWITCH[1]), CROSS, -OPEN)
    a = math.radians(-OPEN)
    out, side = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    place = lambda far, wide: (tip[0] + far * R * out[0] + wide * R * side[0], tip[1] + far * R * out[1] + wide * R * side[1])
    pad = (-(R + PAD + 0.05), 0.0)
    body = rod([pad, (-1.1 * R, -0.74 * R), CROSS, place(0.3, 0.12), place(0.27, 0.0)], z, ARM).union(disc(2.0 * PAD, T, z, *pad)).union(disc(2.0 * ARM, T, z, *CROSS))
    beak = flat([place(0.0, -0.025), place(0.18, -0.075), place(0.3, -0.075), place(0.3, 0.075), place(0.18, 0.075), place(0.0, 0.025)], T, z)
    return drill(body.union(beak), HOLE, *CROSS)


def left_clamp():
    return pincer(0.0)


def right_clamp():
    return pincer(0.0).mirror("YZ").translate((0, 0, LEVEL))


MAKERS = {"split_wheel": split_wheel, "heart_piece": heart_piece, "roller_lever": roller_lever, "left_clamp": left_clamp, "right_clamp": right_clamp}
result = MAKERS.get(target_part, split_wheel)()
