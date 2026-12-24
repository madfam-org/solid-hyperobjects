"""
Gravity Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement of the great tower clocks since the middle of the nineteenth century, the double
three-legged gravity escapement devised by Edmund Beckett Denison. The train never touches the
pendulum. It only lifts two light arms, one after the other, always to the same height; the
pendulum is pushed by the weight of an arm coming down, so wind on the hands or cold oil in the
wheels cannot reach it.

Parts:
  - wheel: two sets of three legs with three lifting pins between them
  - right_arm: its block stops the front legs; the pendulum moves it out as it swings right
  - left_arm: its block stops the back legs
  - fly: a vane on the wheel's arbor that softens every stop

Model frame: millimetres, +z toward the viewer, every part where it works, both arms raised: the
wheel's axis at the origin, the arms' pivots up on +y, the back legs on z = 0. The wheel turns
clockwise seen from +z. The fly has its own drawing, its hub on z = 0.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write gravity-escapement`.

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


target_part = str(PARAM(lambda: target_part, "wheel"))
drop_height = float(PARAM(lambda: drop_height, 130))
leg_length = float(PARAM(lambda: leg_length, 86))
lift = float(PARAM(lambda: lift, 3))
lock = float(PARAM(lambda: lock, 1.5))
pin_dia = float(PARAM(lambda: pin_dia, 3))
apart = float(PARAM(lambda: apart, 9))
leg_width = float(PARAM(lambda: leg_width, 8))
arm_width = float(PARAM(lambda: arm_width, 5))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 3))
fly_length = float(PARAM(lambda: fly_length, 120))
fly_height = float(PARAM(lambda: fly_height, 24))

# inline-parts: clock_teeth clock_wheels

L, H = leg_length, drop_height
HOLD = math.degrees(math.acos(L / H))         # where a leg rests: square to the line to the arm's pivot
CRANK = H * math.tan(math.radians(lift))      # radius of the ring of pins
SHIFT = 10.0                                  # the pins push from 40 degrees before the top to 20 past it
MIDDLE = thickness + 0.5                      # the layer of the arms, between the two sets of legs
FRONT = 2.0 * thickness + 1.0
PIN = pin_dia / 2.0


def clock_point(radius, clock):
    """`clock` degrees clockwise from +y."""
    return polar(radius, 90.0 - clock)


def leg_points(clock):
    """A leg whose leading corner is at the tip, `clock` degrees round."""
    ux, uy = clock_point(1.0, clock)
    tx, ty = uy, -ux                          # the way the wheel turns
    def at(out, ahead):
        return (out * ux + ahead * tx, out * uy + ahead * ty)
    w = leg_width
    return [at(0.0, 0.5 * w), at(0.8 * L, 0.0), at(L, 0.0), at(L, -0.22 * w), at(0.8 * L, -0.4 * w), at(0.0, -0.5 * w)]


def block_points(side):
    """The stop on the right (1) or left (-1) arm; its flat side meets the leg."""
    ux, uy = clock_point(1.0, side * HOLD)
    tx, ty = uy, -ux
    def at(out, ahead):
        return (out * ux + ahead * tx, out * uy + ahead * ty)
    w = max(3.0, 0.045 * L)
    return [at(L - lock, 0.0), at(L + 0.03 * L, 0.0), at(L + 0.03 * L, w), at(L - lock + 0.12 * w, w)]


def finger_points(side):
    """The lifting pallet, a finger that reaches in from the arm to the ring of pins."""
    end = 30.0 - SHIFT                        # a pin lets go of it here
    x, y = CRANK * math.sin(math.radians(end)) + PIN, CRANK * math.cos(math.radians(end)) - 0.12 * PIN
    points = [(x, y + 0.2 * PIN), (x + 0.35 * PIN, y), (knee()[0], y), (knee()[0], y + 1.6 * PIN + 1.0), (x, y + 1.6 * PIN + 1.0)]
    return points if side > 0 else [(-px, -py) for px, py in points]


def knee():
    """Where the right arm turns in toward the axis."""
    return (0.36 * L, CRANK + 0.5 * arm_width)


def wheel():
    body = None
    for z, first in ((FRONT, HOLD), (0.0, -HOLD - 60.0)):
        for k in range(3):
            leg = flat(leg_points(first + 120.0 * k), thickness, z)
            body = leg if body is None else body.union(leg)
        body = body.union(disc(1.25 * leg_width, thickness, z))
    for k in range(3):
        body = body.union(disc(pin_dia, FRONT + thickness, 0.0, *clock_point(CRANK, 30.0 - SHIFT + 120.0 * k)))
    for z in (0.0, FRONT):
        body = body.union(disc(2.0 * CRANK + 2.0 * pin_dia, thickness, z))
    body = body.union(disc(min(bore + 1.6, 2.0 * CRANK - 2.0 * pin_dia), FRONT, 0.0))
    return drill(body, bore)


def arm(side):
    """One arm in the middle layer, its block standing out into the layer of its own legs."""
    pivot = (side * apart / 2.0, H)
    slab = block_points(side)
    hold = tuple((slab[1][i] + slab[2][i]) / 2.0 for i in (0, 1))
    out = clock_point(L + 0.03 * L + 0.5 * arm_width, side * HOLD)
    bend = (side * knee()[0], side * (knee()[1] + 0.2 * pin_dia))
    beat = (side * 0.5 * L, -0.34 * L)
    elbow = (side * 0.62 * L, 0.1 * L)
    body = disc(bore + 3.0, thickness, MIDDLE, *pivot)
    for a, b in ((pivot, out), (out, hold), (out, elbow), (elbow, bend), (elbow, beat)):
        body = body.union(capsule(a, b, arm_width if b != beat else 0.7 * arm_width, thickness, MIDDLE))
    body = body.union(flat(finger_points(side), thickness, MIDDLE))
    body = body.union(flat(slab, thickness + 0.5 + 0.5 * thickness, MIDDLE + 0.5 * thickness if side > 0 else 0.0))
    # The pendulum meets the arm on this pin.
    body = body.union(disc(1.2 * arm_width, thickness, MIDDLE, *beat))
    return drill(body, bore, *pivot)


def right_arm():
    return arm(1)


def left_arm():
    return arm(-1)


def fly():
    half, thin = fly_length / 2.0, max(0.8, 0.35 * thickness)
    body = disc(2.4 * bore + 3.0, 0.5 * fly_height)
    body = body.union(cq.Workplane("XY").box(fly_length, 2.0 * thin, 0.3 * fly_height, centered=(True, True, False)))
    for side in (-1.0, 1.0):
        vane = cq.Workplane("XY").box(0.55 * half, thin, fly_height, centered=(True, True, False))
        body = body.union(vane.translate((side * 0.725 * half, 0, 0)))
    return drill(body, bore)


MAKERS = {"wheel": wheel, "right_arm": right_arm, "left_arm": left_arm, "fly": fly}
result = MAKERS.get(target_part, wheel)()
