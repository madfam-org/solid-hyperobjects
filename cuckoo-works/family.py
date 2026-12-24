"""
Cuckoo Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

How a clock says cuckoo. A wheel with pins on both faces lifts two bellows, one a little after the
other; each lid falls by its own weight and blows into its own whistle, and the second whistle is
cut a third lower than the first. An arm swings the bird out of its little door and back.

Parts:
  - high_pipe: sings first; the board on top is the floor of its bellows
  - low_pipe: longer, so it sings lower
  - bellows_lid: lifted at its nose, it falls by its weight
  - bellows_skin: thin and folded, between lid and floor
  - call_wheel: the back pins let go a little after the front ones
  - call_lever: one for each face of the wheel
  - push_rod: carries the lift up to a lid
  - cuckoo_bird: stands on a peg
  - bird_arm: swings a quarter turn
  - bird_door: opened from inside
  - door_frame: carries the pegs of door and arm

Model frame: millimetres, the call wheel's axis along z at the origin, y upward, the pipes hanging
down to the right. The bellows of the first note is in front, the other behind. Lid and skin are
drawn open, lever and rod at rest. The bird stands to the left behind its closed door, which faces
+z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write cuckoo-works`.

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


target_part = str(PARAM(lambda: target_part, "high_pipe"))
high_note = float(PARAM(lambda: high_note, 700))
third = int(PARAM(lambda: third, 4))
bore = float(PARAM(lambda: bore, 16))
wall = float(PARAM(lambda: wall, 2.4))
wheel_dia = float(PARAM(lambda: wheel_dia, 56))
pins = int(PARAM(lambda: pins, 4))
bird = float(PARAM(lambda: bird, 36))
thickness = float(PARAM(lambda: thickness, 3))
post_dia = float(PARAM(lambda: post_dia, 3))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels

C = wheel_dia / 2.0
T = thickness
HOLE = post_dia + play
CIRCLE = 0.75 * C                             # of the pins
PEG = 0.06 * C
ARM = 0.13 * C
LEVER = (2.9 * C, 0.0)                        # the levers' post
TAIL = 0.68 * C                               # the ends of their tails
ROD_X = 1.3 * C
ROD = max(1.6, 0.07 * C)                      # diameter of the push rods
WIDE = bore + 4.0 * wall + 4.0                # of a bellows
SIDE = WIDE / 2.0 + 1.5                       # the front bellows lies this far before the wheel, the other behind it
LONG = 3.3 * C
HINGE = (ROD_X + LONG, 0.9 * C)               # the floor's upper edge, where the lids are hinged
BOARD = 1.2 * wall
LOW_LID = 1.2                                 # the folded skin keeps this much room at the hinge
REST = 3.0                                    # the lid's slope when it has fallen
LIFT = math.sqrt(CIRCLE * CIRCLE - TAIL * TAIL) + PEG + ARM / 2.0        # how far a pin raises a tail
OPEN = REST + math.degrees(math.atan2(LIFT * (LEVER[0] - ROD_X) / (LEVER[0] - TAIL), LONG))


def slab(x0, y0, x1, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def upright(diameter, y0, y1, x, z):
    """A round bar along y."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(-(y1 - y0)).translate((x, y0, z))


def pipe_length(note):
    """A closed pipe holds a quarter of the wave; the mouth takes a little of it."""
    return 343000.0 / (4.0 * note) - 0.8 * bore


def pipe(note, z):
    """From the top: the floor of the bellows, a block with a slit beside it, the mouth, and the closed column of air."""
    outer = bore + 2.0 * wall
    x0, x1, top = HINGE[0] - outer, HINGE[0], HINGE[1]
    block, mouth, slit = 0.9 * bore, 0.34 * bore, max(0.8, 0.07 * bore)
    deep = pipe_length(note)
    body = slab(x0, top - BOARD - block - deep - wall, x1, top, z - outer / 2.0, z + outer / 2.0)
    body = body.union(slab(ROD_X + ROD / 2.0 + 0.12 * C, top - BOARD, x1, top, z - WIDE / 2.0, z + WIDE / 2.0))
    under = top - BOARD - block
    body = body.cut(slab(x0 + wall, under - deep, x1 - wall, under, z - bore / 2.0, z + bore / 2.0))
    body = body.cut(slab(x0 + wall, under - 1.0, x0 + wall + slit, top + 1.0, z - bore / 2.0, z + bore / 2.0))
    lip = [(x0 - 1.0, under), (x0 + wall + 0.5, under), (x0 + wall + 0.5, under - mouth), (x0 + 0.75 * wall, under - mouth), (x0 - 1.0, under - mouth - 1.6 * wall - 1.0)]
    body = body.cut(flat(lip, bore, z - bore / 2.0))
    valve = cq.Workplane("XZ").circle(0.16 * bore + 1.0).extrude(-(BOARD + 2.0)).translate((ROD_X + 0.45 * LONG, top - BOARD - 1.0, z))
    return body.cut(valve)


def high_pipe():
    return pipe(high_note, SIDE)


def low_pipe():
    return pipe(high_note * 2.0 ** (-third / 12.0), -SIDE)


def turn_lid(body, degrees):
    y = HINGE[1] + LOW_LID
    return body.rotate((HINGE[0], y, 0), (HINGE[0], y, 1), -degrees)


def bellows_lid():
    """The front one, drawn open. Its nose reaches over the push rod."""
    y = HINGE[1] + LOW_LID
    body = slab(ROD_X + 0.15 * C, y, HINGE[0], y + BOARD, SIDE - WIDE / 2.0, SIDE + WIDE / 2.0)
    body = body.union(slab(ROD_X - 0.2 * C, y, ROD_X + 0.2 * C, y + BOARD, SIDE - 0.3 * WIDE, SIDE + 0.3 * WIDE))
    pocket = slab(ROD_X + 0.3 * C, y, ROD_X + 1.1 * C, y + 3.0 * BOARD, SIDE - 0.3 * WIDE, SIDE + 0.3 * WIDE).cut(slab(ROD_X + 0.3 * C + wall, y + BOARD, ROD_X + 1.1 * C - wall, y + 4.0 * BOARD, SIDE - 0.3 * WIDE + wall, SIDE + 0.3 * WIDE - wall))
    return turn_lid(body.union(pocket), OPEN)


def bellows_skin():
    """A wedge with one fold in front, open to the floor and to the lid."""
    thin = max(0.5, 0.2 * wall)
    left, right = ROD_X + 0.3 * C, HINGE[0] - 1.0
    low = HINGE[1] + 0.05
    under = lambda x: HINGE[1] + LOW_LID + (HINGE[0] - x) * math.tan(math.radians(OPEN)) - 0.05
    fold = 0.45 * (under(left) - low)
    outer = [(right, low), (left, low), (left + fold, (low + under(left)) / 2.0), (left, under(left)), (right, under(right))]
    inner = [(right - thin, low - 1.0), (left + thin, low - 1.0), (left + thin, low), (left + fold + 1.4 * thin, (low + under(left)) / 2.0), (left + thin, under(left)), (left + thin, under(left) + 1.0), (right - thin, under(right) + 1.0)]
    return flat(outer, WIDE - 1.0, SIDE - WIDE / 2.0 + 0.5).cut(flat(inner, WIDE - 1.0 - 2.0 * thin, SIDE - WIDE / 2.0 + 0.5 + thin))


LATE = 0.28                                   # the back pins follow by this part of a step
TAKE = -math.degrees(math.asin((PEG + ARM / 2.0) / CIRCLE))                   # where a pin meets a tail
LET_GO = math.degrees(math.acos((TAIL - 0.5 * PEG) / CIRCLE)) + 6.0
START = TAKE - 0.5 * (360.0 / pins * (1.0 - LATE) - LET_GO + TAKE)


def call_wheel():
    """It stands in the rest between two calls."""
    body = disc(2.0 * (CIRCLE + 0.14 * C), T, -T / 2.0).cut(crossings(0.24 * C, 0.6 * C, 4, 0.13 * C, T + 2.0, -T / 2.0 - 1.0))
    long = SIDE + T / 2.0 + 0.4
    for k in range(pins):
        for low, late in ((0.0, 0.0), (-long, -LATE)):
            x, y = polar(CIRCLE, START + 360.0 * (k + late) / pins)
            body = body.union(disc(2.0 * PEG, long, low, x, y))
    return drill(body, HOLE)


def call_lever():
    """The front one, at rest: its tail among the pins, a flat under the push rod."""
    z = SIDE - T / 2.0
    body = capsule((TAIL + ARM / 2.0, 0.0), LEVER, ARM, T, z).union(disc(2.4 * post_dia + 1.0, T, z, *LEVER))
    foot = 0.12 * C
    body = body.union(slab(ROD_X - foot, -ARM / 2.0, ROD_X + foot, ARM / 2.0 + 0.04 * C, z, z + T)).union(slab(TAIL, -ARM / 2.0, TAIL + ARM, 0.2 * ARM, z, z + T))
    return drill(body, HOLE, *LEVER)


def push_rod():
    """Between the front lever and the nose of its lid."""
    low = ARM / 2.0 + 0.04 * C + 0.05
    high = HINGE[1] + LOW_LID + LONG * math.tan(math.radians(REST)) - 0.05 - 0.5 * ROD * math.tan(math.radians(REST))
    return upright(ROD, low, high, ROD_X, SIDE)


Q = bird * 1.0
HALF = 0.17 * Q                               # the bird's half width
AT = 0.42 * Q                                 # from the arm's axis to the bird's peg
INSIDE = (-C - 1.5 * Q, -HALF - 0.05 * Q)     # the arm's axis: x and z
FRONT = max(2.0, 0.07 * Q)                    # thickness of the frame
SWING = (INSIDE[0] - HALF - 0.1 * Q - post_dia / 2.0, FRONT + 0.4 + post_dia / 2.0 + 0.05 * Q)       # the door's axis: x and z
TUBE = post_dia + play + 0.1 * Q              # outside of the tubes on the pegs


def cuckoo_bird():
    """It looks along +x, behind the door; the arm brings it round to +z."""
    outline = [(0.02, 0.0), (0.075, 0.04), (0.125, 0.12), (0.16, 0.24), (0.17, 0.36), (0.155, 0.46), (0.12, 0.54), (0.06, 0.6), (0.02, 0.615)]
    body = turned([(0.0, 0.0)] + [(r * Q, z * Q) for r, z in outline] + [(0.0, 0.615 * Q)])
    head = [(0.02, 0.0), (0.075, 0.025), (0.11, 0.08), (0.115, 0.125), (0.1, 0.18), (0.055, 0.225), (0.035, 0.235), (0.008, 0.345)]
    face = turned([(0.0, 0.0)] + [(r * Q, z * Q) for r, z in head] + [(0.0, 0.345 * Q)])
    body = body.rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0.1 * Q, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 18.0)
    body = body.union(face.rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0.44 * Q, 0.29 * Q, -0.03 * Q)))
    tail = cq.Workplane("XY").box(0.34 * Q, 0.045 * Q, 0.17 * Q).rotate((0, 0, 0), (0, 0, 1), 18.0).translate((0.02 * Q, 0.005 * Q, 0))
    body = body.union(tail).union(upright(0.09 * Q, -0.36 * Q - T, 0.05 * Q, AT, 0.0))
    return body.translate((INSIDE[0], 0.36 * Q, INSIDE[1]))


def bird_arm():
    body = cq.Workplane("XZ").circle(TUBE / 2.0).extrude(-(T + 0.12 * Q)).translate((0, -T, 0)).union(slab(0.0, -T, AT, 0.0, -0.09 * Q, 0.09 * Q)).union(upright(0.18 * Q, -T, 0.0, AT, 0.0))
    body = body.cut(upright(HOLE, -T - 1.0, Q, 0.0, 0.0)).cut(upright(0.09 * Q + play, -T - 1.0, 1.0, AT, 0.0))
    return body.translate((INSIDE[0], 0, INSIDE[1]))


BOTTOM, TOP = -T - 0.06 * Q, 0.92 * Q         # of the opening
RIGHT = INSIDE[0] + 0.86 * Q                  # and its right side
LEFT = INSIDE[0] - HALF - 0.04 * Q


def bird_door():
    x, z = SWING
    body = slab(x, BOTTOM - 0.03 * Q, RIGHT + 0.03 * Q, TOP + 0.03 * Q, FRONT + 0.4, FRONT + 0.4 + 0.08 * Q)
    body = body.union(upright(TUBE, BOTTOM - 0.03 * Q, TOP + 0.03 * Q, x, z)).union(upright(0.0 + 0.1 * Q, 0.36 * Q, 0.46 * Q, RIGHT - 0.1 * Q, FRONT + 0.4 + 0.11 * Q))
    return body.cut(upright(HOLE, BOTTOM - Q, TOP + Q, x, z))


def door_frame():
    edge = 0.12 * Q
    x, z = SWING
    left = x - TUBE / 2.0 - 0.04 * Q
    body = slab(left, BOTTOM - 2.0 * edge, RIGHT + edge, TOP + edge, 0.0, FRONT).cut(slab(LEFT, BOTTOM, RIGHT, TOP, -1.0, FRONT + 1.0))
    low = BOTTOM - 0.03 * Q - 0.3
    body = body.union(slab(left, low - T, x + TUBE / 2.0, low, 0.0, z + TUBE / 2.0)).union(upright(post_dia, low - 0.5 * T, low + 0.3 * Q, x, z))
    px, pz = INSIDE
    under = -T - 0.3
    body = body.union(slab(px - 0.09 * Q, BOTTOM - T, px + 0.09 * Q, BOTTOM, pz - 0.09 * Q, 0.5 * FRONT)).union(upright(0.17 * Q, BOTTOM - 0.5 * T, under, px, pz)).union(upright(post_dia, BOTTOM - 0.5 * T, 0.1 * Q, px, pz))
    return body


MAKERS = {"high_pipe": high_pipe, "low_pipe": low_pipe, "bellows_lid": bellows_lid, "bellows_skin": bellows_skin, "call_wheel": call_wheel, "call_lever": call_lever, "push_rod": push_rod, "cuckoo_bird": cuckoo_bird, "bird_arm": bird_arm, "bird_door": bird_door, "door_frame": door_frame}
result = MAKERS.get(target_part, high_pipe)()
