"""
Drum Shell — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The shell of a drum with the bearing edge its head rests on: straight, tapered or goblet, in
one piece, as staves glued side by side, or as rings stacked on each other.

Model frame, shared by the percussion cartridges of this commons: z = 0 is the plane where
the head bears, +z points to the player, and the shell hangs below it, down to
z = -shell_height. The axis of the drum is the z axis. Depths are measured down from z = 0.

One profile makes everything. The wall is that profile turned about the axis; a stave is a
sector of the wall and a ring is a slice of it, each with a tongue on one side and a groove
on the other. The tongue follows the middle of the wall, so it also works on a curved one.
`drum-shell.graph.json` is the same model as a node graph.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "shell"))  # shell | stave | ring

head_diameter = float(PARAM(lambda: head_diameter, 180.0))
shell_height = float(PARAM(lambda: shell_height, 165.0))
shell_wall = float(PARAM(lambda: shell_wall, 10.0))
taper = float(PARAM(lambda: taper, 30.0))
belly = float(PARAM(lambda: belly, 0.0))
goblet = bool(PARAM(lambda: goblet, False))
waist_diameter = float(PARAM(lambda: waist_diameter, 110.0))
waist_depth = float(PARAM(lambda: waist_depth, 95.0))

crest_radius = float(PARAM(lambda: crest_radius, 1.5))
crest_offset = float(PARAM(lambda: crest_offset, 3.0))
edge_inner_depth = float(PARAM(lambda: edge_inner_depth, 6.0))
edge_outer_depth = float(PARAM(lambda: edge_outer_depth, 3.0))
second_edge = bool(PARAM(lambda: second_edge, False))
floor_thickness = float(PARAM(lambda: floor_thickness, 0.0))

rod_count = int(PARAM(lambda: rod_count, 4))
lug_hole_diameter = float(PARAM(lambda: lug_hole_diameter, 5.0))
lug_hole_depth = float(PARAM(lambda: lug_hole_depth, 60.0))
lug_hole_spacing = float(PARAM(lambda: lug_hole_spacing, 0.0))
vent_diameter = float(PARAM(lambda: vent_diameter, 0.0))
cross_hole_diameter = float(PARAM(lambda: cross_hole_diameter, 0.0))
cross_hole_depth = float(PARAM(lambda: cross_hole_depth, 60.0))

stave_count = int(PARAM(lambda: stave_count, 12))
ring_count = int(PARAM(lambda: ring_count, 2))
ring_number = int(PARAM(lambda: ring_number, 1))
tongue_width = float(PARAM(lambda: tongue_width, 3.0))
tongue_depth = float(PARAM(lambda: tongue_depth, 4.0))
joint_clearance = float(PARAM(lambda: joint_clearance, 0.15))

DEGREES = 57.29577951308232  # in one radian
COS30 = 0.8660254037844386

# ── The outer face ───────────────────────────────────────────────────────────
head_r = head_diameter / 2.0
foot_r = head_r - taper / 2.0
waist_r = waist_diameter / 2.0
# Straight collars hold the edges (and the floor): the curve runs between them.
collar = max(edge_inner_depth, edge_outer_depth) + 1.0
foot_collar = max(collar, floor_thickness + 1.0)
body_end = shell_height - foot_collar
# Twelve steps above this depth, eight below it.
break_depth = waist_depth if goblet else collar + 0.6 * (body_end - collar)


def outer_radius(depth):
    """Outside radius of the wall at a depth below the head."""
    d = min(max(depth, collar), body_end)
    if not goblet:
        s = (d - collar) / (body_end - collar)
        return head_r + (foot_r - head_r) * s + 2.0 * belly * s * (1.0 - s)
    if d <= waist_depth:
        s = (d - collar) / (waist_depth - collar)
        return (head_r + (waist_r - head_r) * s * s * (3.0 - 2.0 * s)
                + 2.0 * belly * s * (1.0 - s))
    s = (d - waist_depth) / (body_end - waist_depth)
    return waist_r + (foot_r - waist_r) * s * s


depths = [collar + (break_depth - collar) * i / 12.0 for i in range(13)]
depths += [break_depth + (body_end - break_depth) * i / 8.0 for i in range(1, 9)]
stations = [(outer_radius(d), d) for d in depths]


def turned(points, angle=360.0):
    """A (radius, depth) outline turned about the drum's axis, from the xz plane."""
    outline = cq.Workplane("XZ").polyline([(r, -d) for r, d in points]).close()
    return outline.revolve(angle, (0, 0), (0, 1))


def crest(radius, sign, base):
    """The rounded top of an edge, outside to inside, as six flats 30 degrees apart."""
    centre = radius - crest_offset
    steps = [(1.0, 0.0), (COS30, 0.5), (0.5, COS30), (0.0, 1.0),
             (-0.5, COS30), (-COS30, 0.5), (-1.0, 0.0)]
    return [(centre + crest_radius * c, base + sign * crest_radius * (1.0 - s))
            for c, s in steps]


def wall():
    """The bare wall with its bearing edge, or edges."""
    points = [(head_r, edge_outer_depth)] + stations
    if second_edge:
        points += [(foot_r, shell_height - edge_outer_depth)]
        points += crest(foot_r, -1.0, shell_height)
        points += [(foot_r - shell_wall, shell_height - edge_inner_depth)]
    else:
        points += [(foot_r - shell_wall * i / 8.0, shell_height) for i in range(9)]
    points += [(r - shell_wall, d) for r, d in reversed(stations)]
    points += [(head_r - shell_wall, edge_inner_depth)]
    points += reversed(crest(head_r, 1.0, 0.0))
    return turned(points)


def strip(play, angle=360.0):
    """The band in the middle of the wall that tongues (play 0) and grooves are cut from."""
    half = tongue_width / 2.0 + play
    middle = [(r - shell_wall / 2.0, d) for r, d in stations]
    middle[0] = (middle[0][0], collar - play)
    middle[-1] = (middle[-1][0], body_end + play)
    outside = [(r + half, d) for r, d in middle]
    inside = [(r - half, d) for r, d in reversed(middle)]
    return turned(outside + inside, angle)


def slab(top, bottom):
    """Everything between two depths."""
    return cq.Workplane("XY").cylinder(bottom - top, 450.0).translate(
        (0, 0, -(top + bottom) / 2.0))


# ── Holes ────────────────────────────────────────────────────────────────────
def radial_hole(depth, diameter):
    """A drill along +x through one side of the wall."""
    length = shell_wall + diameter + 4.0
    return (cq.Workplane("XY").cylinder(length, diameter / 2.0)
            .rotate((0, 0, 0), (0, 1, 0), 90.0)
            .translate((outer_radius(depth) - shell_wall / 2.0, 0, -depth)))


def drilled(body):
    """Lug holes between the +x directions, a vent on +y, a hole across along x."""
    if rod_count > 0:
        lug = radial_hole(lug_hole_depth, lug_hole_diameter)
        if lug_hole_spacing > 0:
            lug = lug.union(radial_hole(lug_hole_depth + lug_hole_spacing, lug_hole_diameter))
        first = lug.rotate((0, 0, 0), (0, 0, 1), 180.0 / rod_count)
        lugs = first
        for k in range(1, rod_count):
            lugs = lugs.union(first.rotate((0, 0, 0), (0, 0, 1), 360.0 / rod_count * k))
        body = body.cut(lugs)
    if vent_diameter > 0:
        body = body.cut(radial_hole(shell_height / 2.0, vent_diameter)
                        .rotate((0, 0, 0), (0, 0, 1), 90.0))
    if cross_hole_diameter > 0:
        body = body.cut(cq.Workplane("XY").cylinder(1000.0, cross_hole_diameter / 2.0)
                        .rotate((0, 0, 0), (0, 1, 0), 90.0)
                        .translate((0, 0, -cross_hole_depth)))
    return body


def closed_wall():
    """The wall, with a floor if the drum is closed below."""
    body = wall()
    if floor_thickness > 0:
        disc = cq.Workplane("XY").cylinder(floor_thickness, foot_r - shell_wall / 2.0)
        body = body.union(disc.translate((0, 0, floor_thickness / 2.0 - shell_height)))
    return body


# ── Parts ────────────────────────────────────────────────────────────────────
def shell():
    return drilled(closed_wall())


def stave():
    """One of `stave_count` equal staves, centred on +x. Holes are drilled after gluing."""
    share = 360.0 / stave_count
    reach = tongue_depth / (head_r - shell_wall / 2.0) * DEGREES
    play = joint_clearance / (head_r - shell_wall / 2.0) * DEGREES
    wedge = (cq.Workplane("XZ").center(200.5, -shell_height / 2.0)
             .rect(399.0, shell_height + 40.0)
             .revolve(share, (-200.5, 0), (-200.5, 1))
             .rotate((0, 0, 0), (0, 0, 1), -share / 2.0))
    tongue = strip(0.0, 1.5 * reach).rotate((0, 0, 0), (0, 0, 1), share / 2.0 - 0.5 * reach)
    groove = strip(joint_clearance, reach + play + 1.0).rotate(
        (0, 0, 0), (0, 0, 1), -share / 2.0 - 1.0)
    return wall().intersect(wedge).union(tongue).cut(groove)


def ring():
    """Ring `ring_number` of `ring_count`, counted from the head."""
    share = shell_height / ring_count
    top = (ring_number - 1) * share if ring_number > 1 else -10.0
    bottom = ring_number * share if ring_number < ring_count else shell_height + 10.0
    body = closed_wall().intersect(slab(top, bottom))
    if ring_number < ring_count:
        body = body.union(strip(0.0).intersect(
            slab(bottom - tongue_depth, bottom + tongue_depth)))
    if ring_number > 1:
        body = body.cut(strip(joint_clearance).intersect(
            slab(top - 1.0, top + tongue_depth + joint_clearance)))
    return drilled(body)


result = {"shell": shell, "stave": stave, "ring": ring}[target_part]()
