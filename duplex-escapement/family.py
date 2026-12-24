"""
Duplex Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement of fine English pocket watches, and later of the cheapest American ones. The wheel
has two sets of teeth: long thin ones that rest on a slender roller, and upright ones on its face
that push. Once in every full swing the notch of the roller lets a long tooth through, the wheel
jumps, and an upright tooth strikes the finger of the balance. On the way back nothing happens but
a small nudge.

Parts:
  - wheel: long resting teeth round the edge, upright pushing teeth on the face
  - staff: the balance's staff with its notched roller and its finger

Model frame: millimetres, +z toward the viewer, both parts at the height they work at, the wheel
standing on z = 0. The wheel is drawn at rest, with the staff on +y, and turns clockwise seen from
+z. The staff is drawn with its notch toward the wheel, the middle of its swing.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write duplex-escapement`.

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
teeth = int(PARAM(lambda: teeth, 15))
outer_dia = float(PARAM(lambda: outer_dia, 100))
impulse_dia = float(PARAM(lambda: impulse_dia, 78))
upright = float(PARAM(lambda: upright, 5))
roller_dia = float(PARAM(lambda: roller_dia, 7))
notch = float(PARAM(lambda: notch, 46))
drop = float(PARAM(lambda: drop, 1.5))
finger_width = float(PARAM(lambda: finger_width, 4))
pivot_dia = float(PARAM(lambda: pivot_dia, 1.6))
staff_length = float(PARAM(lambda: staff_length, 40))
rim_width = float(PARAM(lambda: rim_width, 5))
hub_dia = float(PARAM(lambda: hub_dia, 14))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 2.5))

# inline-parts: clock_teeth clock_wheels

R, P = outer_dia / 2.0, impulse_dia / 2.0     # tips of the long teeth, tips of the upright ones
Q = roller_dia / 2.0
SIDE = 50.0                                   # a tooth rests this far round the roller from the line of centres
NEAR = math.degrees(math.asin(Q * math.sin(math.radians(SIDE)) / R))    # the resting tooth, seen from the wheel
CENTRE = R * math.cos(math.radians(NEAR)) + Q * math.cos(math.radians(SIDE))
PUSH = (360.0 / teeth - 2.0 * NEAR - 2.0 * drop) / 2.0                   # half the turn in which the wheel pushes
FINGER = math.hypot(CENTRE - P * math.cos(math.radians(PUSH)), P * math.sin(math.radians(PUSH)))
MEET = math.degrees(math.asin(P * math.sin(math.radians(PUSH)) / FINGER))
GO = SIDE - notch / 2.0                       # turn of the staff at which the long tooth is let out
GAP = 0.6                                     # between the staff's parts and the wheel


def clock_point(radius, clock):
    """`clock` degrees clockwise from +y."""
    return polar(radius, 90.0 - clock)


def long_tooth_points():
    """The long tooth at rest beside the roller; its front face leans back so that only the point touches."""
    root, wide = P + 0.02 * outer_dia, 0.045 * outer_dia
    lean = 0.35 * (R - root)
    front = clock_point(R, -NEAR)
    ux, uy = clock_point(1.0, -NEAR)          # outward
    tx, ty = uy, -ux                          # the way the wheel turns
    def at(down, back):
        return (front[0] - down * ux - back * tx, front[1] - down * uy - back * ty)
    deep = R - root + 0.02 * outer_dia
    return [front, at(0.02 * R, 0.012 * outer_dia), at(deep, lean + wide), at(deep, lean)]


def upright_points():
    """The upright tooth that goes with it, a wedge with its point outward."""
    clock = -NEAR - (PUSH + NEAR + drop) + 0.0
    front = clock_point(P, clock)
    ux, uy = clock_point(1.0, clock)
    tx, ty = uy, -ux
    def at(down, back):
        return (front[0] - down * ux - back * tx, front[1] - down * uy - back * ty)
    size = 0.05 * outer_dia
    return [front, at(0.004 * outer_dia, 0.003 * outer_dia), at(size, 1.55 * size), at(1.35 * size, 1.3 * size), at(1.2 * size, 0.8 * size)]


def finger_points():
    """The finger, round the staff's axis, with its notch side toward -y at the middle of the swing."""
    lean = 2.0 - MEET - GO                    # its pushing face, from straight down toward +x, well inside the teeth
    a = math.radians(lean)
    ux, uy = math.sin(a), -math.cos(a)        # along the finger
    tx, ty = -uy, ux                          # the way the staff turns when it is pushed
    w = finger_width
    def at(along, ahead):
        return (along * ux + ahead * tx, along * uy + ahead * ty)
    return [at(0.0, 0.0), at(FINGER, 0.0), at(FINGER - 0.12 * w, 0.3 * w), at(0.55 * FINGER, w), at(0.0, w)]


def notch_points():
    """What is cut from the roller, its middle toward -y."""
    half = notch / 2.0
    out = 1.6 * Q
    return [polar(out, -90.0 - 1.15 * half), polar(out, -90.0 + 1.15 * half), polar(Q, -90.0 + half), polar(0.52 * Q, -90.0 + 0.5 * half),
            polar(0.52 * Q, -90.0 - 0.5 * half), polar(Q, -90.0 - half)]


def wheel():
    foot = P + 0.03 * outer_dia
    body = disc(2.0 * foot, thickness)
    inner = P - 0.09 * outer_dia - rim_width + 1.0
    body = cut_all(body, crossings(hub_dia / 2.0, inner, 4, 0.5 * hub_dia, thickness))
    spike = flat(long_tooth_points(), thickness)
    post = flat(upright_points(), upright + 0.5 * thickness, 0.5 * thickness)
    for k in range(teeth):
        body = body.union(spike.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth)).union(post.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth))
    return drill(body, bore)


def staff():
    low, high = -1.0, thickness + 0.35 * GAP           # the roller reaches past the long teeth on both sides
    tip = 1.5 * pivot_dia
    reach = thickness + GAP
    rest = staff_length - 2.0 * tip - (reach + upright + 1.0) - 3.0
    body = arbor([(pivot_dia, tip), (roller_dia, 3.0 + 1.0 + reach + upright + 1.0 - 1.0), (roller_dia, rest), (pivot_dia, tip)], -3.0 - tip)
    groove = flat(notch_points(), high - low, low)
    finger = flat(finger_points(), upright - GAP, thickness + GAP)
    return body.cut(groove).union(finger)


MAKERS = {"wheel": wheel, "staff": staff}
result = MAKERS.get(target_part, wheel)()
