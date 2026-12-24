"""
Pulley Block — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

An enclosed housing for a cable or rope sheave. Two cheeks cover the sides of the
sheave and a rim guard follows its edge at a fixed gap, open only at the mouth
where the two legs of the cable enter and leave. The Common Denominator Geometry
is the pocket every block shares (the sheave it houses, the gap it keeps around
it and the axle it carries) plus the way the block meets the structure.

Parts (dispatched via `target_part`):
  * "block"       — the hanging block: a lug above the guard with a pivot bore
                    parallel to the axle, so the block swings in a yoke or a shackle.
  * "block_fixed" — the same guard under a mounting plate with a bolt hole at
                    each end, for a beam, a wall or a bench.
  * "block_swivel" — the same guard on a hollow stem that turns in a round bore.
                    The rope comes up through the stem, on the stem's own axis,
                    goes over the sheave and leaves toward +Y at any angle from
                    `exit_up` above horizontal down to straight down.
  * "block_corner" — a quarter-turn redirect on a foot plate, either under the
                    guard (`foot` = rim) or out from the -X cheek (`foot` = cheek).
                    Whole, or one of the two halves (`half`) it splits into at x = 0.

Frame: the axle is on X. On the first two parts the mouth opens toward -Z and the
attachment is at +Z, and the body is a prism along X, so it prints lying on one
cheek. On `block_swivel` the rope comes up along the vertical line y = -pitch/2 and
the stem points to -Z. On `block_corner` one leg runs toward -Y at z = -pitch/2 and
the other toward +Z at y = +pitch/2.

The guard covers the rim wherever the cable does not have to pass. The mouth is
derived, not chosen: with no flare it is just wide enough for two parallel legs
leaving a sheave of the declared diameter (a wrap of 180 degrees or more). A
block that turns the cable less than that (a redirect, a quarter turn) states how
far each leg leans outward from parallel, `flare_a` on the +Y side and `flare_b`
on the -Y side, and the mouth opens by exactly that angle on that side. On
`block_corner` they do the same for its two legs: `flare_a` leans the leg toward +Z
over to +Y, `flare_b` leans the leg toward -Y down to -Z.

Construction: `block` and `block_fixed` are ONE outline (guard circle plus
attachment) extruded across the block width, then cut. Nothing is unioned, so no two
faces ever share a surface, and every cut passes clean through the material it
removes. `block_swivel` and `block_corner` start from one such outline too; the round
stem and collar, and the foot plate with what joins it, are added with a real overlap, and the
sheave pocket is cut last, so it clears whatever was added.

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


SHEAVE_D = float(PARAM(lambda: sheave_d, 90.0))
SHEAVE_W = float(PARAM(lambda: sheave_w, 16.0))
RIM_GAP = float(PARAM(lambda: rim_gap, 4.0))
SIDE_GAP = float(PARAM(lambda: side_gap, 1.5))
WALL = float(PARAM(lambda: wall, 4.0))
AXLE_D = float(PARAM(lambda: axle_d, 8.0))
PIVOT_D = float(PARAM(lambda: pivot_d, 8.0))
LUG_RISE = float(PARAM(lambda: lug_rise, 12.0))
MOUNT_BOLT_D = float(PARAM(lambda: mount_bolt_d, 5.5))
PLATE_T = float(PARAM(lambda: plate_t, 6.0))
FLARE_A = float(PARAM(lambda: flare_a, 0.0))
FLARE_B = float(PARAM(lambda: flare_b, 0.0))
PITCH_D = float(PARAM(lambda: pitch_d, 0.0))
EXIT_UP = float(PARAM(lambda: exit_up, 0.0))
STEM_D = float(PARAM(lambda: stem_d, 16.0))
STEM_BORE = float(PARAM(lambda: stem_bore, 6.0))
STEM_L = float(PARAM(lambda: stem_l, 24.0))
COLLAR_T = float(PARAM(lambda: collar_t, 6.0))
RING_W = float(PARAM(lambda: ring_w, 1.1))
RING_D = float(PARAM(lambda: ring_d, 15.2))
RING_AT = float(PARAM(lambda: ring_at, 20.2))
FOOT = str(PARAM(lambda: foot, "rim")).strip().lower()
FOOT_H = float(PARAM(lambda: foot_h, 0.0))
FOOT_T = float(PARAM(lambda: foot_t, 6.0))
FOOT_BOLT_D = float(PARAM(lambda: foot_bolt_d, 5.5))
FOOT_PA = float(PARAM(lambda: foot_pa, 0.0))
FOOT_PB = float(PARAM(lambda: foot_pb, 40.0))
FOOT_SHIFT = float(PARAM(lambda: foot_shift, 0.0))
FOOT_ACCESS_D = float(PARAM(lambda: foot_access_d, 0.0))
AXLE_TAP_D = float(PARAM(lambda: axle_tap_d, 0.0))
HALF = str(PARAM(lambda: half, "whole")).strip().lower()
HALF_PIN_D = float(PARAM(lambda: half_pin_d, 0.0))
PART = str(PARAM(lambda: target_part, "block"))

EPS = 1.0                                   # through-cut overshoot
AUTO_INSET = 5.0                            # pitch_d = 0: rope centre this far under the rim
SEAT_DROP = 1.0                             # the swivel seat is this far below the guard
# The collar and the post sit off the 0.25 mm grid the sliders move on, so a round face is
# never exactly tangent to a flat one.
LIP = 4.1                                   # the collar stands this far out round the stem
LIP_K = 1.25                                # radius of the rounded lip, in wall thicknesses
POST_K, POST_OFF = 0.35, 0.07               # least half-width of what joins the foot to the block
WEB_IN = 0.9                                # the web under the guard stays inside this much of it
CHEEK_GAP = 4.0                             # least length of the post, cheek to foot plate
PIN_K, PIN_OFF = 2.5, 0.5                   # depth of a dowel hole in each half: in dowels, plus a little
PIN_AT = 0.6                                # the dowels stand this far from the guard's middle to its ends
SHEAVE_R = SHEAVE_D / 2.0
IN_R = SHEAVE_R + RIM_GAP                   # guard inner radius: the rim gap all round
OUT_R = IN_R + WALL
IN_W = SHEAVE_W + 2.0 * SIDE_GAP            # pocket width between the cheeks
OUT_W = IN_W + 2.0 * WALL
# Half-angle of the mouth for two parallel legs, measured from -Z. The chord it
# opens at the guard's inner surface is the sheave diameter plus half the rim gap
# on each side. A leg that leans outward by an angle is tangent to the sheave that
# much further round, so its side of the mouth opens by the same angle.
MOUTH_HALF = math.asin(min(0.999, (SHEAVE_R + RIM_GAP / 2.0) / IN_R))
MOUTH_A = MOUTH_HALF + math.radians(FLARE_A)        # +Y side
MOUTH_B = MOUTH_HALF + math.radians(FLARE_B)        # -Y side
PITCH_R = (PITCH_D if PITCH_D > 0 else SHEAVE_D - 2.0 * AUTO_INSET) / 2.0
LEG_OUT = SHEAVE_R + RIM_GAP / 2.0          # how far a leg's outer side may be from the axle
LEG_IN = 2.0 * PITCH_R - SHEAVE_R - RIM_GAP / 2.0   # and its inner side
SEAT_Z = -(OUT_R + SEAT_DROP)               # the swivel's seat plane
FAR = 2.0 * OUT_R + 10.0                    # outside every body, for the open side of a cut


def on_circle(radius, angle):
    """A point at `angle` from -Z (positive toward +Y) on a circle about the axle, as (y, z)."""
    return (radius * math.sin(angle), -radius * math.cos(angle))


def outline(points_up):
    """Extrude the guard circle plus an attachment outline across the block width.

    `points_up` runs over the top from the +Y side to the -Y side; both ends lie on
    the guard circle, and the circle's lower arc closes the outline.
    """
    wire = cq.Workplane("YZ").moveTo(*points_up[0])
    for kind, *pts in points_up[1:]:
        wire = wire.lineTo(*pts[0]) if kind == "line" else wire.threePointArc(pts[0], pts[1])
    wire = wire.threePointArc((0.0, -OUT_R), points_up[0][0:2]).close()
    return wire.extrude(OUT_W / 2.0, both=True)


def cut_pocket(body):
    """Cut the sheave pocket and the mouth in one tool, between the cheeks only."""
    far = OUT_R + 2.0 * EPS
    top = math.pi + (MOUTH_A - MOUTH_B) / 2.0                 # middle of the guarded arc
    low = (MOUTH_A - MOUTH_B) / 2.0                           # middle of the mouth
    tool = (cq.Workplane("YZ").moveTo(*on_circle(IN_R, MOUTH_A))
            .threePointArc(on_circle(IN_R, top), on_circle(IN_R, -MOUTH_B))
            .lineTo(*on_circle(far, -MOUTH_B))
            .threePointArc(on_circle(far, low), on_circle(far, MOUTH_A))
            .close().extrude(IN_W / 2.0, both=True))
    return body.cut(tool)


def bore_x(body, d, z):
    """A through bore parallel to the axle at height z."""
    tool = (cq.Workplane("XY").cylinder(OUT_W + 2.0 * EPS, d / 2.0)
            .rotate((0, 0, 0), (0, 1, 0), 90).translate((0, 0, z)))
    return body.cut(tool)


def chord_z(half_width):
    """Height at which a vertical line at y = half_width meets the guard circle."""
    return math.sqrt(OUT_R ** 2 - half_width ** 2)


def build_block():
    """Hanging block: a rounded lug with a pivot bore parallel to the axle."""
    lug_r = min(PIVOT_D / 2.0 + max(WALL, 4.0), 0.8 * OUT_R)
    pivot_z = OUT_R + LUG_RISE
    body = outline([
        (lug_r, chord_z(lug_r)),
        ("line", (lug_r, pivot_z)),
        ("arc", (0.0, pivot_z + lug_r), (-lug_r, pivot_z)),
        ("line", (-lug_r, chord_z(lug_r))),
    ])
    body = bore_x(cut_pocket(body), AXLE_D, 0.0)
    return bore_x(body, PIVOT_D, pivot_z)


def build_block_fixed():
    """Fixed block: a mounting plate over the guard with one bolt hole at each end."""
    neck = 0.6 * OUT_R
    tab = 3.0 * MOUNT_BOLT_D
    half = OUT_R + tab
    top = OUT_R + PLATE_T
    body = outline([
        (neck, chord_z(neck)),
        ("line", (neck, OUT_R)),
        ("line", (half, OUT_R)),
        ("line", (half, top)),
        ("line", (-half, top)),
        ("line", (-half, OUT_R)),
        ("line", (-neck, OUT_R)),
        ("line", (-neck, chord_z(neck))),
    ])
    body = bore_x(cut_pocket(body), AXLE_D, 0.0)
    for side in (-1.0, 1.0):
        hole = (cq.Workplane("XY").cylinder(PLATE_T + 2.0 * EPS, MOUNT_BOLT_D / 2.0)
                .translate((0, side * (OUT_R + tab / 2.0), top - PLATE_T / 2.0)))
        body = body.cut(hole)
    return body


def polar(radius, angle):
    """A point at `angle` from +Y (positive toward +Z) on a circle about the axle, as (y, z)."""
    return (radius * math.cos(angle), radius * math.sin(angle))


def prism(points, mid, half):
    """Extrude `points` (a polyline in y, z closed by an arc through `mid`) to x = +/- half."""
    wire = cq.Workplane("YZ").moveTo(*points[0])
    for point in points[1:]:
        wire = wire.lineTo(*point)
    return wire.threePointArc(mid, points[0]).close().extrude(half, both=True)


def cyl_z(d, z0, z1, x=0.0, y=0.0):
    return cq.Workplane("XY").cylinder(z1 - z0, d / 2.0).translate((x, y, (z0 + z1) / 2.0))


def cyl_x(d, x0, x1, y=0.0, z=0.0):
    return (cq.Workplane("XY").cylinder(x1 - x0, d / 2.0)
            .rotate((0, 0, 0), (0, 1, 0), 90).translate(((x0 + x1) / 2.0, y, z)))


def tangent(point, side):
    """Angle at which a line from `point` touches the guard circle (side +1 or -1)."""
    reach = math.hypot(*point)
    return math.atan2(point[1], point[0]) + side * math.acos(min(1.0, OUT_R / reach))


def build_block_swivel():
    """Swivel block: the rope passes up the hollow stem and over the sheave."""
    stem_y = -PITCH_R
    lip_r = STEM_D / 2.0 + LIP
    left, right = stem_y - lip_r - 1.0, max(0.0, stem_y + lip_r + 1.0)
    top = SEAT_Z + COLLAR_T
    corners = [(left, top), (left, SEAT_Z)]
    if math.hypot(left, top) < OUT_R + 0.5:             # a tall collar on a small sheave
        corners = corners[1:]
    a0 = tangent((right, SEAT_Z), 1.0)                  # the cheeks run down on two tangents
    a1 = tangent(corners[0], -1.0)                      # to the collar's corners
    a1 += 2.0 * math.pi * math.ceil((a0 - a1) / (2.0 * math.pi))
    body = prism([polar(OUT_R, a1)] + corners + [(right, SEAT_Z), polar(OUT_R, a0)],
                 polar(OUT_R, (a0 + a1) / 2.0), OUT_W / 2.0)
    body = body.union(cyl_z(2.0 * lip_r, SEAT_Z, top, y=stem_y))
    body = body.union(cyl_z(STEM_D, SEAT_Z - STEM_L, SEAT_Z + COLLAR_T / 2.0, y=stem_y))
    body = body.cut(swivel_pocket())
    body = bore_x(body, AXLE_D, 0.0)
    body = body.cut(cyl_z(STEM_BORE, SEAT_Z - STEM_L - EPS, 0.0, y=stem_y))
    if RING_D < STEM_D - 0.05:                          # groove for an external retaining ring
        z1 = SEAT_Z - RING_AT
        ring = cyl_z(STEM_D + 2.0 * EPS, z1 - RING_W, z1, y=stem_y)
        body = body.cut(ring.cut(cyl_z(RING_D, z1 - RING_W - EPS, z1 + EPS, y=stem_y)))
    return body


def swivel_pocket():
    """The pocket, open from the leg at `exit_up` round to the leg that hangs straight down.

    The guard ends above the outgoing leg in a lip rounded to `lip`, so a rope that swings
    up past `exit_up` bends over a curve and not over an edge.
    """
    up = math.radians(EXIT_UP)
    lip = LIP_K * WALL
    # The lip's round touches the edge of the outgoing leg's lane from above.
    a = math.pi / 2.0 + up - math.acos((LEG_OUT + lip) / (IN_R + lip))
    low = 2.0 * math.pi - math.acos(LEG_IN / IN_R)
    out, along = (math.cos(a), math.sin(a)), (math.sin(a), -math.cos(a))

    def nose(turn, beyond=0.0):
        rise = IN_R + lip * (1.0 - math.cos(turn)) + beyond
        run = lip * math.sin(turn)
        return (rise * out[0] + run * along[0], rise * out[1] + run * along[1])

    end = nose(math.pi / 2.0, FAR)
    side = max(FAR, end[0]) + EPS
    drop = SEAT_Z - STEM_L - FAR
    wire = (cq.Workplane("YZ").moveTo(*nose(0.0))
            .threePointArc(nose(math.pi / 4.0), nose(math.pi / 2.0)))
    for point in (end, (end[0], 2.0 * FAR), (side, 2.0 * FAR), (side, drop), (LEG_IN, drop),
                  polar(IN_R, low)):
        wire = wire.lineTo(*point)
    return (wire.threePointArc(polar(IN_R, (a + low) / 2.0), nose(0.0)).close()
            .extrude(IN_W / 2.0, both=True))


def corner_guard():
    """The corner's guard as (middle, half its arc), angles about the axle from +Y."""
    a, b = math.radians(FLARE_A), math.radians(FLARE_B)
    return (b - a) / 2.0 - math.pi / 4.0, math.pi / 4.0 + math.acos(LEG_OUT / IN_R) - (a + b) / 2.0


def corner_pocket(body):
    """Cut the pocket of the quarter turn: the guard keeps the outer corner, both legs are open.

    A leg that leans outward turns its side of the pocket about the axle by the same angle.
    """
    s = math.sqrt(IN_R ** 2 - LEG_OUT ** 2)
    a, b = math.radians(FLARE_A), math.radians(FLARE_B)
    points = [(LEG_OUT * math.sin(b) - s * math.cos(b), -s * math.sin(b) - LEG_OUT * math.cos(b)),
              (-FAR, -lane_depth(-FAR)), (-FAR, FAR),
              ((LEG_OUT + FAR * math.sin(a)) / math.cos(a), FAR),
              (LEG_OUT * math.cos(a) + s * math.sin(a), s * math.cos(a) - LEG_OUT * math.sin(a))]
    return body.cut(prism(points, polar(IN_R, corner_guard()[0]), IN_W / 2.0))


def lane_depth(y):
    """How far below the axle the lane of the corner's -Y leg reaches at `y`."""
    b = math.radians(FLARE_B)
    return (LEG_OUT - y * math.sin(b)) / math.cos(b)


def foot_holes():
    """Hole centres (along the axle or up, along Y); a pitch of 0 gives one row."""
    rows = (0.0,) if FOOT_PA <= 0 else (-FOOT_PA / 2.0, FOOT_PA / 2.0)
    cols = (0.0,) if FOOT_PB <= 0 else (-FOOT_PB / 2.0, FOOT_PB / 2.0)
    return [(a, FOOT_SHIFT + b) for a in rows for b in cols]


def between(pitch):
    """Half of the room between two bolt heads `pitch` apart; under one hole's width, none."""
    room = pitch / 2.0 - FOOT_BOLT_D
    return room if room > FOOT_BOLT_D - 1e-6 else 0.0


def foot_height(block):
    """`foot_h`, or for 0 the height that leaves two hole diameters over the plate for the bolt heads."""
    return FOOT_H if FOOT_H > 0 else block + FOOT_T + 2.0 * FOOT_BOLT_D


def foot_plate(half_a, half_y):
    """Half sizes of the plate: one hole diameter past the holes, and 1 mm past what stands on it."""
    return (max(FOOT_PA / 2.0 + FOOT_BOLT_D, half_a + 1.0),
            max(FOOT_PB / 2.0 + FOOT_BOLT_D, half_y + 1.0))


def build_corner_rim():
    """Quarter turn over a foot plate under the guard: underside at z = -height."""
    # A leg that leans down comes nearest the plate at its -Y edge; the automatic height clears it.
    edge = FOOT_SHIFT - max(FOOT_PB / 2.0 + FOOT_BOLT_D, POST_K * OUT_R + POST_OFF + 1.0)
    height = foot_height(max(OUT_R, lane_depth(edge)))
    if height - FOOT_T < OUT_R + 2.0:
        raise ValueError("foot = rim: foot_h - foot_t must be at least "
                         "sheave_d/2 + rim_gap + wall + 2")
    # One web joins the plate to the guard. It stands between the bolt heads: between the two
    # columns, as wide as the block, or between the two rows, as long as the plate.
    full = OUT_W / 2.0
    half_x, half_y = full, between(FOOT_PB)
    row_x = min(full, between(FOOT_PA))
    row_y = max(FOOT_PB / 2.0 + FOOT_BOLT_D - 1.0, POST_K * OUT_R + POST_OFF)
    if half_y == 0.0 or (row_x == full and row_y > half_y):
        half_x, half_y = row_x, row_y
    plate_x, plate_y = foot_plate(half_x, half_y)
    if height - FOOT_T < lane_depth(FOOT_SHIFT - plate_y) + 2.0:
        raise ValueError("foot = rim: the leg toward -Y leans into the foot plate; raise foot_h, "
                         "lower flare_b or move the foot toward +Y")
    y0 = max(FOOT_SHIFT - half_y, -WEB_IN * OUT_R)
    y1 = min(FOOT_SHIFT + half_y, WEB_IN * OUT_R)
    b = math.radians(FLARE_B)                           # where the lane leaves the guard
    lane_end = LEG_OUT * math.sin(b) - math.sqrt(OUT_R ** 2 - LEG_OUT ** 2) * math.cos(b)
    if half_x < (IN_W + WALL) / 2.0 and y1 < lane_end + WALL:
        raise ValueError("foot = rim: the web misses the guard beside the lane of the -Y leg; move "
                         "the foot toward +Y, lower flare_b or widen foot_pb")
    base = -height + FOOT_T / 2.0                       # the web ends inside the plate
    if half_x == full:                                  # flush with the cheeks: one outline
        body = prism([(y0, -chord_z(y0)), (y0, base), (y1, base), (y1, -chord_z(y1))],
                     (0.0, OUT_R), full)
    else:
        top = -0.3 * OUT_R                              # inside the guard's circle all along
        body = cyl_x(2.0 * OUT_R, -full, full).union(
            cq.Workplane("XY").box(2.0 * half_x, y1 - y0, top - base)
            .translate((0, (y0 + y1) / 2.0, (top + base) / 2.0)))
    body = body.union(cq.Workplane("XY").box(2.0 * plate_x, 2.0 * plate_y, FOOT_T)
                      .translate((0, FOOT_SHIFT, -height + FOOT_T / 2.0)))
    body = bore_x(corner_pocket(body), AXLE_D, 0.0)
    for x, y in foot_holes():
        body = body.cut(cyl_z(FOOT_BOLT_D, -height - EPS, -height + FOOT_T + EPS, x=x, y=y))
    return body


def build_corner_cheek():
    """Quarter turn beside a foot plate on the -X side: underside at x = -height."""
    side = OUT_W / 2.0
    height = foot_height(side)
    post = height - FOOT_T - side                       # clear length, plate to cheek
    if post < CHEEK_GAP:
        raise ValueError("foot = cheek: foot_h - foot_t must be at least "
                         "sheave_w/2 + side_gap + wall + 4")
    # One post joins the plate to the cheek, between the two rows of bolt heads or between
    # the two columns, whichever leaves it larger.
    least = max(AXLE_D / 2.0 + WALL + 0.5, POST_K * OUT_R) + POST_OFF
    options = [(between(FOOT_PA), max(FOOT_PB / 2.0 + FOOT_BOLT_D - 1.0, least)),
               (max(FOOT_PA / 2.0 + FOOT_BOLT_D - 1.0, least), between(FOOT_PB))]
    half_z, half_y = max(options, key=lambda o: o[0] * o[1])
    plate_z, plate_y = foot_plate(half_z, half_y)
    x0, x1 = -height + FOOT_T / 2.0, -side + WALL / 2.0
    body = cyl_x(2.0 * OUT_R, -side, side)
    body = body.union(cq.Workplane("XY").box(x1 - x0, 2.0 * half_y, 2.0 * half_z)
                      .translate(((x0 + x1) / 2.0, FOOT_SHIFT, 0)))
    body = body.union(cq.Workplane("XY").box(FOOT_T, 2.0 * plate_y, 2.0 * plate_z)
                      .translate((-height + FOOT_T / 2.0, FOOT_SHIFT, 0)))
    # The axle enters from +X and stops behind the cheek, clear of the plate.
    body = corner_pocket(body).cut(cyl_x(AXLE_D, -side - min(WALL, post / 2.0), side + EPS))
    if AXLE_TAP_D > 0:                                  # on through the post and the plate, for the axle's thread
        if AXLE_TAP_D > AXLE_D - 1.0:
            raise ValueError("axle_tap_d must be at least 1 mm under axle_d: the axle seats on the step")
        body = body.cut(cyl_x(AXLE_TAP_D, -height - EPS, -side))
    for z, y in foot_holes():
        body = body.cut(cyl_x(FOOT_BOLT_D, -height - EPS, -height + FOOT_T + EPS, y=y, z=z))
        if FOOT_ACCESS_D > 0:                           # the same hole, wider, through the cheek over it
            reach = math.hypot(y, z)
            if FOOT_ACCESS_D > 2.0 * FOOT_BOLT_D - 1.0:
                raise ValueError("foot_access_d must be at most 2 x foot_bolt_d - 1, or it cuts the post")
            if reach + FOOT_ACCESS_D / 2.0 > IN_R or reach - FOOT_ACCESS_D / 2.0 < AXLE_D / 2.0 + 2.0:
                raise ValueError("foot_access_d: every access hole has to open inside the sheave pocket, "
                                 "between the axle and the guard; change foot_pa, foot_pb or foot_shift")
            body = body.cut(cyl_x(FOOT_ACCESS_D, -side - EPS, -IN_W / 2.0 + EPS, y=y, z=z))
    return body


def corner_half(body):
    """One of the two halves the corner block splits into at x = 0, with a hole for each dowel in the guard."""
    if HALF not in ("minus_x", "plus_x"):
        return body
    keep = -1.0 if HALF == "minus_x" else 1.0
    body = body.cut(cq.Workplane("XY").box(2.0 * FAR, 4.0 * FAR, 4.0 * FAR).translate((-keep * FAR, 0, 0)))
    if HALF_PIN_D > 0:
        if HALF_PIN_D > WALL - 2.0:
            raise ValueError("half_pin_d must leave 1 mm of guard on both sides of the dowel: at most wall - 2")
        middle, reach = corner_guard()
        deep = min(PIN_K * HALF_PIN_D + PIN_OFF, OUT_W / 2.0 - 2.0)
        for turn in (-PIN_AT, PIN_AT):
            y, z = polar((IN_R + OUT_R) / 2.0, middle + turn * reach)
            body = body.cut(cyl_x(HALF_PIN_D, min(keep * deep, -keep * EPS), max(keep * deep, -keep * EPS), y=y, z=z))
    return body


if PART == "block_fixed":
    result = build_block_fixed()
elif PART == "block_swivel":
    result = build_block_swivel()
elif PART == "block_corner":
    result = corner_half(build_corner_cheek() if FOOT == "cheek" else build_corner_rim())
else:
    result = build_block()
