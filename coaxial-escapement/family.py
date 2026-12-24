"""
Co-axial Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The most successful new escapement of the last century, invented by the English watchmaker George
Daniels in the 1970s. Two wheels on one arbor share the work: the large one pushes the balance
directly on one beat, and the small one pushes the lever on the next, while two stones on the
lever only stop the wheel and never slide under a push. It takes most of the rubbing, and most of
the oil, out of the lever escapement.

Parts:
  - wheel: two sets of teeth, one above the other, on one arbor
  - lever: two stopping stones, one pushing pallet, the fork and its guard finger
  - roller: the balance's roller: a pin for the fork and a notch for the large wheel

Model frame: millimetres, +z toward the viewer, every part on its own axis and at the height it
works at, the large wheel standing on z = 0. The wheel is drawn with the balance's staff on +y and
turns clockwise seen from +z. The lever is drawn at the middle of its swing with its fork toward
+y; the roller, with its pin toward -y.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write coaxial-escapement`.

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
teeth = int(PARAM(lambda: teeth, 12))
outer_dia = float(PARAM(lambda: outer_dia, 100))
drop = float(PARAM(lambda: drop, 1.6))
swing = float(PARAM(lambda: swing, 10))
lock = float(PARAM(lambda: lock, 2))
arm_width = float(PARAM(lambda: arm_width, 5))
pin_dia = float(PARAM(lambda: pin_dia, 4))
roller_dia = float(PARAM(lambda: roller_dia, 34))
balance_lift = float(PARAM(lambda: balance_lift, 46))
play = float(PARAM(lambda: play, 0.4))
hub_dia = float(PARAM(lambda: hub_dia, 12))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_wheels clock_levers

R, F = outer_dia / 2.0, roller_dia / 2.0
PITCH = 360.0 / teeth
PUSH = PITCH / 4.0 - drop                     # half the turn in which a tooth pushes
CENTRE = R * math.cos(math.radians(PUSH)) + math.sqrt(F * F - (R * math.sin(math.radians(PUSH))) ** 2)
MEET = math.degrees(math.asin(R * math.sin(math.radians(PUSH)) / F))
SPREAD = 1.25 * PITCH                         # each stone, from the lever's own line of centres
ARBOR = R / math.cos(math.radians(SPREAD))    # wheel axis to lever arbor
AWAY = 2.0 * PITCH                            # round the wheel from the staff to the lever's arbor
HALF = swing / 2.0
# The small wheel turns through 2 PUSH while the lever turns through what the lock leaves it.
TURN = HALF - lock / 2.0
SMALL = ARBOR * math.sin(math.radians(TURN)) / math.sin(math.radians(TURN + PUSH))
PALLET = ARBOR * math.sin(math.radians(PUSH)) / math.sin(math.radians(TURN + PUSH))


def clock_point(radius, clock):
    """`clock` degrees clockwise from +y, round the wheel."""
    return polar(radius, 90.0 - clock)


PIVOT = clock_point(ARBOR, AWAY)
APART = math.hypot(PIVOT[0], CENTRE - PIVOT[1])               # lever's arbor to the staff
TILT = math.degrees(math.atan2(CENTRE - PIVOT[1], -PIVOT[0])) - 90.0
FORK = {"length": APART / (math.cos(math.radians(HALF)) + math.sin(math.radians(HALF)) / math.tan(math.radians(balance_lift / 2.0))),
        "swing": swing, "lift": balance_lift, "pin": pin_dia, "play": play, "thickness": thickness, "width": 0.15 * outer_dia, "guard": 0.6 * thickness}
LEVEL = 2.0 * thickness + 0.8                 # lower face of the lever


def on_lever(point, turned_):
    """A point of the wheel's plane, on the lever's own drawing, when the lever has turned `turned_` from its middle."""
    return turn([(point[0] - PIVOT[0], point[1] - PIVOT[1])], -TILT - turned_)[0]


def tooth_points(radius, deep, wide, lean):
    """A tooth with its leading tip on +x, its front leaning back."""
    return [(radius, 0.0), (radius - 0.006 * R, 0.014 * R), (radius - 0.55 * deep, lean * 0.55 + 0.62 * wide), (radius - deep, lean + wide), (radius - deep, 0.85 * lean)]


def large_tooth():
    return tooth_points(R, 0.24 * R, 0.13 * R, 0.1 * R)


def small_tooth():
    return tooth_points(SMALL, 0.42 * SMALL, 0.3 * SMALL, 0.2 * SMALL)


def stone_points(side):
    """The stone on the left (-1) or the right (+1) of the lever's line of centres."""
    clock, rest = AWAY + side * SPREAD, -side * HALF
    deep = R * math.tan(math.radians(SPREAD)) * math.radians(lock)
    face = [clock_point(R - deep, clock - 0.3), clock_point(R + 0.035 * R, clock)]
    back = [clock_point(R + 0.035 * R, clock + 4.2), clock_point(R - deep, clock + 3.4)]
    return [on_lever(p, rest) for p in face + back]


def pallet_points():
    """The lever's own pallet: its face looks at the small wheel's oncoming tooth."""
    lead = 0.7 - lock / 2.0
    line = math.degrees(math.atan2(-PIVOT[1], -PIVOT[0])) - TILT + lead    # toward the wheel's axis, in the lever's drawing
    wide = 0.05 * R
    a = math.radians(line)
    ux, uy = math.cos(a), math.sin(a)
    def at(along, ahead):                     # `ahead`: the way the tooth pushes
        return (along * ux - ahead * uy, along * uy + ahead * ux)
    return [at(0.3 * PALLET, 0.0), at(PALLET, 0.0), at(PALLET - 0.3 * wide, 0.4 * wide), at(0.72 * PALLET, wide), at(0.3 * PALLET, wide)]


def notch_points():
    """Cut from the roller: the face the large tooth pushes ends it on the side the balance turns to."""
    begin = -balance_lift / 2.0 + 0.42 * lock * balance_lift / swing * 2.0    # where the first stone lets go
    toward = math.degrees(math.atan2(PIVOT[1] - CENTRE, PIVOT[0]))          # the pin's place when the lever is at its middle
    face = -90.0 - MEET + 1.5 - begin - (toward + 90.0)
    floor = F - 1.8 * (R + F - CENTRE) - 0.8
    out = 1.3 * F
    return [polar(floor, face), polar(out, face), polar(out, face - 18.0), polar(out, face - 52.0), polar(floor, face - 40.0)]


def wheel():
    body = disc(2.0 * 0.78 * R, thickness)
    body = cut_all(body, crossings(0.62 * SMALL + 1.5, 0.66 * R, 4, 0.7 * hub_dia, thickness)) if 0.66 * R > 0.62 * SMALL + 5.0 else body
    one, two = flat(large_tooth(), thickness), flat(small_tooth(), 1.5 * thickness, 0.5 * thickness)
    first = 90.0 + PITCH / 4.0                # a large tooth at rest, before the staff
    for k in range(teeth):
        body = body.union(one.rotate((0, 0, 0), (0, 0, 1), first + PITCH * k))
        body = body.union(two.rotate((0, 0, 0), (0, 0, 1), first + PITCH * (k + 0.5)))
    return drill(body.union(disc(1.3 * SMALL, 2.0 * thickness)), bore)


def middle_of(points):
    return (sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points))


def lever():
    body = disc(hub_dia, thickness).union(lever_fork(FORK, 0.0))
    down = LEVEL - 0.3                        # the stones reach down to the large wheel, the pallet to the small one
    for side in (-1, 1):
        slab = stone_points(side)
        body = body.union(capsule((0, 0), middle_of(slab), arm_width, thickness)).union(flat(slab, down + 0.5 * thickness, -down))
    slab = pallet_points()
    body = body.union(capsule((0, 0), middle_of(slab), 0.8 * arm_width, thickness)).union(flat(slab, thickness + 0.6 + 0.5 * thickness, -thickness - 0.6))
    return drill(body, bore).translate((0, 0, LEVEL))


def roller():
    body = double_roller(FORK, bore, thickness).translate((0, 0, LEVEL))
    under = LEVEL - 0.6 * thickness - play
    large = disc(2.0 * F, thickness + 0.8, -0.4).cut(flat(notch_points(), 3.0 * thickness, -thickness))
    neck = disc(max(bore + 3.0, 0.5 * F), under + 0.2, 0.0)
    return body.union(drill(large.union(neck), bore))


MAKERS = {"wheel": wheel, "lever": lever, "roller": roller}
result = MAKERS.get(target_part, wheel)()
