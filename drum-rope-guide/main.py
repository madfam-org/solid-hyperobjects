"""
Drum Rope Guide — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The ring that rides on a grooved rope drum and lays the rope in its groove. A rib
inside the ring sits in the empty turns of the groove like the thread of a nut; a rod
parallel to the axis keeps the ring from turning, so each turn of the drum moves it by
one pitch, and the slot the rope leaves through is always in front of the groove the
rope is leaving. The Common Denominator Geometry is the pair every such guide shares:
the drum's helix (diameter, pitch, depth, hand) and the rod that stops the turning.

Parts (dispatched via `target_part`): one ring, split on a plane through the axis so it
can be put on a drum that already has its flanges. The halves meet on two lugs, one
bolt through each. The joint lies at `joint_angle` (0: along X).
  * "half_plain" — the half before the joint (at 0, the -Y side), with the ear that
                   slides on the rod.
  * "half_slot"  — the half past the joint (at 0, the +Y side), with the exit slot.

Frame: the drum axis is Z, and the groove is the right-hand helix of `cable-spool`:
it climbs one pitch toward +Z for each turn from +X toward +Y. The ring stands on
Z = 0. The wound rope is on its +Z side and the empty groove on its -Z side. The rope
leaves the drum at the angle `slot_angle` (from +X toward +Y, as every angle here), at
the height SLOT_Z, square to the radius there and on the side where the angle falls.

Inside, from below: a plain bore that clears the land of the drum, with one full turn
of rib standing in the groove; above it a wider bore that clears the wound rope. The
step between the two climbs with the rope in four stairs, so the rib keeps wall behind
it all the way round to the slot.

Construction: the ring is drawn with its joint along X and turned to `joint_angle` at
the end, so SLOT_AT and ROD_AT are measured from the joint. Ring and lugs are ONE outline extruded; the ear and the rib are added
with a real overlap; the bores, the slot and the holes are cut; the half is cut out of
the whole last, so the rib and the stairs always meet across the joint.

Sandbox contract (apps/api/services/engine/cq_runner.py):
  - `cq` and `math` are pre-injected globals.
  - Manifest parameters are injected as BARE globals; read them through PARAM()
    so the script also runs standalone with any subset of them.
  - Assign the final solid to a top-level name `result`.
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


DRUM_D = float(PARAM(lambda: drum_d, 70.0))
CABLE_D = float(PARAM(lambda: cable_d, 5.0))
GROOVE_PITCH = float(PARAM(lambda: groove_pitch, 5.5))
GROOVE_DEPTH = float(PARAM(lambda: groove_depth, 1.75))
RING_W = float(PARAM(lambda: ring_w, 18.0))
WALL = float(PARAM(lambda: wall, 6.0))
RUN_CLR = float(PARAM(lambda: run_clr, 0.3))
SLOT_ANGLE = float(PARAM(lambda: slot_angle, 110.0))
EXIT_R = float(PARAM(lambda: exit_r, 3.0))
ROD_D = float(PARAM(lambda: rod_d, 10.0))
ROD_R = float(PARAM(lambda: rod_r, 60.0))
ROD_ANGLE = float(PARAM(lambda: rod_angle, 270.0))
JOINT_ANGLE = float(PARAM(lambda: joint_angle, 0.0))
JOINT_BOLT_D = float(PARAM(lambda: joint_bolt_d, 4.5))
PART = str(PARAM(lambda: target_part, "half_plain"))

EPS = 1.0                                   # through-cut overshoot
SLOT_AT = (SLOT_ANGLE - JOINT_ANGLE) % 360.0            # slot and rod, from the joint
ROD_AT = (ROD_ANGLE - JOINT_ANGLE) % 360.0
DRUM_R = DRUM_D / 2.0                       # bottom of the groove
GROOVE_R = min(0.53 * CABLE_D, 0.49 * GROOVE_PITCH)     # the groove of cable-spool
RIB_R = GROOVE_R - RUN_CLR                  # the rib leaves the clearance all round
RIB_C = DRUM_R + GROOVE_R                   # radius of the groove's centre line
LAND_BORE = DRUM_R + GROOVE_DEPTH + RUN_CLR     # lower bore, over the land of the drum
ROPE_BORE = DRUM_R + CABLE_D + RUN_CLR          # upper bore, over the wound rope
OUT_R = ROPE_BORE + WALL
RIB_FOOT = RIB_R + 0.5                      # height at which the rib's centre line starts
RIB_LAG = 72.0                              # the rib ends this many degrees before the rope leaves
SLOT_Z = RIB_FOOT + GROOVE_PITCH * (1.0 + RIB_LAG / 360.0)  # the rope's centre in the slot
ROPE_CLEAR = CABLE_D / 2.0 + RUN_CLR
SLOT_H = ROPE_CLEAR + 0.25                  # half height; the quarter is for the rope's climb
# The rope leaves on a straight line, so the slot has to reach round to where the inner
# edge of that line passes the outside of the ring.
SWEEP = math.degrees(math.acos((DRUM_R - RUN_CLR) / OUT_R))
SLOT_FROM = SLOT_AT - SWEEP - 6.0
SLOT_TO = SLOT_AT + 8.0
LUG_T = 1.2 * JOINT_BOLT_D + 2.0            # each lug, measured from the joint
BOLT_X = OUT_R + JOINT_BOLT_D + 1.0         # a bolt head clears the ring by about 1 mm
LUG_X = BOLT_X + JOINT_BOLT_D + 1.0
ROD_BORE = ROD_D + 2.0 * RUN_CLR
EYE_R = ROD_BORE / 2.0 + 4.0                # ear wall round the rod
FAR = LUG_X + ROD_R + EYE_R + 10.0          # outside every body


def turned(shape, degrees):
    return shape.rotate((0, 0, 0), (0, 0, 1), degrees)


def ring_blank():
    """The ring with its two lugs, as one outline on the joint plane y = 0."""
    x = math.sqrt(OUT_R ** 2 - LUG_T ** 2)
    return (cq.Workplane("XY").moveTo(LUG_X, -LUG_T).lineTo(LUG_X, LUG_T).lineTo(x, LUG_T)
            .threePointArc((0.0, OUT_R), (-x, LUG_T))
            .lineTo(-LUG_X, LUG_T).lineTo(-LUG_X, -LUG_T).lineTo(-x, -LUG_T)
            .threePointArc((0.0, -OUT_R), (x, -LUG_T)).close().extrude(RING_W))


def ear():
    """The ear on the rod; it starts inside the wall and stands 1 mm in from both faces."""
    start = OUT_R - 0.6 * WALL
    shape = (cq.Workplane("XY", origin=(0, 0, 1.0)).moveTo(start, -EYE_R).lineTo(ROD_R, -EYE_R)
             .threePointArc((ROD_R + EYE_R, 0.0), (ROD_R, EYE_R)).lineTo(start, EYE_R)
             .close().extrude(RING_W - 2.0))
    return turned(shape, ROD_AT)


def rib():
    """One turn of round rib on the drum's helix, ending short of the slot."""
    path = cq.Workplane(obj=cq.Wire.makeHelix(GROOVE_PITCH, GROOVE_PITCH, RIB_C))
    climb = GROOVE_PITCH / (2.0 * math.pi * RIB_C)
    plane = cq.Plane(origin=(RIB_C, 0, 0), xDir=(1, 0, 0), normal=(0, 1, climb))
    tool = cq.Workplane(plane).circle(RIB_R).sweep(path, isFrenet=True)
    return turned(tool.translate((0, 0, RIB_FOOT)), SLOT_AT - RIB_LAG)


def sector(wire, start, span):
    """Revolve a (radius, z) wire about the axis from `start` through `span` degrees."""
    return turned(wire.close().revolve(span, (0, 0, 0), (0, 1, 0)), start)


def rope_stairs():
    """The upper bore. Each quarter turn starts just under the wound rope there."""
    tools = []
    for k in range(4):
        # How far round from the exit the rope is where this stair begins.
        round_by = max(0.0, 90.0 * k - (SLOT_AT - SLOT_FROM))
        z = SLOT_Z + GROOVE_PITCH * round_by / 360.0 - ROPE_CLEAR
        if z > RING_W - 0.2:
            continue
        r = ROPE_BORE + 0.1 * k             # a tenth apart, so no two stairs share a wall
        lead = 1.3 * k if k < 3 else 0.0
        box = (cq.Workplane("XZ").moveTo(DRUM_R - 1.0, z).lineTo(r, z)
               .lineTo(r, RING_W + EPS).lineTo(DRUM_R - 1.0, RING_W + EPS))
        tools.append(sector(box, SLOT_FROM - lead, 90.0 * (k + 1) + lead))
    return tools


def slot():
    """The exit slot, with its four outer edges rounded to `exit_r`."""
    e, s = EXIT_R, math.sqrt(0.5)
    r0, r1 = OUT_R - 0.8 * e, OUT_R + 0.2 * e           # the round leaves the ring at an angle
    far = OUT_R + e + EPS
    wire = (cq.Workplane("XZ").moveTo(DRUM_R - 1.0, -SLOT_H).lineTo(r0, -SLOT_H)
            .threePointArc((r0 + e * s, -SLOT_H - e * (1.0 - s)), (r1, -SLOT_H - e))
            .lineTo(far, -SLOT_H - e).lineTo(far, SLOT_H + e).lineTo(r1, SLOT_H + e)
            .threePointArc((r0 + e * s, SLOT_H + e * (1.0 - s)), (r0, SLOT_H))
            .lineTo(DRUM_R - 1.0, SLOT_H))
    start = SLOT_FROM + 0.9
    tools = [sector(wire, start, SLOT_TO - start)]
    for angle, side in ((start, -1.0), (SLOT_TO, 1.0)):
        end = (cq.Workplane("XY", origin=(0, 0, -SLOT_H)).moveTo(r0, -side).lineTo(r0, 0.0)
               .threePointArc((r0 + e * s, side * e * (1.0 - s)), (r1, side * e))
               .lineTo(far, side * e).lineTo(far, -side).close().extrude(2.0 * SLOT_H))
        tools.append(turned(end, angle))
    return [t.translate((0, 0, SLOT_Z)) for t in tools]


def build(side):
    """The half on the `side` of the joint (+1: slot, -1: ear)."""
    body = ring_blank()
    if side < 0:
        body = body.union(ear())
    body = body.cut(cq.Workplane("XY").cylinder(RING_W + 2.0 * EPS, LAND_BORE)
                    .translate((0, 0, RING_W / 2.0)))
    body = body.union(rib())
    for tool in rope_stairs() + (slot() if side > 0 else []):
        body = body.cut(tool)
    for x in (-BOLT_X, BOLT_X):
        body = body.cut(cq.Workplane("XY").cylinder(2.0 * (LUG_T + EPS), JOINT_BOLT_D / 2.0)
                        .rotate((0, 0, 0), (1, 0, 0), 90).translate((x, 0, RING_W / 2.0)))
    if side < 0:
        a = math.radians(ROD_AT)
        body = body.cut(cq.Workplane("XY").cylinder(RING_W + 2.0 * EPS, ROD_BORE / 2.0)
                        .translate((ROD_R * math.cos(a), ROD_R * math.sin(a), RING_W / 2.0)))
    other = (cq.Workplane("XY").box(2.0 * FAR, FAR, RING_W + 4.0 * EPS)
             .translate((0, -side * FAR / 2.0, RING_W / 2.0)))
    body = body.cut(other)
    return turned(body, JOINT_ANGLE) if JOINT_ANGLE % 360.0 else body


result = build(1.0 if PART == "half_slot" else -1.0)
