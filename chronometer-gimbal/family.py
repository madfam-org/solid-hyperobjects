"""
Chronometer gimbal — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The bowl, ring and box that keep a ship's clock level while the ship rolls. The bowl swings on one
axis inside the ring and the ring on another inside the box, so together they follow every tilt.
There is room all round for the bowl to turn right over, which is how it is wound from below.

Parts:
  - bowl: holds the movement; heavy at the bottom, with a hole for the key
  - gimbal_ring: between bowl and box, with its two axes at right angles
  - bowl_pin: two hold the bowl in the ring
  - ring_pin: two hold the ring in the box
  - box: with a post in one corner for the stay
  - box_lid: hollow, so that the bowl may tilt under it
  - stay: swings in to grip the ring for carrying

Model frame: millimetres, +z toward the viewer, both axes in the plane z = 0 and crossing at the
origin: the bowl turns about x, the ring about y

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write chronometer-gimbal`.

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


target_part = str(PARAM(lambda: target_part, "bowl"))
bore = float(PARAM(lambda: bore, 84))
depth = float(PARAM(lambda: depth, 44))
wall = float(PARAM(lambda: wall, 2.4))
ballast = float(PARAM(lambda: ballast, 8))
hang = float(PARAM(lambda: hang, 32))
ring_width = float(PARAM(lambda: ring_width, 5))
ring_height = float(PARAM(lambda: ring_height, 10))
pin_dia = float(PARAM(lambda: pin_dia, 4))
box_wall = float(PARAM(lambda: box_wall, 6))
gap = float(PARAM(lambda: gap, 1.5))
play = float(PARAM(lambda: play, 0.25))

# inline-parts: clock_wheels

BR = bore / 2.0 + wall                        # the bowl's outer radius
TALL = depth + ballast
DOWN = hang
UP = TALL - DOWN
REACH = math.hypot(BR, max(UP, DOWN))         # the farthest point of the turning bowl
RING_IN = REACH + gap
RING_OUT = RING_IN + ring_width
SWEEP = math.hypot(RING_OUT, ring_height / 2.0)   # and of the turning ring
HALF = SWEEP + gap                            # half the box's inside
BOSS = pin_dia + 4.0
SEAM = ring_height / 2.0 + 2.0                # where box and lid meet
LIP = 0.45 * box_wall


def across(diameter, start, end, axis="YZ"):
    """A bar along x (or, with "XZ", along y) from `start` to `end`."""
    low, high = min(start, end), max(start, end)
    bar = cq.Workplane("YZ").circle(diameter / 2.0).extrude(high - low).translate((low, 0, 0))
    return bar if axis == "YZ" else bar.rotate((0, 0, 0), (0, 0, 1), 90.0)


def block(half, low, high, corner):
    return cq.Workplane("XY").rect(2.0 * half, 2.0 * half).extrude(high - low).edges("|Z").fillet(corner).translate((0, 0, low))


GRIP = min(0.4 * wall + 0.8 * pin_dia + 2.0, RING_IN - gap - BR - 0.5)   # length of the pin inside the bowl's boss


def bowl():
    body = disc(2.0 * BR, TALL, -DOWN)
    for s in (-1.0, 1.0):
        body = body.union(across(BOSS, s * (BR - 0.5 * wall), s * (RING_IN - gap)))
    body = body.cut(disc(bore, depth + 1.0, UP - depth))
    for s in (-1.0, 1.0):
        body = body.cut(across(pin_dia + play, s * (RING_IN - gap - GRIP), s * RING_IN))
    return drill(body, 0.09 * bore, 0.0, -0.28 * bore)


def gimbal_ring():
    body = tube(2.0 * RING_OUT, 2.0 * RING_IN, ring_height, -ring_height / 2.0)
    for s in (-1.0, 1.0):
        body = body.cut(across(pin_dia, s * (RING_IN - 1.0), s * (RING_OUT + 1.0)))
        body = body.cut(across(pin_dia + play, s * (RING_IN - 1.0), s * (RING_OUT + 1.0), "XZ"))
    return body


HEAD = 0.5 * pin_dia


def bowl_pin():
    """No head: it ends flush with the ring, so that the ring can turn in the box."""
    return across(pin_dia, RING_OUT - ring_width - gap - GRIP + 0.3, RING_OUT)


def ring_pin():
    end = HALF + box_wall
    return across(pin_dia, RING_IN + 0.4, end, "XZ").union(across(1.8 * pin_dia, end, end + HEAD, "XZ"))


CORNER = 0.08 * HALF
POST = HALF - 0.55 * (HALF * math.sqrt(2.0) - SWEEP) / math.sqrt(2.0)     # x and y of the post in the corner
POST_R = 0.2 * (HALF * math.sqrt(2.0) - SWEEP)
ARM = 1.1 * POST_R                            # half the stay's width
LEVEL = ring_height / 2.0 + play              # half the fork's opening


def box():
    floor = -HALF
    body = block(HALF + box_wall, floor - box_wall, SEAM, CORNER + box_wall).cut(block(HALF, floor, SEAM + 1.0, CORNER))
    for s in (-1.0, 1.0):
        body = body.union(across(BOSS, s * (RING_OUT + gap), s * (HALF + 0.5 * box_wall), "XZ"))
    body = body.cut(block(HALF + LIP, SEAM - 0.5 * box_wall, SEAM + 1.0, CORNER + LIP))
    body = body.union(disc(2.0 * POST_R, -LEVEL - 0.35 * ring_height - play - floor + 0.5, floor - 0.5, POST, POST))
    body = body.union(disc(1.0 * POST_R, 2.0 * LEVEL + 0.7 * ring_height, -LEVEL - 0.35 * ring_height - play - 0.5, POST, POST))
    for s in (-1.0, 1.0):
        body = body.cut(across(pin_dia, s * RING_OUT, s * (HALF + box_wall + 1.0), "XZ"))
    return body


def box_lid():
    top = HALF
    body = block(HALF + box_wall, SEAM, top + box_wall, CORNER + box_wall)
    body = body.union(block(HALF + LIP - play, SEAM - 0.5 * box_wall + play, SEAM + 1.0, CORNER + LIP - play))
    return body.cut(block(HALF, SEAM - box_wall, top, CORNER))


def stay():
    """Drawn gripping the ring: an arm from the corner post toward the middle, forked at its end."""
    thick = 0.35 * ring_height
    far = POST * math.sqrt(2.0)
    long = far - (RING_IN + 0.15 * ring_width)
    body = capsule((0.0, 0.0), (long - ARM, 0.0), 2.0 * ARM, 2.0 * (LEVEL + thick), -LEVEL - thick)
    for a in range(0, 61, 10):                         # the slot also lets the ring by while the arm swings in
        body = body.cut(disc(2.0 * (RING_OUT + 2.0 * play), 2.0 * LEVEL, -LEVEL, far * math.cos(math.radians(a)), -far * math.sin(math.radians(a))))
    body = body.rotate((0, 0, 0), (0, 0, 1), 225.0).translate((POST, POST, 0))
    return drill(body, POST_R + play, POST, POST)


MAKERS = {"bowl": bowl, "gimbal_ring": gimbal_ring, "bowl_pin": bowl_pin, "ring_pin": ring_pin, "box": box, "box_lid": box_lid, "stay": stay}
result = MAKERS.get(target_part, bowl)()
