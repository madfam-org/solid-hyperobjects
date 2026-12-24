"""
Electric Balance — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The first electric watches turned the old order round. Here the train does not push the balance:
the balance pushes the train. A coil on its rim passes between magnets, a contact lets the
battery's current through for an instant at each swing, and the balance is kicked on its way. Its
pin rocks a lever whose two pallets push a saw-toothed wheel half a tooth with each swing.

Parts:
  - coil_balance: a rim with a flat coil on one side and a weight on the other
  - drive_roller: its pin rocks the lever at each swing
  - index_lever: a fork at one end and two pushing pallets at the other
  - index_wheel: the first wheel of the train: one tooth for each full beat
  - field_yoke: two pairs of poles on an iron clamp, with room for the coil
  - contact_spring: a pin under the balance touches it once in each swing

Model frame: millimetres, +z toward the viewer, every part where it works and at its height: the
lever's axis at the origin with the fork along +y, the index wheel below it, the balance above it
with its coil at rest between the magnets. The lever is drawn in the middle of its swing.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write electric-balance`.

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


target_part = str(PARAM(lambda: target_part, "coil_balance"))
teeth = int(PARAM(lambda: teeth, 30))
wheel_dia = float(PARAM(lambda: wheel_dia, 46))
swing = float(PARAM(lambda: swing, 13))
fork_length = float(PARAM(lambda: fork_length, 38))
lift = float(PARAM(lambda: lift, 54))
pin_dia = float(PARAM(lambda: pin_dia, 3.6))
play = float(PARAM(lambda: play, 0.25))
thickness = float(PARAM(lambda: thickness, 2.4))
balance_dia = float(PARAM(lambda: balance_dia, 84))
rim = float(PARAM(lambda: rim, 4))
gap = float(PARAM(lambda: gap, 1))
bore = float(PARAM(lambda: bore, 3))

# inline-parts: clock_levers clock_wheels

R = wheel_dia / 2.0
STEP = 360.0 / teeth
HALF = math.radians(swing / 2.0)
DEPTH = min(0.17 * R, 0.8 * 2.0 * math.pi * R / teeth)               # of the saw teeth
WANT = max(46.0, math.degrees(math.atan((DEPTH + 0.35 + play) / (HALF * R))))   # so far apart, the pallets go in and out by a whole tooth
COUNT = min(int(math.ceil((2.0 * WANT) / STEP - 0.5)), int(150.0 / STEP - 0.5))
SPAN = (COUNT + 0.5) * STEP / 2.0                                    # half the angle between the pallets, on the wheel
AWAY = R / math.cos(math.radians(SPAN))                              # from the lever's axis to the wheel's
ARM = R * math.tan(math.radians(SPAN))                               # from the lever's axis to each pallet
GUARD = 0.5 * thickness
FORK = {"length": fork_length, "swing": swing, "lift": lift, "pin": pin_dia, "play": play, "thickness": thickness, "width": 3.4 * pin_dia, "guard": GUARD}
SIZES = fork_sizes(FORK)
STAFF = SIZES["centre"]                                              # height of the balance staff over the lever's axis
TABLE = max(1.5, 0.5 * thickness)
UPPER = thickness + play + TABLE                                     # top of the roller
CONTACT = max(2.0, 0.7 * thickness)                                  # room for the contact spring
RIM_Z = UPPER + CONTACT                                              # underside of the balance
ROUND = SIZES["reach"] + 0.5 * pin_dia + 1.5 + 1.2 * rim             # the contact pin's circle
COIL = 0.24 * balance_dia                                            # length of the coil, along the rim
OUT = balance_dia / 2.0


def spot(radius, degrees, x=0.0, y=0.0):
    a = math.radians(degrees)
    return (x + radius * math.cos(a), y + radius * math.sin(a))


def index_wheel():
    """It turns clockwise. From each point a long slope goes down to the foot of the next one."""
    points = []
    first = 90.0 + SPAN - 0.92 * STEP                                # the left pallet, at the bottom of its swing, stands at the foot of a slope
    for k in range(teeth):
        a = first + STEP * k
        points += [spot(R, a - 0.03 * STEP), spot(R, a), spot(R - DEPTH, a + 0.92 * STEP)]
    return drill(flat(points, thickness), bore).translate((0, -AWAY, 0))


def wedge(side):
    """A pushing pallet, upright toward the steep faces and slanted on the other side. It is laid out where it goes
    deepest, at one end of the swing, and then turned back to the middle."""
    a = 90.0 + side * SPAN
    out = R - 0.92 * DEPTH + 0.1                                      # its point is this far from the wheel's axis
    wide, high = 0.55 * STEP, 0.9 * DEPTH
    lean = 0.02 * STEP + (57.3 * HALF * high / R if side < 0 else 0.0)       # the right one swings toward the next steep face
    points = [spot(out, a - 0.02 * STEP), spot(out + 1.9 * high + 1.0, a - lean), spot(out + 1.9 * high + 1.0, a - lean - wide), spot(out + high, a - wide), spot(out, a - 0.06 * STEP)]
    c, s = math.cos(HALF), -side * math.sin(HALF)
    return [(x * c - (y - AWAY) * s, x * s + (y - AWAY) * c) for x, y in points]


def index_lever():
    hub = bore + 3.4
    body = disc(1.25 * hub, thickness).union(lever_fork(FORK, 0.0))
    wide = max(min(0.13 * fork_length, 0.16 * ARM), 2.0)
    for side in (1.0, -1.0):
        points = wedge(side)
        x, y = (points[1][0] + points[2][0]) / 2.0, (points[1][1] + points[2][1]) / 2.0
        knee = (x + side * -0.2 * wide, y + 0.35 * wide)
        body = body.union(flat(points, thickness)).union(capsule((0.0, 0.0), knee, wide, thickness))
    return drill(body, bore)


def drive_roller():
    return double_roller(FORK, bore, TABLE).translate((0, STAFF, 0))


def coil_balance():
    """The coil lies on the rim's upper side, at +y; the weight across from it balances it."""
    hub = max(bore + 4.0, 0.1 * balance_dia)
    body = tube(balance_dia, balance_dia - 2.0 * rim, rim)
    body = body.union(cq.Workplane("XY").box(1.1 * rim, balance_dia - rim, 0.7 * rim, centered=(True, True, False)))
    body = body.union(cq.Workplane("XY").box(balance_dia - rim, 1.1 * rim, 0.7 * rim, centered=(True, True, False))).union(disc(hub, rim))
    y = OUT - 0.5 * rim - 0.32 * COIL
    long_, wide = COIL, 0.64 * COIL + rim
    coil = capsule((-(long_ - wide) / 2.0 - 0.01, y), ((long_ - wide) / 2.0 + 0.01, y), wide, rim) if long_ > wide else disc(wide, rim, 0.0, 0.0, y)
    open_ = 0.36 * wide
    coil = coil.cut(disc(open_, rim + 2.0, -1.0, 0.0, y))
    body = body.cut(disc(open_, rim + 2.0, -1.0, 0.0, y)).union(coil)
    body = body.union(disc(0.3 * COIL + rim, rim, 0.0, 0.0, -y)).intersect(disc(balance_dia, rim))
    x0, y0 = spot(ROUND, 20.0)
    body = body.union(disc(0.45 * rim, 0.7 * CONTACT + 0.5, -0.7 * CONTACT, x0, y0)).union(capsule((0.0, 0.0), (x0, y0), 0.8 * rim, 0.5 * rim))
    return drill(body, bore).translate((0, STAFF, RIM_Z))


def field_yoke():
    """A clamp of iron open toward the staff, with two magnets above the coil and two below."""
    room = rim + 2.0 * gap
    pole, iron = 0.3 * rim + 1.5, max(1.6, 0.5 * rim)
    y0, y1 = OUT - 0.9 * COIL, OUT + 1.5 * gap
    half = 0.62 * COIL
    low = RIM_Z - gap - pole - iron
    whole = 2.0 * (pole + iron) + room
    body = cq.Workplane("XY").box(2.0 * half, y1 + iron - y0, whole, centered=(True, False, False)).translate((0, y0, low))
    body = body.cut(cq.Workplane("XY").box(2.0 * half + 2.0, y1 - y0 + 1.0, whole - 2.0 * iron, centered=(True, False, False)).translate((0, y0 - 1.0, low + iron)))
    d = min(0.5 * COIL, 0.9 * half)
    for x in (-0.5 * half, 0.5 * half):
        for z in (low + iron - 0.2, RIM_Z + rim + gap):
            body = body.union(disc(d, pole + 0.2, z, x, (y0 + y1) / 2.0))
    for s in (-1.0, 1.0):                                            # ears for its screws
        ear = cq.Workplane("XY").box(2.2 * rim + 1.0, 2.0 * rim, 0.9 * iron, centered=(True, False, False)).translate((s * (half + 1.1 * rim - 0.5), y1 + 0.3 * iron, low + 0.05 * iron))
        body = body.union(ear).cut(disc(0.7 * rim, 3.0 * iron, low - iron, s * (half + 1.1 * rim), y1 + 0.3 * iron + rim))
    return body.translate((0, STAFF, 0))


def contact_spring():
    """It comes in from the side, and its end stands in the way of the pin under the balance."""
    z = RIM_Z - 0.55 * CONTACT
    high = 0.35 * CONTACT
    x0, y0 = spot(ROUND, -28.0)
    far = max(OUT + 1.6 * rim, x0 + 8.0)
    blade = max(0.5, 0.12 * rim)
    body = capsule((x0, y0), (far, y0 - 0.12 * far), blade, high, z)
    block = disc(2.0 * rim, high + 0.6 * CONTACT, z - 0.6 * CONTACT, far + 0.6 * rim, y0 - 0.12 * far)
    return drill(body.union(block), 0.7 * rim, far + 0.6 * rim, y0 - 0.12 * far).translate((0, STAFF, 0))


MAKERS = {"coil_balance": coil_balance, "drive_roller": drive_roller, "index_lever": index_lever, "index_wheel": index_wheel, "field_yoke": field_yoke, "contact_spring": contact_spring}
result = MAKERS.get(target_part, coil_balance)()
