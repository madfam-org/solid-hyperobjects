"""
Escapement Pallets — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The part of an escapement that stops the escape wheel and lets it go. This is the anchor of a
dead-beat escapement: two pallets on one arbor. Each has a locking face that is an arc about
that arbor, so the wheel stands still while the pendulum swings on, and a short sloping
impulse face on which a tooth pushes the pendulum as it leaves.

The pallets are cut for one wheel. `teeth`, `outer_dia` and `span` must be the wheel's.

Model frame: millimetres, the origin on the pallet arbor's axis on the lower face, +z toward
the viewer, the wheel's axis on -y at `centre distance = (outer_dia / 2) / cos(half span)`.
Seen from +z the wheel turns CLOCKWISE; the entry pallet is on -x. The anchor is drawn at the
middle of its swing.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq
import math


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


teeth = int(PARAM(lambda: teeth, 30))
outer_dia = float(PARAM(lambda: outer_dia, 80.0))
span = int(PARAM(lambda: span, 7))
impulse = float(PARAM(lambda: impulse, 2.0))
lock = float(PARAM(lambda: lock, 0.75))
drop = float(PARAM(lambda: drop, 1.5))
nib_length = float(PARAM(lambda: nib_length, 16.0))
arm_width = float(PARAM(lambda: arm_width, 7.0))
hub_dia = float(PARAM(lambda: hub_dia, 16.0))
bore = float(PARAM(lambda: bore, 3.0))
thickness = float(PARAM(lambda: thickness, 4.0))

R = outer_dia / 2.0
half = math.radians((span + 0.5) * 180.0 / teeth)   # half the angle the pallets embrace
D = R / math.cos(half)                              # wheel axis to pallet arbor
r_mean = R * math.tan(half)                         # arbor to the middle of a pallet
width = R * math.radians(180.0 / teeth - drop)      # a pallet, across the tooth's path
r_far, r_near = r_mean + width / 2.0, r_mean - width / 2.0
start = (impulse - lock) / 2.0                      # anchor angle where an impulse begins


def tip_direction(r):
    """Direction, from the arbor and measured from -y, of the point of the tooth-tip circle
    that is `r` from the arbor."""
    c = (D * D + r * r - R * R) / (2.0 * D * r)
    return math.degrees(math.acos(c))


def at(r, angle, side):
    """The point `r` from the arbor, `angle` degrees from -y toward the pallet's side."""
    a = math.radians(angle)
    return (side * r * math.sin(a), -r * math.cos(a))


def pallet(side):
    """One pallet and its arm. side -1 is the entry pallet, +1 the exit pallet.

    A tooth reaches the entry pallet from outside and the exit pallet from inside, so the
    locking face is the far arc of the one and the near arc of the other. The two corners of
    the impulse face are put where a tooth's tip is when the impulse begins and ends."""
    r_lock, r_let = (r_far, r_near) if side < 0 else (r_near, r_far)
    a_lock = tip_direction(r_lock) + start
    a_let = tip_direction(r_let) + start - impulse
    nib = (
        cq.Workplane("XY")
        .moveTo(*at(r_lock, a_lock, side))
        .lineTo(*at(r_let, a_let, side))
        .threePointArc(at(r_let, a_let + nib_length / 2.0, side), at(r_let, a_let + nib_length, side))
        .lineTo(*at(r_lock, a_lock + nib_length, side))
        .threePointArc(at(r_lock, a_lock + nib_length / 2.0, side), at(r_lock, a_lock, side))
        .close()
        .extrude(thickness)
    )
    # The arm is centred on the pallet's far end, so its lower edge clears the teeth when the
    # anchor has swung three degrees; the manifest's constraint on the arms states that margin. Its
    # end is an arc about the arbor, flush with the pallet's far face.
    lean = min(a_lock, a_let) + nib_length
    arm = (
        cq.Workplane("XY")
        .box(r_far + 1.0, arm_width, thickness, centered=(False, True, False))
        .intersect(cq.Workplane("XY").circle(r_far).extrude(thickness))
        .rotate((0, 0, 0), (0, 0, 1), -90.0 + side * lean)
    )
    return arm.union(nib)


hub = cq.Workplane("XY").circle(hub_dia / 2.0).extrude(thickness)
hole = cq.Workplane("XY").circle(bore / 2.0).extrude(thickness)
result = hub.union(pallet(-1)).union(pallet(1)).cut(hole)
