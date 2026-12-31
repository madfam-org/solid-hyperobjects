"""
Bracket clock case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The box of a table clock with a spring: glazed doors before and behind, a domed top with a handle
to carry it by, and four feet. Openings in the sides let the bell be heard.

Parts:
  - body: open before and behind, with a sill for the movement
  - front_door: lifts off its hinges
  - back_door: the key goes in here
  - door_glass: two alike
  - top: bell-shaped, hollow underneath
  - handle: swings on two pins
  - handle_post: two hold the handle on the top
  - foot: four, turned

Model frame: millimetres, +y up and +z toward the viewer, the middle of the dial at the origin
with its front in the plane z = 0

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write bracket-clock-case`.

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


target_part = str(PARAM(lambda: target_part, "body"))
dial_wide = float(PARAM(lambda: dial_wide, 130))
dial_high = float(PARAM(lambda: dial_high, 150))
front = float(PARAM(lambda: front, 18))
depth = float(PARAM(lambda: depth, 90))
board = float(PARAM(lambda: board, 6))
glass = float(PARAM(lambda: glass, 2))
top_high = float(PARAM(lambda: top_high, 44))
bar_dia = float(PARAM(lambda: bar_dia, 7))
foot_high = float(PARAM(lambda: foot_high, 14))
play = float(PARAM(lambda: play, 0.4))

# inline-parts: clock_wheels clock_bars clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
DW, DH = dial_wide / 2.0, dial_high / 2.0
SIDE = 2.6 * board                            # of wood round the opening
HW = DW + SIDE
LOW, HIGH = -DH - SIDE, DH + SIDE             # underside and top of the body
FACE, REAR = -front - board, depth + board    # its front and back faces
MIDDLE = (FACE + REAR) / 2.0
HALF = (REAR - FACE) / 2.0                    # half its depth
PIN = 0.6 * board                             # radius of the hinges
CROWN = HIGH + top_high                       # top of the top
NARROW = 0.42 * HW                            # half the width of its flat


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def hinges(half, face, sense, *more):
    """Knuckles beside a door, or the room behind them: `sense` is -1 at the front, 1 at the back."""
    out = None
    for z in (-DH + PIN, DH - 6.0 * PIN):
        one = half(HW - PIN, face + 0.6 * sense * PIN, PIN, z, *more)
        out = one if out is None else out.union(one)
    return out


def body():
    shell = slab((-HW, HW), (FACE, REAR), (LOW, HIGH)).union(moulding(HW, HALF, [(board, LOW), (board, LOW + 0.8 * board), (0.0, LOW + 1.8 * board), (0.0, LOW + 2.0 * board)]).translate((0, MIDDLE, 0)))
    shell = shell.cut(slab((-HW + board, HW - board), (FACE + board, REAR - board), (LOW + board, HIGH - board)))
    shell = shell.cut(slab((-DW, DW), (FACE - 1.0, REAR + 1.0), (-DH, DH)))
    window = slab((-HW - 1.0, HW + 1.0), (0.2 * depth, 0.75 * depth), (-0.55 * DH, 0.35 * DH))
    arch = cq.Workplane("YZ").circle(0.275 * depth).extrude(2.0 * HW + 2.0).translate((-HW - 1.0, 0.475 * depth, 0.35 * DH))
    shell = shell.cut(window).cut(arch)
    for face, sense in ((FACE, -1.0), (REAR, 1.0)):
        shell = shell.cut(hinges(hinge_seat, face, sense, play)).union(hinges(hinge_low, face, sense))
    return stand(shell)


def door(face, sense):
    """A frame that lies on the body's face, with its glass let in from the inner side."""
    edge = HW - 2.6 * PIN
    near, far = face + sense * 0.1, face + sense * (0.1 + board)
    y = (min(near, far), max(near, far))
    out = slab((-edge, edge), y, (-DH - 0.28 * SIDE, DH + 0.8 * SIDE))     # above the moulding at the foot.cut(slab((-DW, DW), (y[0] - 1.0, y[1] + 1.0), (-DH, DH)))
    rebate = sorted((near - sense, near + sense * (glass + play)))
    out = out.cut(slab((-DW - 0.4 * board, DW + 0.4 * board), tuple(rebate), (-DH - 0.4 * board, DH + 0.4 * board)))
    for z in (-DH + PIN, DH - 6.0 * PIN):
        flat_ = sorted((face + sense * 0.6 * PIN, face + sense * 1.4 * PIN))
        leaf = slab((edge - 0.5, HW - PIN), tuple(flat_), (z + 2.4 * PIN + play, z + 4.8 * PIN + play)).cut(disc(1.6 * PIN, 6.0 * PIN, z, HW - PIN, face + 0.6 * sense * PIN))
        out = out.union(leaf).union(hinge_high(HW - PIN, face + 0.6 * sense * PIN, PIN, z, play))
    knob = cq.Workplane("XZ").circle(0.5 * board).extrude(1.2 * board).translate((-edge + 0.55 * (edge - DW), 1.2 * board if sense > 0 else 0.0, 0)).translate((0, far - sense * 0.2, 0))
    return stand(out.union(knob))


def front_door():
    return door(FACE, -1.0)


def back_door():
    return door(REAR, 1.0)


def door_glass():
    """Drawn in the front door."""
    a, b, y = DW + 0.4 * board - play, DH + 0.4 * board - play, FACE - 0.1 - 0.5 * play
    return stand(slab((-a, a), (y - glass, y), (-b, b)))


def top():
    """A bell in section: a moulded edge, a hollow, a round shoulder."""
    out = HW - NARROW                                   # it draws in this far at the sides, and as far before and behind
    draw = min(out, 0.72 * HALF)
    way = [(board, 0.0), (board, 0.05), (0.4 * board, 0.12), (0.0, 0.14)]
    way += [(-0.62 * draw * (k / 6.0) ** 0.6, 0.14 + 0.46 * k / 6.0) for k in range(1, 7)]
    way += [(-0.62 * draw - 0.38 * draw * math.sin(math.radians(15.0 * k)), 0.6 + 0.4 * (1.0 - math.cos(math.radians(15.0 * k)))) for k in range(1, 6)]
    way += [(-draw, 1.0)]
    solid = moulding(HW, HALF, [(o, HIGH + top_high * h) for o, h in way]).translate((0, MIDDLE, 0))
    solid = solid.cut(slab((-HW + draw + board, HW - draw - board), (MIDDLE - HALF + draw + board, MIDDLE + HALF - draw - board), (HIGH - 1.0, CROWN - 1.6 * board)))
    for s in (-1.0, 1.0):
        solid = solid.cut(disc(bar_dia + play, 1.4 * board + 1.0, CROWN - 1.4 * board, s * 0.7 * NARROW, MIDDLE))
    return stand(solid)


ARCH = 0.7 * NARROW - 1.2 * bar_dia           # half the handle's width at its pins
AXLE = CROWN + 1.1 * bar_dia                  # height of the pins


def handle_post():
    """Drawn on the left."""
    x = -0.7 * NARROW
    body = disc(bar_dia, 1.2 * board + 1.0, CROWN - 1.2 * board, x, MIDDLE).union(disc(1.7 * bar_dia, 0.3 * bar_dia, CROWN, x, MIDDLE)).union(disc(1.2 * bar_dia, 1.7 * bar_dia, CROWN, x, MIDDLE))
    return stand(body.cut(cq.Workplane("YZ").circle(0.3 * bar_dia + play).extrude(2.0 * bar_dia).translate((x - 0.25 * bar_dia, MIDDLE, AXLE))))


def handle():
    """A flat bow, with a pin at each end that turns in its post."""
    r, high = bar_dia / 2.0, 0.55 * NARROW
    line = [(ARCH, 0.0), (0.98 * ARCH, 0.5 * high), (0.8 * ARCH, 0.85 * high), (0.45 * ARCH, high)]
    line = line + [(-x, y) for x, y in reversed(line)]
    body = None
    for a, b in zip(line, line[1:]):
        bar = capsule(a, b, bar_dia, 0.8 * bar_dia, -0.4 * bar_dia)
        body = bar if body is None else body.union(bar)
    body = body.rotate((0, 0, 0), (1, 0, 0), 90.0)
    for s in (-1.0, 1.0):
        pin = cq.Workplane("YZ").circle(0.3 * bar_dia).extrude(1.2 * bar_dia)
        body = body.union(pin.translate((ARCH if s > 0 else -ARCH - 1.2 * bar_dia, 0, 0)))
    return stand(body.translate((0, MIDDLE, AXLE)))


def foot():
    """Drawn at the front, on the left."""
    r = 0.9 * foot_high
    shape = [(0.0, 0.0), (0.45 * r, 0.0), (0.8 * r, 0.12 * foot_high), (r, 0.4 * foot_high), (0.85 * r, 0.68 * foot_high), (0.5 * r, 0.8 * foot_high), (0.7 * r, 0.9 * foot_high), (0.7 * r, foot_high), (0.0, foot_high)]
    return stand(turned(shape).translate((-HW + 0.8 * r, FACE + 0.8 * r, LOW - foot_high)))


MAKERS = {"body": body, "front_door": front_door, "back_door": back_door, "door_glass": door_glass, "top": top, "handle": handle, "handle_post": handle_post, "foot": foot}
result = MAKERS.get(target_part, body)()
