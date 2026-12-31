"""
Cuckoo clock house — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The little house of a cuckoo clock: a front with a gable, a door for the bird and a hole for the
hands, two roof boards that meet in a mitre, a crest of leaves, a ring of hours, and the two
things that hang below, a pine-cone weight and a pendulum with a leaf.

Parts:
  - house: front, sides and floor in one piece
  - roof_board: two alike, turned round
  - back_board: with a hole to hang it and openings for the sound
  - leaf_crest: over the front end of the ridge
  - hour_ring: raised figures on a wooden ring
  - cone_weight: weight; hollow, to be filled
  - leaf_pendulum: its hook goes over the crutch

Model frame: millimetres, +y up and +z toward the viewer, the hands' axis at the origin and the
front of the house at z = 0. The left roof board is drawn; the pine cone and the pendulum have
their eye and their hook at the origin

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write cuckoo-house`.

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


target_part = str(PARAM(lambda: target_part, "house"))
wide = float(PARAM(lambda: wide, 150))
deep = float(PARAM(lambda: deep, 90))
board = float(PARAM(lambda: board, 5))
dial_dia = float(PARAM(lambda: dial_dia, 70))
door_wide = float(PARAM(lambda: door_wide, 52))
door_high = float(PARAM(lambda: door_high, 52))
cone_dia = float(PARAM(lambda: cone_dia, 30))
cone_high = float(PARAM(lambda: cone_high, 84))
rod = float(PARAM(lambda: rod, 160))
leaf = float(PARAM(lambda: leaf, 44))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_teeth clock_wheels clock_marks clock_bars clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
W = wide / 2.0
D = dial_dia / 2.0
SLOPE = 1.0                                   # of the roof: as steep as it is wide
LOW = -D - 0.2 * dial_dia                     # underside of the house
SILL = D + 0.1 * dial_dia                     # the door opens above this
LINTEL = SILL + door_high
RIDGE = LINTEL + (door_wide / 2.0 + 2.4 * board) * SLOPE + board        # top of the gable
EAVES = RIDGE - W * SLOPE                     # top of the side walls
OVER = 0.16 * wide                            # how far the roof stands out at the front and at the sides
THICK = 1.2 * board                           # of the roof
MIDDLE = deep / 2.0


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def upright(points, y, thick):
    """A sheet in the plane of the front: its face at `y`, its thickness toward the back."""
    return cq.Workplane("XZ").polyline(points).close().extrude(-thick).translate((0, y, 0))


def gable(inset, low):
    """Outline of the front, or of what fits inside it."""
    x = W - inset
    top = RIDGE - inset * (SLOPE + 1.0) if inset else RIDGE
    return [(-x, low), (x, low), (x, top - x * SLOPE), (0.0, top), (-x, top - x * SLOPE)]


def house():
    body = upright(gable(0.0, LOW), 0.0, deep)
    body = body.cut(slab((-W + board, W - board), (board, deep + 1.0), (LOW + board, RIDGE + 1.0)))
    body = body.cut(slab((-door_wide / 2.0, door_wide / 2.0), (-1.0, board + 1.0), (SILL, LINTEL)))
    body = body.cut(cq.Workplane("XZ").circle(0.16 * dial_dia).extrude(-3.0 * board).translate((0, -board, 0)))
    for s in (-1.0, 1.0):
        body = body.cut(disc(0.09 * wide, 3.0 * board, LOW - board, s * 0.2 * wide, 0.62 * deep))
    return stand(body.cut(slab((-0.14 * wide, 0.14 * wide), (0.24 * deep, 0.36 * deep), (LOW - board, LOW + 2.0 * board))))


def roof_board():
    """The left one. Its upper end is cut to the mitre."""
    out = W + OVER
    way = [(0.0, RIDGE + 0.05), (0.0, RIDGE + 0.05 + THICK * math.sqrt(1.0 + SLOPE * SLOPE)), (-out, RIDGE + 0.05 + THICK * math.sqrt(1.0 + SLOPE * SLOPE) - out * SLOPE), (-out + THICK * 0.7, RIDGE + 0.05 - (out - THICK * 0.7) * SLOPE)]
    body = upright([(x - 0.05 if x > -0.01 else x, z) for x, z in way], -OVER, deep + 2.0 * OVER)
    shingle, side = None, math.sqrt(1.0 + SLOPE * SLOPE)
    length = out * side
    def slope(s, n, k):
        """`s` up the slope from the lower edge of row k and `n` out of the roof."""
        x = -out * k / 5.0
        return (x + (s - SLOPE * n) / side, RIDGE + 0.05 + THICK * side + x * SLOPE + (SLOPE * s + n) / side)
    for k in range(1, 5):                               # each row of shingles stands proud of the next one down
        one = upright([slope(0.0, -0.35 * THICK, k), slope(0.0, 0.6 * THICK, k), slope(-0.15 * length, 0.6 * THICK, k)], -OVER - 1.0, deep + 2.0 * OVER + 2.0)
        shingle = one if shingle is None else shingle.add(one)
    return stand(body.cut(shingle))


def back_board():
    """It fits between the side walls."""
    inset = board + play
    points = [(-W + inset, LOW + inset), (W - inset, LOW + inset), (W - inset, RIDGE - play - (W - inset) * SLOPE), (0.0, RIDGE - play), (-W + inset, RIDGE - play - (W - inset) * SLOPE)]
    body = upright(points, deep - board, board)
    def hole(size, x, z):
        return cq.Workplane("XZ").circle(size / 2.0).extrude(-3.0 * board).translate((x, deep - 2.0 * board, z))
    body = body.cut(hole(1.6 * board, 0.0, RIDGE - 0.16 * wide)).cut(slab((-0.4 * board, 0.4 * board), (deep - 2.0 * board, deep + board), (RIDGE - 0.16 * wide, RIDGE - 0.16 * wide + 1.6 * board)))
    for sx in (-1.0, 1.0):
        for k in range(3):
            body = body.cut(slab(tuple(sorted((sx * 0.16 * wide, sx * 0.32 * wide))), (deep - 2.0 * board, deep + board), (SILL - 0.1 * wide * k - 0.03 * wide, SILL - 0.1 * wide * k)))
    return stand(body)


def leaf_points(length, width):
    """A pointed leaf along +x from the origin: [(x, y)]."""
    edge = [(0.0, 0.05), (0.12, 0.34), (0.3, 0.5), (0.5, 0.46), (0.72, 0.28), (0.88, 0.12), (1.0, 0.0)]
    return [(length * x, width * y) for x, y in edge] + [(length * x, -width * y) for x, y in reversed(edge[:-1])]


def leaf_solid(length, width, thick, degrees, x, z, y):
    """A leaf in the plane of the front with its veins cut in, its back at `y`."""
    body = flat(leaf_points(length, width), thick)
    cut = capsule((0.08 * length, 0.0), (0.86 * length, 0.0), 0.05 * width, thick, 0.6 * thick)
    for k in (0.25, 0.45, 0.63):
        for s in (-1.0, 1.0):
            cut = cut.union(capsule((k * length, 0.0), ((k + 0.14) * length, s * 0.24 * width), 0.04 * width, thick, 0.7 * thick))
    return body.cut(cut).rotate((0, 0, 0), (0, 0, 1), degrees).rotate((0, 0, 0), (1, 0, 0), 90.0).translate((x, y, z))


def leaf_crest():
    """Five leaves spread from a knob, in front of the ridge."""
    size = 0.3 * wide
    z = RIDGE + 0.02 * wide
    y = -OVER - 0.1
    body = None
    for degrees, share in ((200.0, 1.15), (340.0, 1.15), (228.0, 0.8), (312.0, 0.8), (90.0, 0.62)):
        one = leaf_solid(size * share, 0.42 * size * share, 0.8 * board, degrees, 0.0, z, y)
        body = one if body is None else body.union(one)
    knob = turned([(0.0, 0.0), (0.12 * size, 0.0), (0.12 * size, 0.9 * board), (0.07 * size, 1.4 * board), (0.0, 1.4 * board)]).rotate((0, 0, 0), (1, 0, 0), 90.0).translate((0, y, z))
    return stand(body.union(knob))


def hour_ring():
    t = 0.8 * board
    ring = turned([(0.56 * D, 0.1), (D, 0.1), (D, 0.1 + 0.6 * t), (0.94 * D, 0.1 + t), (0.6 * D, 0.1 + t), (0.56 * D, 0.1 + 0.6 * t)])
    figures = dial_figures(["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"], 0.76 * D, 0.2 * D, 0.5 * t + 0.4, 0.1 + 0.6 * t, upright=False)
    return ring.union(figures)


def cone_weight():
    """Hangs from its eye. Every row of scales stands between those of the next."""
    r, h, rows = cone_dia / 2.0, cone_high, 11
    neck = -0.42 * r
    body = None
    for k in range(rows):
        u = (k + 0.5) / rows
        size = r * (math.sin(math.radians(180.0 * min(1.0, 0.12 + 0.9 * u ** 0.8))) * 0.55 + 0.45) if u < 0.9 else 0.5 * r
        points = []
        for j in range(24):
            points.append(polar(size * (1.0 if j % 2 == 0 else 0.8), 15.0 * j + 15.0 * (k % 2)))
        top = neck - h * k / rows
        low = top - h / rows - 0.3
        layer = flat(points, h / rows + 0.3, low)
        body = layer if body is None else body.union(layer)
    body = body.cut(disc(0.62 * r, 0.82 * h, neck - h - 1.0))
    eye = cq.Workplane("XZ").circle(0.42 * r).circle(0.22 * r).extrude(0.2 * r).translate((0, 0.1 * r, 0))
    return stand(body.union(eye).union(disc(0.36 * r, 0.3 * r, neck - 0.15 * r)))


def leaf_pendulum():
    """A flat rod with a hook above and a leaf that hides its end."""
    t = 0.5 * board
    w = max(3.0, 0.02 * rod + 1.5)
    body = slab((-w / 2.0, w / 2.0), (-t / 2.0, t / 2.0), (-rod - 0.3 * leaf, -1.2 * w)).union(leaf_solid(leaf, 0.7 * leaf, t + 1.0, 270.0, 0.0, -rod, 0.5 * t))
    hook = cq.Workplane("XZ").circle(1.5 * w).circle(0.7 * w).extrude(t).translate((0, t / 2.0, 0)).cut(slab((-2.0 * w, -0.2 * w), (-t, t), (-0.35 * w, 0.35 * w)))
    return stand(body.union(hook))


MAKERS = {"house": house, "roof_board": roof_board, "back_board": back_board, "leaf_crest": leaf_crest, "hour_ring": hour_ring, "cone_weight": cone_weight, "leaf_pendulum": leaf_pendulum}
result = MAKERS.get(target_part, house)()
