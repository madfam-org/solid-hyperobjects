"""
Twin-Post Frame — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The two fixed members that hold a pair of parallel posts standing: a floor base
with a socket for each post, and a crossbar that ties their tops. Together with
two posts they make a freestanding portal: a rack, a stand, a gantry, a rail
for clothes or tools. The Common Denominator Geometry is what both members
share: the section of the post and the distance between the two.

Parts (dispatched via `target_part`):
  * "base"     — two rails joined by a rear and a front member. Each rail has a
                 socket the post stands in and a bolt hole up through its floor;
                 four holes at the corners take levelling feet.
  * "base_ledged" — the same base with a low ledge along its front, below the
                 top of the rails: a seat for what must stand lower than the
                 base and just in front of it (hinge blocks of a folding
                 platform, a kick plate, a skirting). Two seats on the ledge,
                 each a pair of holes, sit symmetric about the centre.
  * "crossbar" — a bar across the two post tops, with a bolt hole down into
                 each and, optionally, a shallow pocket that caps the post.
                 With the arm mount on, two blind holes in its front face take
                 the bolts of a hanging accessory: an arm, a sign, a hook rail.

With the rear seats on, either base carries one or two rectangular patterns of
four blind holes in the top of the rear member, for what bolts down behind the
posts: a drive, a ballast box, a controller.

With `tube_t` above 0 the members are hollow, as if welded from rectangular
tube with that wall: one connected bore runs through the rails and the cross
members of the base and comes out at the rear end of both rails; the crossbar's
bore is open at both ends. The ledge stays solid. With `collar_h` above 0 a
collar stands round each post on top of its rail and braces it higher up; with
`collar_screw_d` above 0 it takes eight clamping screws that press the post
against its walls, and `socket_depth` can then be 0: no pocket in the rail. With
`mid_member` on, a third cross member joins the rails between the rear and the
front ones. With `rear_gap` above 0 the rear member is two members with an open
slot between them. `bolt_access_d` opens the top wall of the hollow crossbar over
each post bolt.

Frame, base: the floor is Z = 0, the two posts stand at X = -spacing/2 and
+spacing/2 on the line Y = 0, the rear of the base is toward -Y. Frame,
crossbar: its underside is Z = 0 and the posts meet it on the same two points.

Construction: the base is ONE outline (the outer rectangle with the windows
between the rails as inner wires) extruded once, then cut. The ledged base
extrudes the outline one ledge deeper and cuts the block above the ledge away. The crossbar is a
box, cut. The hollow of the base is ONE outline too (the windows grown by the
wall are its inner wires), so its bores join without a seam. Only the collars
are unioned: each is a box that starts up to 1 mm inside the rail. Each socket and
each cap is a blind pocket open to one face and the hollow is open at the rear,
so no body holds a sealed void.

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


def as_bool(v):
    return str(v).strip().lower() in ("1", "true", "yes", "on")


SPACING = float(PARAM(lambda: spacing, 600.0))
POST_W = float(PARAM(lambda: post_w, 50.0))
POST_D = float(PARAM(lambda: post_d, 50.0))
FIT = float(PARAM(lambda: fit, 0.6))
BOLT_D = float(PARAM(lambda: bolt_d, 8.5))
BASE_DEPTH = float(PARAM(lambda: base_depth, 500.0))
POST_Y = float(PARAM(lambda: post_y, 200.0))
RAIL_MARGIN = float(PARAM(lambda: rail_margin, 20.0))
RAIL_H = float(PARAM(lambda: rail_h, 50.0))
REAR_D = float(PARAM(lambda: rear_d, 100.0))
REAR_GAP = float(PARAM(lambda: rear_gap, 0.0))
FRONT_D = float(PARAM(lambda: front_d, 60.0))
SOCKET_DEPTH = float(PARAM(lambda: socket_depth, 10.0))
FOOT_BOLT_D = float(PARAM(lambda: foot_bolt_d, 8.5))
BAR_H = float(PARAM(lambda: bar_h, 50.0))
BAR_MARGIN = float(PARAM(lambda: bar_margin, 6.0))
CAP_DEPTH = float(PARAM(lambda: cap_depth, 5.0))
BOLT_ACCESS_D = float(PARAM(lambda: bolt_access_d, 0.0))
ARM_MOUNT = as_bool(PARAM(lambda: arm_mount, False))
ARM_BOLT_SPAN = float(PARAM(lambda: arm_bolt_span, 60.0))
ARM_HOLE_D = float(PARAM(lambda: arm_hole_d, 6.8))
ARM_MOUNT_DROP = float(PARAM(lambda: arm_mount_drop, 30.0))
LEDGE_H = float(PARAM(lambda: ledge_h, 15.0))
LEDGE_D = float(PARAM(lambda: ledge_d, 70.0))
LEDGE_SEAT_SPAN = float(PARAM(lambda: ledge_seat_span, 400.0))
LEDGE_SEAT_PITCH = float(PARAM(lambda: ledge_seat_pitch, 25.0))
LEDGE_SEAT_Y = float(PARAM(lambda: ledge_seat_y, 50.0))
LEDGE_HOLE_D = float(PARAM(lambda: ledge_hole_d, 5.0))
REAR_SEATS = as_bool(PARAM(lambda: rear_seats, False))
REAR_SEAT_X = float(PARAM(lambda: rear_seat_x, 150.0))
REAR_SEAT_PX = float(PARAM(lambda: rear_seat_px, 60.0))
REAR_SEAT_PY = float(PARAM(lambda: rear_seat_py, 60.0))
REAR_HOLE_D = float(PARAM(lambda: rear_hole_d, 6.8))
TUBE_T = float(PARAM(lambda: tube_t, 0.0))
COLLAR_H = float(PARAM(lambda: collar_h, 0.0))
COLLAR_T = float(PARAM(lambda: collar_t, 8.0))
COLLAR_SCREW_D = float(PARAM(lambda: collar_screw_d, 0.0))
MID_MEMBER = as_bool(PARAM(lambda: mid_member, False))
MID_Y = float(PARAM(lambda: mid_y, 70.0))
MID_D = float(PARAM(lambda: mid_d, 60.0))
PART = str(PARAM(lambda: target_part, "base"))

EPS = 1.0                                   # through-cut overshoot
POSTS = (-SPACING / 2.0, SPACING / 2.0)
HOLLOW = TUBE_T > 0.2


def box(x, y, z, cx=0.0, cy=0.0, cz=0.0):
    return cq.Workplane("XY").box(x, y, z).translate((cx, cy, cz))


def holes_z(points, d, z0, z1):
    """Vertical cylinders at (x, y) points from z0 to z1."""
    return (cq.Workplane("XY").pushPoints(points).circle(d / 2.0)
            .extrude(z1 - z0).translate((0, 0, z0)))


def post_pockets(z0, z1):
    """A pocket per post, the post section plus the fit, between two heights."""
    pocket = None
    for px in POSTS:
        p = box(POST_W + 2.0 * FIT, POST_D + 2.0 * FIT, z1 - z0, cx=px, cz=(z0 + z1) / 2.0)
        pocket = p if pocket is None else pocket.union(p)
    return pocket


def windows(y_rear, y_front):
    """(y0, y1) of each opening between the rails, rear to front."""
    y0, y1 = y_rear + REAR_D, y_front - FRONT_D
    slot = []
    if REAR_GAP > 0.5:                       # the slot that makes the rear member two
        middle = y_rear + REAR_D / 2.0
        slot = [(middle - REAR_GAP / 2.0, middle + REAR_GAP / 2.0)]
    if MID_MEMBER:
        return slot + [(y0, MID_Y - MID_D / 2.0), (MID_Y + MID_D / 2.0, y1)]
    return slot + [(y0, y1)]


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def base_bore(span, win_w, y_rear, y_front):
    """The hollow of the base: a bore along each rail, open at the rear, joined by one in each cross member."""
    xo, xi = span / 2.0 - TUBE_T, win_w / 2.0 + TUBE_T
    mouth, back = y_rear - EPS, y_rear + TUBE_T
    bore = cq.Workplane("XY").polyline([
        (-xo, mouth), (-xi, mouth), (-xi, back), (xi, back), (xi, mouth), (xo, mouth),
        (xo, y_front - TUBE_T), (-xo, y_front - TUBE_T)]).close()
    for y0, y1 in windows(y_rear, y_front):  # the wall round each window stays
        bore = bore.polyline(rect(-xi, xi, y0 - TUBE_T, y1 + TUBE_T)).close()
    return bore.extrude(RAIL_H - 2.0 * TUBE_T).translate((0, 0, TUBE_T))


def pocket_depth(depth, height):
    """A blind pocket stops 2 mm short of the far face, or of the bore behind a hollow member's wall."""
    return min(depth, max(TUBE_T - 2.0, TUBE_T / 2.0)) if HOLLOW else min(depth, height - 2.0)


def collar_screws(px, z0, z1):
    """Holes through the four walls of the collar at `px`, two in each, a quarter of the post either side of its axis.

    The rear and the outboard walls have theirs near the top, the front and the inboard walls near the foot,
    so that each pair of facing walls holds the post at two heights."""
    out = 1.0 if px > 0 else -1.0
    low, high = z0 + COLLAR_SCREW_D + 4.0, z1 - COLLAR_SCREW_D - 4.0
    reach = COLLAR_T + 2.0 * EPS             # from inside the pocket to outside the collar
    tool = None
    for along_x, side, z in ((False, -1.0, high), (False, 1.0, low), (True, out, high), (True, -out, low)):
        size, across = (POST_W, POST_D) if along_x else (POST_D, POST_W)
        for s in (-1.0, 1.0):
            hole = (cq.Workplane("YZ").circle(COLLAR_SCREW_D / 2.0).extrude(reach)
                    .translate((size / 2.0 + FIT - EPS, s * across / 4.0, z))
                    .rotate((0, 0, 0), (0, 0, 1), {(True, 1.0): 0, (False, 1.0): 90, (True, -1.0): 180, (False, -1.0): 270}[along_x, side])
                    .translate((px, 0, 0)))
            tool = hole if tool is None else tool.union(hole)
    return tool


def build_base(ledged=False):
    rail_w = POST_W + 2.0 * RAIL_MARGIN
    span = SPACING + rail_w
    y_rear, y_front = -POST_Y, BASE_DEPTH - POST_Y
    ledge_d = LEDGE_D if ledged else 0.0
    ledge_h = min(LEDGE_H, RAIL_H - 2.0)
    mid_y = (y_rear + y_front + ledge_d) / 2.0
    win_w = SPACING - rail_w                 # the window between the rails
    win_d = BASE_DEPTH - REAR_D - FRONT_D
    outline = cq.Workplane("XY").center(0, mid_y).rect(span, BASE_DEPTH + ledge_d)
    if win_w > 1.0 and win_d > 1.0:
        for y0, y1 in windows(y_rear, y_front):
            outline = outline.moveTo(0, (y0 + y1) / 2.0 - mid_y).rect(win_w, y1 - y0)
    base = outline.extrude(RAIL_H)
    if ledged:                               # cut the block above the ledge away, clean through three faces
        base = base.cut(box(span + 2.0 * EPS, ledge_d + EPS, RAIL_H - ledge_h + EPS,
                            cy=y_front + (ledge_d + EPS) / 2.0, cz=ledge_h + (RAIL_H - ledge_h + EPS) / 2.0))
        seats = [(sx * LEDGE_SEAT_SPAN / 2.0 + sp * LEDGE_SEAT_PITCH / 2.0, y_front + LEDGE_SEAT_Y)
                 for sx in (-1.0, 1.0) for sp in (-1.0, 1.0)]
        base = base.cut(holes_z(seats, LEDGE_HOLE_D, -EPS, ledge_h + EPS))
    if REAR_SEATS:                           # blind holes in the top of the rear member
        reach = min(20.0, RAIL_H / 2.0 if HOLLOW else RAIL_H - 3.0)     # hollow: through the wall, into the bore
        centres = (-REAR_SEAT_X, REAR_SEAT_X) if REAR_SEAT_X > 0.5 else (0.0,)
        pts = [(cx + sx * REAR_SEAT_PX / 2.0, y_rear + REAR_D / 2.0 + sy * REAR_SEAT_PY / 2.0)
               for cx in centres for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]
        base = base.cut(holes_z(pts, REAR_HOLE_D, RAIL_H - reach, RAIL_H + EPS))
    if HOLLOW:
        base = base.cut(base_bore(span, win_w, y_rear, y_front))
    rise = COLLAR_H if COLLAR_H > 0.5 else 0.0
    if rise:                                 # a block round each post, rooted in the rail's top wall; the pocket opens it
        root = min(1.0, TUBE_T / 2.0) if HOLLOW else 1.0
        for px in POSTS:
            base = base.union(box(POST_W + 2.0 * (FIT + COLLAR_T), POST_D + 2.0 * (FIT + COLLAR_T), rise + root,
                                  cx=px, cz=RAIL_H + (rise - root) / 2.0))
    depth = pocket_depth(SOCKET_DEPTH, RAIL_H)
    if depth > 0.0 or rise:                  # at 0 the post stands on the rail, held by the collar alone
        base = base.cut(post_pockets(RAIL_H - depth, RAIL_H + rise + EPS))
    if rise and COLLAR_SCREW_D > 0.0:
        for px in POSTS:
            base = base.cut(collar_screws(px, RAIL_H, RAIL_H + rise))
    base = base.cut(holes_z([(px, 0.0) for px in POSTS], BOLT_D, -EPS, RAIL_H + EPS))
    inset = max(10.0, FOOT_BOLT_D, TUBE_T + FOOT_BOLT_D / 2.0 + 1.0 if HOLLOW else 0.0)    # clear of the end wall
    fx = span / 2.0 - rail_w / 2.0           # on the rail centre line, clear of the socket in Y
    feet = [(sx * fx, y) for sx in (-1.0, 1.0) for y in (y_rear + inset, y_front - inset)]
    return base.cut(holes_z(feet, FOOT_BOLT_D, -EPS, RAIL_H + EPS))


def build_crossbar():
    length = SPACING + POST_W + 2.0 * BAR_MARGIN
    depth = POST_D + 2.0 * BAR_MARGIN
    bar = box(length, depth, BAR_H, cz=BAR_H / 2.0)
    if HOLLOW:
        bar = bar.cut(box(length + 2.0 * EPS, depth - 2.0 * TUBE_T, BAR_H - 2.0 * TUBE_T, cz=BAR_H / 2.0))
    cap = pocket_depth(CAP_DEPTH, BAR_H)
    if cap > 0.2 and BAR_MARGIN >= 1.0:
        bar = bar.cut(post_pockets(-EPS, cap))
    bar = bar.cut(holes_z([(px, 0.0) for px in POSTS], BOLT_D, -EPS, BAR_H + EPS))
    if HOLLOW and BOLT_ACCESS_D > BOLT_D:    # through the top wall only, into the bore
        bar = bar.cut(holes_z([(px, 0.0) for px in POSTS], BOLT_ACCESS_D, BAR_H - TUBE_T - EPS, BAR_H + EPS))
    if ARM_MOUNT:                            # two blind holes in the front face (+Y), open to it
        reach = min(20.0, depth / 2.0 if HOLLOW else depth - 3.0)
        z = BAR_H - ARM_MOUNT_DROP
        for sx in (-1.0, 1.0):
            hole = (cq.Workplane("XZ").circle(ARM_HOLE_D / 2.0).extrude(reach + EPS)     # XZ extrudes toward -Y
                    .translate((sx * ARM_BOLT_SPAN / 2.0, depth / 2.0 + EPS, z)))
            bar = bar.cut(hole)
    return bar


BUILDERS = {"base": build_base, "base_ledged": lambda: build_base(ledged=True), "crossbar": build_crossbar}
result = BUILDERS.get(PART, build_base)()
