"""
Grasshopper Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement John Harrison devised around 1722 so that a clock would need no oil. Two hinged
legs take turns: each one hooks the tip of a tooth, moves with it without sliding, and leaps clear
the moment the other takes over. The kick of the leaving leg gave it its name.

Parts:
  - wheel: leaning teeth whose tips the legs hook
  - frame: rocks with the pendulum and carries the hinge
  - entry_leg: the tooth pushes it toward the hinge
  - exit_leg: the tooth pulls it away from the hinge
  - entry_rest: a light weight that brings the leg back to its place
  - exit_rest: the same for the other leg

Model frame: millimetres, +z toward the viewer, every part where it works, the frame in the middle
of its swing, the pushed leg on its tooth and the pulled leg waiting: the wheel's axis at the
origin, its back face on z = 0. The wheel turns clockwise seen from +z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write grasshopper-escapement`.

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
outer_dia = float(PARAM(lambda: outer_dia, 120))
teeth = int(PARAM(lambda: teeth, 30))
span = int(PARAM(lambda: span, 7))
swing = float(PARAM(lambda: swing, 16))
arm_width = float(PARAM(lambda: arm_width, 5))
hinge_dia = float(PARAM(lambda: hinge_dia, 3))
play = float(PARAM(lambda: play, 0.3))
bore = float(PARAM(lambda: bore, 4))
thickness = float(PARAM(lambda: thickness, 2.5))

# inline-parts: clock_teeth clock_wheels

R = outer_dia / 2.0
PITCH = 360.0 / teeth
HALF = swing / 2.0
APART = (span + 0.5) * PITCH / 2.0            # each leg's tooth, from +y, in the middle of its push
LEAN = 16.0                                   # between a line of push and the tooth's own way
DEEP = 0.5 * math.pi * outer_dia / teeth      # height of a tooth
NOTCH = 0.62 * DEEP                           # lips of the notches
LAYER = thickness + 0.4


def rim_point(clock, radius=None):
    """`clock` degrees clockwise from +y, on the circle of the tips."""
    return polar(R if radius is None else radius, 90.0 - clock)


def linkage():
    """Hinge and arbor so that each tooth turns the frame through the swing while it moves half a pitch.

    The hinge stands where the two lines of push cross. How far it must rise is a pair of linear equations: each leg
    keeps its length from the first moment of its push to the last.
    """
    sa, ca = math.sin(math.radians(APART)), math.cos(math.radians(APART))
    steep, flat_ = math.tan(math.radians(APART + LEAN)), math.tan(math.radians(APART - LEAN))
    x = R * sa * (flat_ - steep) / (flat_ + steep)
    middle = (x, R * ca + (x + R * sa) * steep)
    q = PITCH / 4.0
    ends = [(rim_point(-APART - q), rim_point(-APART + q)), (rim_point(APART - q), rim_point(APART + q))]
    rows = []
    for (a, b), sign in zip(ends, (-1.0, 1.0)):
        rows.append((a[0] + b[0] - 2.0 * middle[0], a[1] + b[1] - 2.0 * middle[1],
                     sign * (middle[0] * (b[0] - a[0]) + middle[1] * (b[1] - a[1]))))
    (a, b, e), (c, d, f) = rows
    rise = ((e * d - b * f) / (a * d - b * c), (a * f - e * c) / (a * d - b * c))
    s, c = math.sin(math.radians(HALF)), math.cos(math.radians(HALF))
    arm = (-rise[1] / s, rise[0] / s)         # from the arbor to the hinge, in the middle of the swing
    return (middle[0] - c * arm[0], middle[1] - c * arm[1]), arm


ARBOR, ARM = linkage()


def hinge_at(turned_):
    """The hinge when the frame has turned `turned_` degrees clockwise from the middle."""
    x, y = turn([ARM], -turned_)[0]
    return (ARBOR[0] + x, ARBOR[1] + y)


def far(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


# Each leg's length: from its notch to the hinge at the moment it takes its tooth.
REACH = {-1: far(rim_point(-APART - PITCH / 4.0), hinge_at(-HALF)), 1: far(rim_point(APART - PITCH / 4.0), hinge_at(HALF))}


def tooth_at(side, turned_):
    """Where the tooth held by the left (-1) or right (1) leg is, clockwise from +y, for this turn of the frame."""
    hinge, low, high = hinge_at(turned_), side * APART - 0.9 * PITCH, side * APART + 0.9 * PITCH
    rising = far(rim_point(high), hinge) > far(rim_point(low), hinge)
    for _ in range(40):
        mid = (low + high) / 2.0
        if (far(rim_point(mid), hinge) > REACH[side]) == rising:
            high = mid
        else:
            low = mid
    return (low + high) / 2.0


def heading(side, turned_):
    """Direction of a working leg, from the hinge to its notch, in degrees."""
    hinge, tip = hinge_at(turned_), rim_point(tooth_at(side, turned_))
    return math.degrees(math.atan2(tip[1] - hinge[1], tip[0] - hinge[0]))


def resting(side, turned_):
    """The same while it waits: it keeps, on the frame, the place where it will meet its tooth."""
    take = side * HALF
    return heading(side, take) + take - turned_


def tooth():
    """One tooth, its tip on +y, leaning the way it turns."""
    ahead, behind = DEEP / math.tan(math.radians(54.0)), DEEP / math.tan(math.radians(31.0))
    return [(0.0, R), (-0.06 * DEEP, R), (-behind, R - DEEP), (-behind, R - 1.4 * DEEP), (-ahead, R - 1.4 * DEEP), (-ahead, R - DEEP)]


def notch_block(side):
    """The end of a leg, hinge at the origin and the leg along +x; the tooth's tip sits at (REACH, 0)."""
    way = 1.0 if side > 0 else -1.0           # the push goes away from the hinge on the right, toward it on the left
    up = 1.0                                  # away from the wheel, across the leg
    def at(along, out):
        return (REACH[side] + way * along, side * up * out)
    s, c = math.sin(math.radians(48.0)), math.cos(math.radians(48.0))
    low, wide = 0.4 * NOTCH, 0.5 * NOTCH + 0.35 * arm_width
    return [at(0.0, 0.0), at(-NOTCH * c, NOTCH * s), at(-NOTCH * c, NOTCH * s + 0.4 * wide), at(wide, NOTCH * s + 0.4 * wide),
            at(wide, -0.3 * low), at(-0.35 * low, -0.94 * low)]


def leg(side, level):
    body = capsule((0, 0), (REACH[side], side * (0.5 * NOTCH + 0.25 * arm_width)), arm_width, thickness, level)
    tail = 0.42 * R
    body = body.union(capsule((0, 0), (-tail, 0), arm_width, thickness, level)).union(disc(2.4 * arm_width, thickness, level, -tail))
    body = body.union(flat(notch_block(side), level + thickness))
    body = drill(body, hinge_dia + 2.0 * play)
    hinge = hinge_at(0.0)
    angle = heading(side, 0.0) if side < 0 else resting(side, 0.0)
    return body.rotate((0, 0, 0), (0, 0, 1), angle).translate((hinge[0], hinge[1], 0))


PEG = max(1.6, 0.4 * arm_width)               # the feet of the rests and the pins they lie on


def rest_foot(side):
    """Where a rest touches the outer side of its waiting leg, along and across the leg."""
    along = 0.45 * REACH[side]
    slope = (0.5 * NOTCH + 0.25 * arm_width) / REACH[side]
    return (along, side * (slope * along + 0.5 * arm_width / math.cos(math.atan(slope)) + 0.5 * PEG))


def rest_pin(side):
    """The frame's pin under a rest, along and across the waiting leg."""
    along, across = rest_foot(side)
    return (0.62 * along, across * 0.62 - side * (0.4 * arm_width + 0.5 * PEG + 0.06))


def rest(side, level, foot_level):
    foot = rest_foot(side)
    tip = (1.35 * foot[0], 1.35 * foot[1])
    body = capsule((0, 0), tip, 0.8 * arm_width, thickness, level).union(disc(1.6 * arm_width, thickness, level, *tip))
    body = body.union(disc(1.0 * arm_width + 0.8, thickness, level)).union(disc(PEG, level + thickness - foot_level, foot_level, *foot))
    body = drill(body, hinge_dia + 2.0 * play)
    hinge = hinge_at(0.0)
    return body.rotate((0, 0, 0), (0, 0, 1), resting(side, 0.0)).translate((hinge[0], hinge[1], 0))


def wheel():
    body = disc(2.0 * (R - 1.3 * DEEP), thickness)
    if R > 4.0 * bore + 4.0 * DEEP:
        body = cut_all(body, crossings(1.1 * bore + 2.0, R - 2.6 * DEEP, 5, max(2.0, 0.05 * R), thickness))
    first = tooth_at(-1, 0.0)
    one = flat(tooth(), thickness)
    for k in range(teeth):
        body = body.union(one.rotate((0, 0, 0), (0, 0, 1), -first - PITCH * k))
    return drill(body, bore)


def frame():
    level = 5.0 * LAYER
    hinge = hinge_at(0.0)
    body = capsule(ARBOR, hinge, 1.2 * arm_width, thickness, level).union(disc(bore + 0.9 * arm_width, thickness, level, *ARBOR))
    for side, down in ((-1, 3.0 * LAYER), (1, 4.0 * LAYER)):
        x, y = turn([rest_pin(side)], resting(side, 0.0))[0]
        spot = (hinge[0] + x, hinge[1] + y)
        body = body.union(capsule(hinge, spot, arm_width, thickness, level)).union(disc(PEG, level + 0.5 * thickness - down, down, *spot))
    body = body.union(disc(hinge_dia, level + 0.5 * thickness - LAYER, LAYER, *hinge))
    return drill(body, bore, *ARBOR)


def entry_leg():
    return leg(-1, LAYER)


def exit_leg():
    return leg(1, 2.0 * LAYER)


def entry_rest():
    return rest(-1, 3.0 * LAYER, LAYER)


def exit_rest():
    return rest(1, 4.0 * LAYER, 2.0 * LAYER)


MAKERS = {"wheel": wheel, "frame": frame, "entry_leg": entry_leg, "exit_leg": exit_leg, "entry_rest": entry_rest, "exit_rest": exit_rest}
result = MAKERS.get(target_part, wheel)()
