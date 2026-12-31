"""
Pocket watch case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A case for a watch carried on a chain: a middle that holds dial and movement, a pendant with its
bow and crown, a bezel that snaps on over the glass, and two hinged covers. With the front cover
it is a hunter; leave it off and it is open-faced.

Parts:
  - middle: holds the movement; hinges at one end, pendant at the other
  - bow: swings in the pendant
  - crown: at the end of the pendant, on the stem
  - bezel: snaps on over the glass
  - glass: flat, held by the bezel
  - front_cover: for a hunter; leave it off for an open face
  - back_cover: opens to show the movement
  - hinge_pin: two alike

Model frame: millimetres, the dial's face at z = 0, +z toward the viewer, the pendant toward +y.
The covers are drawn closed

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write pocket-watch-case`.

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


target_part = str(PARAM(lambda: target_part, "middle"))
dial_dia = float(PARAM(lambda: dial_dia, 120))
dial_thick = float(PARAM(lambda: dial_thick, 2))
above = float(PARAM(lambda: above, 10))
below = float(PARAM(lambda: below, 26))
band = float(PARAM(lambda: band, 18))
wall = float(PARAM(lambda: wall, 2))
glass_thick = float(PARAM(lambda: glass_thick, 2))
pendant_dia = float(PARAM(lambda: pendant_dia, 14))
stem_dia = float(PARAM(lambda: stem_dia, 4))
bow_dia = float(PARAM(lambda: bow_dia, 54))
bow_thick = float(PARAM(lambda: bow_thick, 5))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels clock_drives clock_bars clock_cases

BORE = dial_dia / 2.0 + play                  # the dial goes in here
LIP = 0.95 * BORE                             # and rests on this ledge
NECK = BORE + 2.2                             # the bezel snaps on to this wall
STEP = 4.0                                    # height of the neck
T = above - STEP                              # the front cover closes on this plane
ZB = T - band                                 # and the back cover on this one
RING = NECK + play + 2.4                      # outer radius of the bezel
TURN = 2.5                                    # inner rounding of the covers
RM = RING + TURN + wall                       # radius of the middle
MID = (T + ZB) / 2.0                          # height of the stem
SHUT = above + 0.1 + glass_thick + 0.05 + 1.4     # front face of the bezel

K = min(0.17 * band, 0.04 * RM + 0.6)         # radius of the hinges' knuckles
AXIS = RM + K + play + 0.2                    # the hinges lie this far below the middle
WIDE = 0.5 * RM                               # length of a hinge
LONG = pendant_dia                            # length of the pendant
PIVOT = RM + 0.55 * LONG                      # the bow turns here
BEAD = play + 0.25                            # how far the bezel's bead stands out


def middle():
    z = above - 0.55 * STEP
    body = turned([(BORE, above), (NECK - 0.3, above), (NECK, above - 0.3), (NECK, z + 0.6), (NECK - 0.3 - play, z), (NECK, z - 0.6), (NECK, T), (RM, T), (RM, ZB), (LIP, ZB), (LIP, -dial_thick), (BORE, -dial_thick)])
    neck = arbor([(pendant_dia, LONG + 3.0)], RM - 3.0).union(disc(1.25 * pendant_dia, 0.18 * LONG, RM + 0.12 * LONG))
    neck = neck.union(disc(1.15 * pendant_dia, 0.12 * LONG, RM + 0.88 * LONG))
    body = body.union(neck.intersect(cq.Workplane("XY").box(4.0 * RM, band - 0.6, 6.0 * RM)).rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, 0, MID)))
    body = body.cut(disc(stem_dia + 2.0 * play, 2.0 * RM, 0.5 * BORE).rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, 0, MID)))
    body = body.cut(cq.Workplane("YZ").circle(0.3 * bow_thick + play).extrude(2.0 * pendant_dia, both=True).translate((0, PIVOT, MID))
                    .cut(slab((-DIMPLE, DIMPLE), (PIVOT - bow_thick, PIVOT + bow_thick), (MID - bow_thick, MID + bow_thick))))
    for z, s in ((T, -1.0), (ZB, 1.0)):
        a = WIDE / 6.0 - play
        tab = slab((-a, a), (-AXIS, -RM + 2.0), tuple(sorted((z + 0.05 * s, z + s * K))))
        body = body.union(tab.union(cq.Workplane("YZ").circle(K).extrude(2.0 * a).translate((-a, -AXIS, z)))).cut(cq.Workplane("YZ").circle(0.45 * K).extrude(4.0 * a).translate((-2.0 * a, -AXIS, z)))
    return body


DIMPLE = pendant_dia / 2.0 - 0.18 * pendant_dia     # the bow's ends reach this near the stem


def lid(room):
    """A cover with its inner floor `room` over the plane it closes on, drawn on z = 0 and opening round its hinge at -y."""
    r = RM - wall - TURN
    rise = 0.03 * RM
    def way(out):
        corner = [(r + (TURN + out) * math.cos(math.radians(a)), room - TURN + (TURN + out) * math.sin(math.radians(a))) for a in range(0, 91, 15)]
        return corner + [(0.5 * r, room + out + rise), (0.0, room + out + rise)]
    body = turned([(RM - wall, 0.05), (RM, 0.05)] + way(wall) + way(0.0)[::-1])
    for s in (-1.0, 1.0):
        x = sorted((s * (WIDE / 6.0 + play), s * WIDE / 2.0))
        knuckle = slab(tuple(x), (-AXIS, -0.8 * RM), (0.05, K)).union(cq.Workplane("YZ").circle(K).extrude(x[1] - x[0]).translate((x[0], -AXIS, 0)))
        body = body.union(knuckle.cut(disc(2.0 * RM - wall, 4.0 * K, -2.0 * K)))
    body = body.cut(cq.Workplane("YZ").circle(0.45 * K).extrude(2.0 * WIDE).translate((-WIDE, -AXIS, 0)))
    return body.cut(slab((-0.12 * RM, 0.12 * RM), (RM - 0.35 * wall, RM + 1.0), (0.0, 1.2)))     # a notch for the thumbnail


def front_cover():
    return lid(SHUT + 1.0 - T).translate((0, 0, T))


def back_cover():
    return lid(ZB + below).rotate((0, 0, 0), (0, 1, 0), 180.0).translate((0, 0, ZB))


def bezel():
    z, top = above - 0.55 * STEP, above + 0.1 + glass_thick + 0.05
    r = NECK + play
    return turned([(r, T + 0.05), (RING, T + 0.05), (RING, SHUT - 1.2), (RING - 1.2, SHUT), (BORE - 1.0, SHUT), (BORE - 2.2, top + 0.4), (BORE - 2.2, top), (r, top), (r, z + 0.6), (r - BEAD, z), (r, z - 0.6)])


def glass():
    return disc(2.0 * NECK, glass_thick, above + 0.1)


def bow():
    mid = bow_dia / 2.0 - bow_thick / 2.0
    end = pendant_dia / 2.0 * 1.25 + play + 0.3 + bow_thick / 2.0
    b = math.degrees(math.asin(end / mid))
    cy = PIVOT + mid * math.cos(math.radians(b))
    body = sector(mid - bow_thick / 2.0, mid + bow_thick / 2.0, -90.0 + b, 270.0 - b, 0.8 * bow_thick, -0.4 * bow_thick).translate((0, cy, 0))
    for s in (-1.0, 1.0):
        body = body.union(disc(1.1 * bow_thick, 0.8 * bow_thick, -0.4 * bow_thick, s * end, PIVOT))
        x = sorted((s * (DIMPLE + play), s * end))
        body = body.union(cq.Workplane("YZ").circle(0.3 * bow_thick).extrude(x[1] - x[0]).translate((x[0], PIVOT, 0)))
    return body.translate((0, 0, MID))


def crown():
    high = 0.6 * pendant_dia
    body = knurled(1.7 * pendant_dia, high, 24, 0.05 * pendant_dia, 0.0)
    body = body.union(disc(1.1 * pendant_dia, 0.12 * high, high)).cut(disc(stem_dia, 0.75 * high, -0.01))
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, RM + LONG + 0.4, MID))


def hinge_pin():
    """In the front hinge."""
    return cq.Workplane("YZ").circle(0.45 * K - 0.5 * play).extrude(WIDE).translate((-WIDE / 2.0, -AXIS, T))


MAKERS = {"middle": middle, "bow": bow, "crown": crown, "bezel": bezel, "glass": glass, "front_cover": front_cover, "back_cover": back_cover, "hinge_pin": hinge_pin}
result = MAKERS.get(target_part, middle)()
