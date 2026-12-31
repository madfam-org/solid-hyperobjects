"""
Long clock case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The tall case of a pendulum clock in the pieces it comes apart into: a base, a trunk with its door
for the pendulum and the weights, a shelf for the movement, and a hood that slides off forward.
Its size follows from the dial and from the room the pendulum needs.

Parts:
  - base: a box with mouldings, open at the top
  - trunk: holds the shelf and widens under the hood
  - trunk_door: lifts off its hinges
  - seat_board: the movement stands here, with slots for the lines and the pendulum
  - hood: slides forward off the trunk
  - hood_door: a frame round the glass
  - hood_glass: slips into the frame from behind
  - finial: one in the middle or three along the front

Model frame: millimetres, +y up and +z toward the viewer, the middle of the dial at the origin
with its front in the plane z = 0; the wall is behind, toward -z

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write long-clock-case`.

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


target_part = str(PARAM(lambda: target_part, "base"))
dial_side = float(PARAM(lambda: dial_side, 130))
front = float(PARAM(lambda: front, 20))
trunk_wide = float(PARAM(lambda: trunk_wide, 124))
trunk_high = float(PARAM(lambda: trunk_high, 380))
base_wide = float(PARAM(lambda: base_wide, 164))
base_high = float(PARAM(lambda: base_high, 130))
depth = float(PARAM(lambda: depth, 80))
board = float(PARAM(lambda: board, 5))
glass = float(PARAM(lambda: glass, 2))
window = int(PARAM(lambda: window, 0))
play = float(PARAM(lambda: play, 0.4))

# inline-parts: clock_wheels clock_bars clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
D = dial_side / 2.0
SIDE = 0.24 * D                               # of wood round the dial's opening
HW = D + SIDE + board                         # half the hood's width
TW, BW = trunk_wide / 2.0, base_wide / 2.0
HOOD = -front - board                         # front face of the hood
MOUTH = -D - SIDE                             # where the hood stands on the trunk
ROOF = D + SIDE + 2.0 * board                 # the cornice clears the door
SHELF = -D - 0.3 * SIDE                       # top of the shelf
FOOT = MOUTH - trunk_high                     # where the trunk stands in the base
FLOOR = FOOT - base_high
FACE = HOOD + 0.35 * (HW - TW) + 1.0          # front face of the trunk
FLARE = HW - TW - 0.5 * board                 # how far the trunk widens under the hood
PIN = 0.7 * board                             # radius of the hinges
INNER = TW - 2.2 * board                      # half the trunk door's opening
SILL, HEAD = FOOT + 3.0 * board, MOUTH - 1.1 * FLARE - 3.0 * board     # its lower and upper edge


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def block(half, face, z):
    return slab((-half, half), (face, depth), z)


def wrapped(half, face, profile):
    """A moulded block against the wall, whose plain faces lie at `half` and `face`."""
    middle = (face + depth) / 2.0
    return moulding(half, depth - middle, profile, True).translate((0, middle, 0))


def frame(half_x, low, high, y, thick, rail):
    return slab((-half_x, half_x), (y, y + thick), (low, high)).cut(slab((-half_x + rail, half_x - rail), (y - 1.0, y + thick + 1.0), (low + rail, high - rail)))


def base():
    skirt = 1.2 * board
    body = block(BW, FACE - (BW - TW) * 0.6, (FLOOR, FOOT))
    face = FACE - (BW - TW) * 0.6
    body = body.union(wrapped(BW, face, [(skirt, FLOOR), (skirt, FLOOR + 0.18 * base_high), (0.0, FLOOR + 0.18 * base_high + skirt), (0.0, FLOOR + 0.18 * base_high + skirt + 1.0)]))
    body = body.union(wrapped(BW, face, [(0.0, FOOT - 3.0 * board), (0.7 * board, FOOT - 2.2 * board), (0.7 * board, FOOT - board), (-(BW - TW) * 0.6 + 1.2 * board, FOOT)]))
    body = body.cut(slab((-BW + board, BW - board), (face + board, depth - board), (FLOOR + board, FOOT - 3.0 * board)))
    return stand(body.cut(slab((-TW - play, TW + play), (FACE - play, depth + 1.0), (FOOT - 2.0 * board, FOOT + 1.0))).cut(slab((-TW + board, TW - board), (FACE + board, depth - board), (FOOT - 4.0 * board, FOOT))))


def trunk():
    low = FOOT - 2.0 * board
    body = block(TW, FACE, (low, MOUTH))
    body = body.union(wrapped(TW, FACE, [(0.0, MOUTH - 1.1 * FLARE - board), (0.3 * FLARE, MOUTH - 0.9 * FLARE), (0.42 * FLARE, MOUTH - 0.5 * FLARE), (FLARE, MOUTH - board), (FLARE, MOUTH)])
                      .intersect(slab((-2.0 * HW, 2.0 * HW), (HOOD, depth), (low, MOUTH))))
    for s in (-1.0, 1.0):                              # the cheeks that carry the shelf
        body = body.union(slab(sorted((s * TW, s * (TW - board))), (FACE + 0.3 * board, depth), (MOUTH - 1.0, SHELF - board)))
    body = body.cut(slab((-TW + board, TW - board), (FACE + board, depth - board), (low - 1.0, SHELF + 1.0)))
    body = body.cut(slab((-INNER, INNER), (HOOD - 2.0 * HW, FACE + 2.0 * board), (SILL, HEAD)))
    for z in (SILL + 2.0 * PIN, HEAD - 8.0 * PIN):
        body = body.cut(hinge_seat(TW - PIN, FACE - 0.6 * PIN, PIN, z, play)).union(hinge_low(TW - PIN, FACE - 0.6 * PIN, PIN, z))
    return stand(body)


def trunk_door():
    lap = 0.7 * board
    edge = TW - 2.0 * PIN - 0.6 * PIN
    y = FACE - board - 0.1
    body = slab((-INNER - lap, edge), (y, y + board), (SILL - lap, HEAD + lap))
    if window:
        body = body.cut(slab((-INNER + 2.0 * board, edge - 3.0 * board), (y - 1.0, y + board + 1.0), (SILL + 2.4 * board, HEAD - 2.4 * board)))
    body = body.union(cq.Workplane("XZ").circle(0.6 * board).extrude(1.4 * board).translate((-INNER + 0.6 * board, y + 0.2, (SILL + HEAD) / 2.0)))
    for z in (SILL + 2.0 * PIN, HEAD - 8.0 * PIN):
        body = body.cut(slab((edge - 1.6 * PIN, edge + 1.0), (y - 1.0, y + board + 1.0), (z - 0.5, z + 2.4 * PIN + play)))
        leaf = slab((edge - 1.7 * PIN, TW - PIN), (FACE - 1.4 * PIN, FACE - 0.6 * PIN), (z + 2.4 * PIN + play, z + 4.8 * PIN + play)).cut(disc(1.6 * PIN, 6.0 * PIN, z, TW - PIN, FACE - 0.6 * PIN))
        body = body.union(leaf).union(hinge_high(TW - PIN, FACE - 0.6 * PIN, PIN, z, play))
    return stand(body)


def seat_board():
    y0, y1 = 0.12 * depth, depth - board - play
    body = slab((-TW, TW), (y0, y1), (SHELF - board, SHELF))
    for x in (-0.42 * TW, 0.42 * TW):                   # for the lines
        body = body.cut(slab((x - 0.14 * TW, x + 0.14 * TW), (0.3 * depth, 0.62 * depth), (SHELF - board - 1.0, SHELF + 1.0)))
    return stand(body.cut(slab((-0.2 * TW, 0.2 * TW), (0.72 * depth, depth), (SHELF - board - 1.0, SHELF + 1.0))))


def hood():
    body = block(HW, HOOD, (MOUTH, ROOF))
    crown = 1.6 * board
    body = body.union(wrapped(HW, HOOD, [(0.0, ROOF - 1.6 * crown), (0.35 * crown, ROOF - 1.2 * crown), (0.35 * crown, ROOF - 0.7 * crown), (crown, ROOF), (crown, ROOF + 0.5 * board)]))
    body = body.union(wrapped(HW, HOOD, [(0.2 * crown, ROOF + 0.5 * board - 0.5), (0.2 * crown, ROOF + 0.8 * board), (-0.18 * HW, ROOF + 0.13 * HW), (-0.3 * HW, ROOF + 0.32 * HW), (-0.3 * HW, ROOF + 0.32 * HW + board)]))
    body = body.cut(slab((-HW + board, HW - board), (HOOD + board, depth + 1.0), (MOUTH - 1.0, ROOF - board)))
    body = body.cut(slab((-D, D), (HOOD - 1.0, HOOD + 2.0 * board), (-D, D)))
    body = body.cut(slab((-HW - 1.0, HW + 1.0), (0.1 * depth, 0.7 * depth), (-0.62 * D, 0.62 * D)))
    top = ROOF + 0.32 * HW + board
    middle = (HOOD + depth) / 2.0
    body = body.cut(disc(1.2 * board, 2.0 * board, top - 1.5 * board, 0.0, HOOD + 0.3 * HW + 0.24 * (depth - HOOD)))
    for z in (-D + PIN, D - 6.0 * PIN):
        body = body.cut(hinge_seat(HW - PIN, HOOD - 0.6 * PIN, PIN, z, play)).union(hinge_low(HW - PIN, HOOD - 0.6 * PIN, PIN, z))
    return stand(body)


def door_edge():
    """Half the hood door's width: it leaves room for the hinges on both sides."""
    return HW - 2.6 * PIN


def hood_door():
    half, rail = door_edge(), door_edge() - D + 0.6 * board
    y = HOOD - board - 0.1
    body = frame(half, -half, half, y, board, rail)
    body = body.cut(slab((-D - 0.4 * board, D + 0.4 * board), (y + board - glass - play, y + board + 1.0), (-D - 0.4 * board, D + 0.4 * board)))
    for z in (-D + PIN, D - 6.0 * PIN):
        leaf = slab((half - 0.5, HW - PIN), (HOOD - 1.4 * PIN, HOOD - 0.6 * PIN), (z + 2.4 * PIN + play, z + 4.8 * PIN + play)).cut(disc(1.6 * PIN, 6.0 * PIN, z, HW - PIN, HOOD - 0.6 * PIN))
        body = body.union(leaf).union(hinge_high(HW - PIN, HOOD - 0.6 * PIN, PIN, z, play))
    return stand(body)


def hood_glass():
    a = D + 0.4 * board - play
    y = HOOD - 0.1 - glass
    return stand(slab((-a, a), (y - 0.5 * play, y - 0.5 * play + glass), (-a, a)))


def finial():
    """Drawn on the middle of the hood."""
    r, z = 1.7 * board, ROOF + 0.32 * HW + board
    shape = [(0.0, -1.2 * board), (0.55 * board, -1.2 * board), (0.55 * board, 0.0), (0.8 * r, 0.0), (0.8 * r, 0.35 * r), (0.35 * r, 0.7 * r)]
    shape += [(r * math.cos(math.radians(a)), 1.75 * r + r * math.sin(math.radians(a))) for a in range(-65, 76, 14)]
    shape += [(0.12 * r, 3.0 * r), (0.12 * r, 3.9 * r), (0.0, 3.9 * r)]
    return stand(turned(shape).translate((0, HOOD + 0.3 * HW + 0.24 * (depth - HOOD), z)))


MAKERS = {"base": base, "trunk": trunk, "trunk_door": trunk_door, "seat_board": seat_board, "hood": hood, "hood_door": hood_door, "hood_glass": hood_glass, "finial": finial}
result = MAKERS.get(target_part, base)()
