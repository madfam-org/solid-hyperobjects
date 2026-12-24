"""
Lever Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement in nearly every mechanical watch: a wheel with club-shaped teeth, a lever with two
pallets, and the roller on the balance that the lever drives. The wheel and the pallets share the
push between them, the locking faces lean so that the wheel itself holds the lever still, and for
most of its swing the balance touches nothing. The pallets are computed from the wheel, the lift,
the lock, the drop and the draw, and the fork from the balance's own angle of lift. It is drawn
about ten times the size of a watch's.

Parts:
  - wheel: the wheel, with club teeth
  - lever: the lever: two pallets, the fork and the guard finger
  - roller: the roller on the balance staff, with its impulse pin

Model frame: millimetres, +z toward the viewer, every part on its own arbor: the wheel's origin is
on its axis on the lower face, the lever's on the pallet arbor on the lower face with the fork
toward +y, or turned from it by `bend`, the roller's on the balance staff at the level of the
lever's lower face with the pin toward -y. The wheel turns clockwise seen from +z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write lever-escapement`.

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
outer_dia = float(PARAM(lambda: outer_dia, 80))
tooth_width = float(PARAM(lambda: tooth_width, 4.0))
tooth_height = float(PARAM(lambda: tooth_height, 11))
rim_width = float(PARAM(lambda: rim_width, 4))
swing = float(PARAM(lambda: swing, 10))
lock = float(PARAM(lambda: lock, 1.75))
tooth_lift = float(PARAM(lambda: tooth_lift, 3.0))
drop = float(PARAM(lambda: drop, 1.5))
draw = float(PARAM(lambda: draw, 13))
balance_lift = float(PARAM(lambda: balance_lift, 52))
stone_length = float(PARAM(lambda: stone_length, 14))
fork_length = float(PARAM(lambda: fork_length, 56))
bend = float(PARAM(lambda: bend, 0))
arm_width = float(PARAM(lambda: arm_width, 6))
pin_dia = float(PARAM(lambda: pin_dia, 4))
play = float(PARAM(lambda: play, 0.4))
hub_dia = float(PARAM(lambda: hub_dia, 8))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_levers

HALF = 2.5 * 180.0 / teeth                    # half the angle the pallets embrace, in tooth angles
R = outer_dia / 2.0
D = R / math.cos(math.radians(HALF))          # wheel axis to lever arbor
STONE = 180.0 / teeth - tooth_width - drop    # a pallet, as an angle of the wheel
HEEL = R + R * math.tan(math.radians(HALF)) * math.radians(tooth_lift)
FORK = {"length": fork_length, "swing": swing, "lift": balance_lift, "pin": pin_dia, "play": play,
        "thickness": thickness, "width": 0.24 * fork_length, "guard": 0.6 * thickness}


def wheel_points():
    """One club tooth: a face that falls back 24 degrees, a sloping end, and a hollow behind the
    end where the pallet comes down."""
    root = R - tooth_height
    lean = math.tan(math.radians(24.0)) * tooth_height
    foot = math.degrees(math.atan2(lean, root))
    base = foot + math.degrees(0.36 * tooth_height / root)
    neck = polar(HEEL - 0.2 * tooth_height, tooth_width)
    waist = polar(HEEL - 0.55 * tooth_height, tooth_width + 0.36 * (base - tooth_width))
    tooth = [polar(root, foot), (R, 0.0), polar(HEEL, tooth_width), neck, waist, polar(root, base)]
    gap = 360.0 / teeth + foot - base
    return repeat(tooth + [polar(root, base + gap * k / 3.0) for k in (1, 2)], teeth)


def on_lever(radius, angle, lift):
    """Where a point of the wheel's plane falls on the lever when the lever has turned `lift`."""
    x, y = polar(radius, 90.0 + angle)
    return turn([(x, y - D)], lift)[0]


def stones():
    """The two pallets as four-sided slabs: [lock corner, let-off corner, back, back], entry first."""
    out = []
    for side in (1.0, -1.0):
        rest = side * swing / 2.0
        corner = on_lever(R, side * HALF, side * lock - rest)
        leave = on_lever(HEEL, side * HALF - STONE, rest)
        away = math.degrees(math.atan2(corner[1], corner[0])) - side * 90.0 - draw
        dx, dy = polar(stone_length, away)
        out.append([corner, leave, (leave[0] + dx, leave[1] + dy), (corner[0] + dx, corner[1] + dy)])
    return out


def wheel():
    body = flat(wheel_points(), thickness)
    body = cut_all(body, crossings(hub_dia / 2.0 + 1.0, R - tooth_height - rim_width, 4, 0.9 * rim_width, thickness))
    return drill(body, bore)


def arms():
    """For each pallet the points its arm runs through: the hub, an elbow, and the pallet's middle.

    Both bends stand clear of the wheel by half an arm, the lever's own swing and a little more."""
    dip = math.sin(math.radians(swing / 2.0))
    air = 0.8 + 0.018 * R
    out = []
    for side, (a, b, c, d) in zip((1.0, -1.0), stones()):
        x, y = polar(1.0, 90.0 + side * HALF / 2.0)
        far = HEEL + arm_width / 2.0 + air + D * abs(x) * dip
        reach = (arm_width / 2.0 + air + (HEEL - R) + 2.0 * R * math.sin(math.radians(HALF)) * dip) / stone_length
        hold = tuple((a[i] + b[i]) / 2.0 * (1.0 - reach) + (c[i] + d[i]) / 2.0 * reach for i in (0, 1))
        out.append([(0.0, 0.0), (far * x, far * y - D), hold])
    return out


def lever():
    body = disc(hub_dia, thickness).union(lever_fork(FORK, 0.0).rotate((0, 0, 0), (0, 0, 1), bend))
    for slab, (hub, elbow, hold) in zip(stones(), arms()):
        body = body.union(capsule(hub, elbow, arm_width, thickness)).union(capsule(elbow, hold, arm_width, thickness))
        body = body.union(flat(slab, thickness))
    return drill(body, bore)


def roller():
    return double_roller(FORK, bore, thickness)


MAKERS = {"wheel": wheel, "lever": lever, "roller": roller}
result = MAKERS.get(target_part, wheel)()
