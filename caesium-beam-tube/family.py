"""
Caesium Beam Tube — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

An open model of what counts the seconds in an atomic clock. An oven lets out a thin beam of
caesium atoms; a magnet keeps only those in one state; a microwave guide shaped like a U meets the
beam twice; a second magnet sorts the atoms again, and a hot wire counts the ones that changed.
When the microwaves beat 9,192,631,770 times a second the count is at its highest, and that is
what a second is.

Parts:
  - tube_shell: half of the empty tube, open toward the viewer
  - caesium_oven: it warms the caesium and lets out the beam
  - state_magnet: two are used, one on each side of the guide
  - wave_guide: the beam goes through both of its legs
  - beam_detector: the hot wire and the cup behind it

Model frame: millimetres. The beam runs along +x through the origin, which is the middle of the
guide, and the tube is open toward +z. Oven, guide and detector are drawn where they work; the
magnet is drawn in the place of the first one, before the guide.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write caesium-beam-tube`.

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


target_part = str(PARAM(lambda: target_part, "tube_shell"))
beam_dia = float(PARAM(lambda: beam_dia, 3))
drift = float(PARAM(lambda: drift, 90))
magnet_long = float(PARAM(lambda: magnet_long, 28))
magnet_gap = float(PARAM(lambda: magnet_gap, 4))
guide_wide = float(PARAM(lambda: guide_wide, 10))
tube_dia = float(PARAM(lambda: tube_dia, 60))
wall = float(PARAM(lambda: wall, 2.5))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_wheels

BED = tube_dia / 2.0 - play                            # the feet, radius
LEG = guide_wide + 2.0 * wall                          # outside of the guide, across
OVEN = 0.36 * tube_dia                                 # side of the oven
REST = 4.0 + 0.04 * tube_dia                           # from one part to the next
MAGNET = drift / 2.0 + LEG / 2.0 + REST + magnet_long / 2.0      # middle of each magnet
OVEN_AT = MAGNET + magnet_long / 2.0 + REST + OVEN / 2.0
SEEN_AT = MAGNET + magnet_long / 2.0 + REST            # front of the detector
END = OVEN_AT + OVEN / 2.0 + REST                      # inside of each end of the tube


def brick(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=(False, False, False)).translate((x0, y0, z0))


def lying(diameter, x0, x1):
    """A cylinder along the beam."""
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(x1 - x0).translate((x0, 0, 0))


def bed(x0, x1, half, top):
    """A foot with the curve of the tube, `half` wide to each side, up to `top`."""
    return brick(x0, x1, -half, half, -BED - 1.0, top).intersect(lying(2.0 * BED, x0, x1))


def tube_shell():
    r = tube_dia / 2.0
    body = lying(2.0 * r + 2.0 * wall, -END - wall, END + wall).cut(lying(2.0 * r, -END, END))
    body = body.cut(brick(-END - wall - 1.0, END + wall + 1.0, -r - wall - 1.0, r + wall + 1.0, 0.12 * tube_dia, r + wall + 1.0))
    for x in (-0.8 * END, 0.8 * END):                  # feet
        foot = brick(x - 4.0, x + 4.0, -0.7 * r, 0.7 * r, -r - wall - 4.0, -0.6 * r)
        body = body.union(foot.cut(lying(2.0 * r + 1.0, x - 5.0, x + 5.0)))
    return body


def caesium_oven():
    h = OVEN / 2.0
    x0, x1 = -OVEN_AT - h, -OVEN_AT + h
    body = brick(x0, x1, -h, h, -h, h).union(bed(x0, x1, 0.8 * h, -h + 0.5))
    for k in range(3):                                 # grooves for the heater
        x = x0 + OVEN * (k + 1.0) / 4.0
        ring = brick(x - 0.04 * OVEN, x + 0.04 * OVEN, -h - 1.0, h + 1.0, -h + 0.05 * OVEN, h + 1.0)
        body = body.cut(ring.cut(brick(x0, x1, -0.9 * h, 0.9 * h, -h, 0.9 * h)))
    body = body.cut(disc(0.9 * h, 1.5 * h, -0.4 * h, -OVEN_AT, 0.0))        # the well for the caesium
    snout = lying(3.0 * beam_dia, x1 - 0.5, x1 + 0.5 * REST).union(body)
    return snout.cut(lying(beam_dia, -OVEN_AT, x1 + REST))


def state_magnet():
    """A slot of one width bends round a ridge: that is the whole secret of the magnet."""
    ridge = 1.3 * magnet_gap                           # radius of the middle line of the bend
    near, far = ridge - magnet_gap / 2.0, ridge + magnet_gap / 2.0
    tall, half = 0.3 * tube_dia, 0.3 * tube_dia

    def bend(radius, y):
        a = math.acos((y + ridge) / radius)
        return [(radius * math.cos(a - 2.0 * a * k / 12.0) - ridge, radius * math.sin(a - 2.0 * a * k / 12.0)) for k in range(13)]

    left, right = -ridge / 2.0 - magnet_gap / 2.0, -ridge / 2.0 + magnet_gap / 2.0
    low = -0.62 * tall - 0.5 * magnet_gap
    slot = [(left, tall + 1.0)] + bend(near, left) + [(left, low), (right, low)] + bend(far, right)[::-1] + [(right, tall + 1.0)]
    x0, x1 = -MAGNET - magnet_long / 2.0, -MAGNET + magnet_long / 2.0
    body = brick(x0, x1, -half, half, -tall, tall).intersect(lying(2.0 * BED, x0, x1)).union(bed(x0, x1, 0.8 * half, 0.5 - tall))
    return body.cut(cq.Workplane("YZ").polyline(slot).close().extrude(magnet_long + 2.0).translate((x0 - 1.0, 0, 0)))


def wave_guide():
    """The front is open, so that the way of the wave can be seen."""
    x, h, g = drift / 2.0, LEG / 2.0, guide_wide / 2.0
    top, low = 0.8 * h + 1.0, -LEG - 0.3 * h           # the legs' upper ends, and the middle of the cross piece
    half = 0.5 * h + 0.5

    def u_shape(more, z0, z1):
        legs = brick(-x - more, -x + more, low - more, top - (h - more), z0, z1).union(brick(x - more, x + more, low - more, top - (h - more), z0, z1))
        return legs.union(brick(-x - more, x + more, low - more, low + more, z0, z1))

    body = u_shape(h, -half, half).cut(u_shape(g, -half + wall, half + 1.0))
    for s in (-1.0, 1.0):
        body = body.union(bed(s * x - h, s * x + h, 0.5 * h + 1.0, -half + 0.5))
        body = body.cut(lying(beam_dia, s * x - h - 1.0, s * x + h + 1.0))
    return body


def beam_detector():
    x, h = SEEN_AT, OVEN / 2.0
    thick = max(1.5, 0.08 * OVEN)
    body = bed(x, x + OVEN, 0.7 * h, -h + 0.5).union(brick(x, x + OVEN, -h, h, -h, -h + thick + 0.5))
    for s in (-1.0, 1.0):                              # two posts and the wire between them, across the beam
        y = s * (h - thick)
        body = body.union(brick(x + thick, x + 2.0 * thick, y - thick / 2.0, y + thick / 2.0, -h, 0.5 * beam_dia))
    body = body.union(brick(x + 1.3 * thick, x + 1.7 * thick, -h + thick, h - thick, -0.35 * beam_dia, 0.35 * beam_dia))
    cup = tube(1.7 * h, 1.7 * h - 2.0 * thick, h + 1.5 * beam_dia, -h).cut(brick(-2.0 * h, 0.0, -h, h, -h - 1.0, h + 9.0 + 2.0 * beam_dia))
    return body.union(cup.translate((x + 0.9 * h, 0, 0)))


MAKERS = {"tube_shell": tube_shell, "caesium_oven": caesium_oven, "state_magnet": state_magnet, "wave_guide": wave_guide, "beam_detector": beam_detector}
result = MAKERS.get(target_part, tube_shell)()
