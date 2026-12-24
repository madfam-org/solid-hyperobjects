"""
Hinge Lock Plate — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Two flat plates that make a hinge rigid at two angles with one pull pin on each
side: for a folding bench, a table, a ramp or a platform. One plate stands on
what the hinge is fixed to, the other is bolted along the side edge of what
folds. Both turn on the hinge pin. The Common Denominator Geometry is the lock
circle they share: the pivot, the radius `lock_r` and the angle `lock_a`.

Parts (dispatched via `target_part`):
  * "fixed_plate" — the plate that stands still: the pivot bore, two lock holes
                    `swing` degrees apart on the lock circle, and a foot flange
                    that bolts down behind the hinge. Optionally two bolt
                    holes round each lock hole (`keeper_bolt_d`), for a cover,
                    a keeper or a switch behind it.
  * "swing_arm"   — the arm that turns with the folded panel: the pivot bore,
                    one lock hole, and a tail with a row of bolt holes. The
                    lock hole can be larger than the plate's (`arm_lock_d`),
                    for the body of a spring plunger.

A pin through the arm and the first hole of the plate holds the panel down;
through the second, folded.

Frame, both parts: the hinge axis is X through the origin and the plates lie in
the YZ plane. The hinged panel lies toward +Y when it is down; folding turns +Y
toward +Z. The fixed plate runs from X = 0 to `plate_t` and its foot reaches on
toward +X; the arm runs from X = -`arm_gap` - `arm_t` to -`arm_gap`, with the
panel beyond it, toward -X. The arm is drawn with the panel down. `hand` = left
is the mirror image, X for -X. The two parts sit in each other's frame as
assembled.

The face the foot stands on is Z = `foot_z`, from Y = -`foot_start` back; it may
be above the hinge axis or below it. Neither plate reaches into it: the fixed
plate is trimmed there, and the arm is trimmed by all that passes over it while
it turns: at every angle of the swing it stays 2 mm above that face and 1 mm in
front of its edge.

Construction: each profile is the convex outline round a few circles, one wire of
tangent lines and arcs, extruded along X and cut. Each circle is a hole plus one
hole radius and 4 mm, so every hole has that much material. The foot flange is
the only union, a box that starts inside the plate.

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


HAND = str(PARAM(lambda: hand, "right"))
PIVOT_D = float(PARAM(lambda: pivot_d, 8.0))
LOCK_D = float(PARAM(lambda: lock_d, 10.0))
ARM_LOCK_D = float(PARAM(lambda: arm_lock_d, 0.0))
LOCK_R = float(PARAM(lambda: lock_r, 90.0))
LOCK_A = float(PARAM(lambda: lock_a, 45.0))
SWING = float(PARAM(lambda: swing, 90.0))
PLATE_T = float(PARAM(lambda: plate_t, 6.0))
FOOT_Z = float(PARAM(lambda: foot_z, -40.0))
FOOT_START = float(PARAM(lambda: foot_start, 10.0))
FOOT_L = float(PARAM(lambda: foot_l, 120.0))
FOOT_W = float(PARAM(lambda: foot_w, 40.0))
FOOT_T = float(PARAM(lambda: foot_t, 6.0))
FOOT_BOLTS = int(round(float(PARAM(lambda: foot_bolts, 3))))
FOOT_BOLT_D = float(PARAM(lambda: foot_bolt_d, 8.5))
KEEPER_BOLT_D = float(PARAM(lambda: keeper_bolt_d, 0.0))
KEEPER_BOLT_R = float(PARAM(lambda: keeper_bolt_r, 17.0))
ARM_T = float(PARAM(lambda: arm_t, 6.0))
ARM_GAP = float(PARAM(lambda: arm_gap, 1.0))
SIDE_BOLTS = int(round(float(PARAM(lambda: side_bolts, 3))))
SIDE_BOLT_D = float(PARAM(lambda: side_bolt_d, 6.5))
SIDE_BOLT_FIRST = float(PARAM(lambda: side_bolt_first, 60.0))
SIDE_BOLT_PITCH = float(PARAM(lambda: side_bolt_pitch, 40.0))
SIDE_BOLT_Z = float(PARAM(lambda: side_bolt_z, 0.0))
PART = str(PARAM(lambda: target_part, "fixed_plate"))

EPS = 1.0                                   # through-cut overshoot
BORE_CLR = 0.4                              # running clearance of the pivot bore on its pin, on the diameter
LAND = 4.0                                  # material round a hole, beyond one hole radius
FOLD_CLR = 2.0                              # the arm stays this far above the face the foot stands on, at every angle
FAR = 2000.0                                # reach of a trimming cut, past any plate
SIDE = -1.0 if HAND == "left" else 1.0      # +1 puts the foot toward +X
EYE = PIVOT_D + LAND                        # radius of the pivot eye: hole radius + hole radius + 4
LOCK_EYE = LOCK_D + LAND
ARM_HOLE = ARM_LOCK_D if ARM_LOCK_D > 0.0 else LOCK_D      # the arm's lock hole; 0 = the plate's


def on_circle(deg):
    """(y, z) on the lock circle, `deg` above +Y."""
    a = math.radians(deg)
    return (LOCK_R * math.cos(a), LOCK_R * math.sin(a))


def outline(circles):
    """The convex outline round circles (y, z, r) as pieces (start, mid or None, end); r = 0 is a corner.

    The outline touches circle i in every direction u where c_i.u + r_i is the largest;
    it changes circle where two of those are equal, along their common tangent."""
    turn = 2.0 * math.pi
    stops = []
    for i, (yi, zi, ri) in enumerate(circles):
        for yj, zj, rj in circles[i + 1:]:
            d = math.hypot(yj - yi, zj - zi)
            if d > abs(ri - rj) + 1e-9:
                base, half = math.atan2(zj - zi, yj - yi), math.acos((ri - rj) / d)
                stops += [(base + half) % turn, (base - half) % turn]
    stops.sort()
    spans = []                              # (circle, from, to), one per stretch of directions
    for k, a in enumerate(stops):
        b = stops[k + 1] if k + 1 < len(stops) else stops[0] + turn
        if b - a < 1e-9:
            continue
        m = (a + b) / 2.0
        top = max(range(len(circles)), key=lambda i: circles[i][0] * math.cos(m) + circles[i][1] * math.sin(m) + circles[i][2])
        if spans and spans[-1][0] == top:
            spans[-1] = (top, spans[-1][1], b)
        else:
            spans.append((top, a, b))
    if len(spans) > 1 and spans[0][0] == spans[-1][0]:
        spans[0] = (spans[0][0], spans.pop()[1] - turn, spans[0][2])

    def at(i, a):
        y, z, r = circles[i]
        return (y + r * math.cos(a), z + r * math.sin(a))

    pieces = []
    for k, (i, a, b) in enumerate(spans):
        if circles[i][2] > 0.0:
            pieces.append((at(i, a), at(i, (a + b) / 2.0), at(i, b)))
        j, c = spans[(k + 1) % len(spans)][:2]
        pieces.append((at(i, b), None, at(j, c)))
    return [p for p in pieces if math.dist(p[0], p[2]) > 1e-6]


def slab(circles, x0, x1):
    """The outline round `circles` extruded from x0 to x1."""
    pieces = outline(circles)
    wp = cq.Workplane("YZ").moveTo(*pieces[0][0])
    for _, mid, end in pieces[:-1]:
        wp = wp.threePointArc(mid, end) if mid else wp.lineTo(*end)
    _, mid, _ = pieces[-1]
    if mid:
        wp = wp.threePointArc(mid, pieces[0][0])
    return wp.close().extrude(x1 - x0).translate((x0, 0, 0))


def block(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0)
            .translate(((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0)))


def hole_x(d, y, z, x0, x1):
    """A cylinder along X at (y, z), through a plate that runs from x0 to x1."""
    return cq.Workplane("YZ").circle(d / 2.0).extrude(x1 - x0 + 2.0 * EPS).translate((x0 - EPS, y, z))


def stand(x0, x1):
    """What the foot stands on: everything behind the pivot eye and below the foot."""
    return block(x0 - EPS, x1 + EPS, -FAR, -(EYE + 1.0), -FAR, FOOT_Z)


def swept_stand(x0, x1):
    """Everything the stand, FOLD_CLR higher, passes through while the arm turns, seen from the arm.

    Seen from the arm the stand turns the other way, by -`swing`. Its front face runs down from the point
    nearest to the pivot; that point draws an arc. What is left of the arm is clear at every angle."""
    front, top = -(EYE + 1.0), FOOT_Z + FOLD_CLR

    def turned(y, z, part=1.0):
        a = -math.radians(SWING) * part
        return (y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a))

    near = (front, min(top, 0.0))            # on the front face, level with the pivot or as high as the face goes
    wp = (cq.Workplane("YZ").moveTo(front, -FAR).lineTo(*near)
          .threePointArc(turned(*near, 0.5), turned(*near)))
    if top > 0.0:
        wp = wp.lineTo(*turned(front, top))
    for y, z, part in ((-FAR, top, 1.0), (-FAR, -FAR, 1.0), (-FAR, -FAR, 0.5), (-FAR, -FAR, 0.0)):
        wp = wp.lineTo(*turned(y, z, part))
    return wp.close().extrude(x1 - x0 + 2.0 * EPS).translate((x0 - EPS, 0, 0))


def sided(x0, x1):
    """An X range drawn for the right hand, on the side `hand` asks for."""
    return (x0, x1) if SIDE > 0 else (-x1, -x0)


def build_fixed_plate():
    x0, x1 = sided(0.0, PLATE_T)
    rear = -(FOOT_START + FOOT_L)
    trimmed = FOOT_Z > -EYE                  # the face stands higher than the bottom of the pivot eye
    low = FOOT_Z - (EPS if trimmed else 0.0)
    corners = [(rear, low, 0.0), (rear, FOOT_Z + FOOT_T + PLATE_T, 0.0)]
    if not trimmed:
        corners.append((-FOOT_START, low, 0.0))
    locks = [on_circle(LOCK_A), on_circle(LOCK_A + SWING)]
    plate = slab([(0.0, 0.0, EYE)] + [(y, z, LOCK_EYE) for y, z in locks] + corners, x0, x1)
    if trimmed:
        plate = plate.cut(stand(x0, x1))
    fx0, fx1 = sided(PLATE_T / 2.0, FOOT_W)
    plate = plate.union(block(fx0, fx1, rear, -FOOT_START, FOOT_Z, FOOT_Z + FOOT_T))
    plate = plate.cut(hole_x(PIVOT_D + BORE_CLR, 0.0, 0.0, x0, x1))
    for y, z in locks:
        plate = plate.cut(hole_x(LOCK_D, y, z, x0, x1))
    if KEEPER_BOLT_D > 0.0:                  # two holes round each lock hole, 60 degrees either side of the pivot's direction
        for a in (LOCK_A, LOCK_A + SWING):
            y, z = on_circle(a)
            for side in (-60.0, 60.0):
                b = math.radians(a + 180.0 + side)
                plate = plate.cut(hole_x(KEEPER_BOLT_D, y + KEEPER_BOLT_R * math.cos(b), z + KEEPER_BOLT_R * math.sin(b), x0, x1))
    n = max(1, FOOT_BOLTS)                   # the foot is cut in n equal lengths with a hole in the middle of each
    bx = SIDE * (PLATE_T + FOOT_W) / 2.0
    pts = [(bx, -FOOT_START - (i + 0.5) * FOOT_L / n) for i in range(n)]
    return plate.cut(cq.Workplane("XY").pushPoints(pts).circle(FOOT_BOLT_D / 2.0)
                     .extrude(FOOT_T + 2.0 * EPS).translate((0, 0, FOOT_Z - EPS)))


def build_swing_arm():
    x0, x1 = sided(-ARM_GAP - ARM_T, -ARM_GAP)
    row = [(SIDE_BOLT_FIRST + i * SIDE_BOLT_PITCH, -SIDE_BOLT_Z) for i in range(max(2, SIDE_BOLTS))]
    ly, lz = on_circle(LOCK_A)
    land = SIDE_BOLT_D + LAND
    arm = slab([(0.0, 0.0, EYE), (ly, lz, ARM_HOLE + LAND), row[0] + (land,), row[-1] + (land,)], x0, x1)
    arm = arm.cut(swept_stand(x0, x1))
    arm = arm.cut(hole_x(PIVOT_D + BORE_CLR, 0.0, 0.0, x0, x1)).cut(hole_x(ARM_HOLE, ly, lz, x0, x1))
    for y, z in row:
        arm = arm.cut(hole_x(SIDE_BOLT_D, y, z, x0, x1))
    return arm


BUILDERS = {"fixed_plate": build_fixed_plate, "swing_arm": build_swing_arm}
result = BUILDERS.get(PART, build_fixed_plate)()
