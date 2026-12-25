"""
String Bridge — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The bridge of a string instrument, where the vibrating length of every string ends. Four parts:
`bridge` and `saddle` (glued flat bridge with its bar: guitar, ukulele), `arched_bridge` (two
feet and a curved crest: violin family) and `movable_bridge` (one to four feet, held by the
strings alone: banjo, mandolin, zithers with a bridge per string, two-string fiddles).

Model frame, shared with `fretted-neck`, `fingerboard` and `string-nut`: the origin is where the
strings leave the nut, on the centreline, on the glue face of the neck. +x runs toward the
saddle, +z toward the player, +y toward string 1 (the highest). The body's top is at `top_level`.

The crest is a ridge. A string touches it at x = scale_length + its compensation, falls away in
front, and leaves behind along the slope to the point that holds it: that slope is the break.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, `target_part` names the part, and the solid is assigned to `result`.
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


target_part = str(PARAM(lambda: target_part, "bridge"))
scale_length = float(PARAM(lambda: scale_length, 650.0))
string_count = int(PARAM(lambda: string_count, 6))
course_size = int(PARAM(lambda: course_size, 1))
course_spacing = float(PARAM(lambda: course_spacing, 2.5))
string_spread_saddle = float(PARAM(lambda: string_spread_saddle, 58.0))
string_height_saddle = float(PARAM(lambda: string_height_saddle, 13.5))
top_level = float(PARAM(lambda: top_level, 0.0))
compensation_treble = float(PARAM(lambda: compensation_treble, 1.0))
compensation_bass = float(PARAM(lambda: compensation_bass, 2.5))
saddle_thickness = float(PARAM(lambda: saddle_thickness, 3.0))
crest_radius = float(PARAM(lambda: crest_radius, 0.0))
slot_width = float(PARAM(lambda: slot_width, 1.2))
slot_depth = float(PARAM(lambda: slot_depth, 0.5))
saddle_width = float(PARAM(lambda: saddle_width, 80.0))
saddle_seat = float(PARAM(lambda: saddle_seat, 6.0))
saddle_clearance = float(PARAM(lambda: saddle_clearance, 0.1))
base_width = float(PARAM(lambda: base_width, 190.0))
base_length = float(PARAM(lambda: base_length, 28.0))
base_thickness = float(PARAM(lambda: base_thickness, 8.5))
wing_thickness = float(PARAM(lambda: wing_thickness, 3.5))
front_margin = float(PARAM(lambda: front_margin, 8.0))
corner_radius = float(PARAM(lambda: corner_radius, 3.0))
hole_offset = float(PARAM(lambda: hole_offset, 12.0))
string_hole = float(PARAM(lambda: string_hole, 2.0))
anchor_offset = float(PARAM(lambda: anchor_offset, 70.0))
anchor_drop = float(PARAM(lambda: anchor_drop, 10.0))
foot_length = float(PARAM(lambda: foot_length, 6.0))
foot_span = float(PARAM(lambda: foot_span, 72.0))
foot_width = float(PARAM(lambda: foot_width, 12.0))
arch_height = float(PARAM(lambda: arch_height, 4.0))
waist_width = float(PARAM(lambda: waist_width, 56.0))
foot_count = int(PARAM(lambda: foot_count, 3))

# ── Derived ──────────────────────────────────────────────────────────────────
FRONT = 45.0  # how far the crest's front slope reaches; it falls 1 in 10
slot_z = string_height_saddle - slot_width / 2.0  # under the thickest string
crest_z = slot_z + slot_depth
height = crest_z - top_level
centre_x = scale_length + (compensation_treble + compensation_bass) / 2.0
slant = (compensation_bass - compensation_treble) / string_spread_saddle
courses = max(string_count // course_size, 1)
pair = (course_size - 1) * course_spacing
course_pitch = (string_spread_saddle - pair) / max(courses - 1, 1)
first_y = string_spread_saddle / 2.0 if courses > 1 else pair / 2.0


def string_lines():
    """(x, y) of every string at the ridge, string 1 first."""
    for course in range(courses):
        for one in range(course_size):
            y = first_y - course * course_pitch - one * course_spacing
            yield centre_x - slant * y, y


def place(shape):
    """Turn a shape built on the ridge at x = 0 to the saddle's slant and set it down."""
    return shape.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan(slant))).translate(
        (centre_x, 0, 0))


def under_crest(break_slope, z):
    """Everything below the ridge at height z, flat across the strings or curved."""
    rear = saddle_thickness / 2.0 + 1.0
    if crest_radius < 15:
        return (cq.Workplane("XZ")
                .polyline([(-FRONT, -400), (rear, -400), (rear, -rear * break_slope), (0, 0),
                           (-FRONT, -FRONT / 10.0)])
                .close().extrude(200.0, both=True).translate((0, 0, z)))
    disc = (cq.Workplane("XZ")
            .polyline([(-FRONT, 0), (rear, 0), (rear, crest_radius - rear * break_slope),
                       (0, crest_radius), (-FRONT, crest_radius - FRONT / 10.0)])
            .close().revolve(360.0, (0, 0, 0), (1, 0, 0)))
    below = cq.Workplane("XY").box(FRONT + rear, 400.0, 400.0).translate(
        ((rear - FRONT) / 2.0, 0, -200.0))
    return disc.union(below).translate((0, 0, z - crest_radius))


def finish(blank, break_slope):
    """Shape the crest of a blank, set it down, and cut a slot along every string."""
    body = place(blank.intersect(under_crest(break_slope, crest_z)))
    floor = place(under_crest(break_slope, crest_z - slot_depth))
    for _, y in string_lines():
        strip = cq.Workplane("XY").box(80.0, slot_width, 80.0).translate(
            (centre_x, y, crest_z + 20.0))
        body = body.cut(strip.cut(floor))
    return body


# ── Glued flat bridge and its saddle ─────────────────────────────────────────
base_top = top_level + base_thickness
flat_break = max(min((slot_z - base_top) / hole_offset, 1.0), 0.0)


def flat_bridge():
    middle = centre_x - front_margin + base_length / 2.0
    wings = (cq.Workplane("XY").box(base_length, base_width, wing_thickness)
             .edges("|Z").fillet(corner_radius)
             .translate((middle, 0, top_level + wing_thickness / 2.0)))
    block = cq.Workplane("XY").box(base_length, saddle_width + 12.0, base_thickness).translate(
        (middle, 0, top_level + base_thickness / 2.0))
    slot = place(cq.Workplane("XY").box(
        saddle_thickness + 2.0 * saddle_clearance, saddle_width + 2.0 * saddle_clearance, 40.0)
        .translate((0, 0, base_top - saddle_seat + 20.0)))
    body = wings.union(block).cut(slot)
    if string_hole > 0:
        for x, y in string_lines():
            body = body.cut(cq.Workplane("XY").cylinder(80.0, string_hole / 2.0).translate(
                (x + hole_offset, y, top_level)))
    return body


def saddle_bar():
    bottom = base_top - saddle_seat
    tall = crest_z + 1.0 - bottom
    blank = cq.Workplane("XY").box(saddle_thickness, saddle_width, tall).translate(
        (0, 0, bottom + tall / 2.0))
    return finish(blank, flat_break)


# ── Standing bridges ─────────────────────────────────────────────────────────
def standing(feet, waisted):
    """A plate on `feet` feet: plumb behind, tapered in front, open between the feet."""
    half_crest = string_spread_saddle / 2.0 + slot_width / 2.0 + 3.0
    half_foot = foot_span / 2.0
    side = top_level + 0.12 * height
    outline = (cq.Workplane("YZ")
               .polyline([(-half_foot, top_level), (half_foot, top_level), (half_foot, side),
                          (half_crest, crest_z), (half_crest, crest_z + 1.0),
                          (-half_crest, crest_z + 1.0), (-half_crest, crest_z),
                          (-half_foot, side)])
               .close().extrude(50.0, both=True))
    back = saddle_thickness / 2.0
    taper = (cq.Workplane("XZ")
             .polyline([(back - foot_length, top_level), (back, top_level),
                        (back, crest_z + 1.0), (-back, crest_z + 1.0), (-back, crest_z)])
             .close().extrude(200.0, both=True))
    blank = outline.intersect(taper)
    if feet > 1:
        gap = (foot_span - feet * foot_width) / (feet - 1)
        opening = (cq.Workplane("YZ")
                   .polyline([(-gap / 2.0, top_level - 5.0), (gap / 2.0, top_level - 5.0),
                              (gap / 2.0, top_level + arch_height / 2.0),
                              (gap / 4.0, top_level + arch_height),
                              (-gap / 4.0, top_level + arch_height),
                              (-gap / 2.0, top_level + arch_height / 2.0)])
                   .close().extrude(50.0, both=True))
        for k in range(feet - 1):
            blank = blank.cut(opening.translate((0, (k - (feet - 2) / 2.0) * (gap + foot_width), 0)))
    if waisted:
        z, r, w = top_level + height / 2.0, 0.16 * height, waist_width / 2.0
        notch = (cq.Workplane("YZ")
                 .polyline([(w, z - 0.4 * r), (w + r, z - r), (150.0, z - r), (150.0, z + r),
                            (w + r, z + r), (w, z + 0.4 * r)])
                 .close().extrude(50.0, both=True))
        blank = blank.cut(notch).cut(notch.mirror("XZ"))
    return finish(blank, min(anchor_drop / anchor_offset, 1.0))


if target_part == "saddle":
    result = saddle_bar()
elif target_part == "arched_bridge":
    result = standing(2, True)
elif target_part == "movable_bridge":
    result = standing(foot_count, False)
else:
    result = flat_bridge()
