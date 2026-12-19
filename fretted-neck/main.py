"""
Fretted Neck — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The neck of a guitar, a bass or a ukulele, in one piece: a tapered shaft with a rounded
back, a heel that meets the body, and a plain, straight-sided headstock drilled for tuning
machines. Its outline follows from its parameters and nothing else: the width at the nut,
the headstock's width, and the number, layout and spacing of the tuners.

Model frame, shared with `fingerboard` and `string-nut`: the origin is where the strings
leave the nut, on the centreline, on the face the fingerboard is glued to. +x runs toward
the saddle, +z toward the player, +y toward string 1 (the highest). The headstock is at
x < 0 and leans back, toward -z.

Deliberately not modelled: strings, tuning machines, fret wire and the stiffener. They are
bought. The manifest's `instrument` block says where each string runs and what it sounds.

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


scale_length = float(PARAM(lambda: scale_length, 650.0))
string_count = int(PARAM(lambda: string_count, 6))
nut_width = float(PARAM(lambda: nut_width, 52.0))
heel_width = float(PARAM(lambda: heel_width, 62.0))
joint_fret = int(PARAM(lambda: joint_fret, "12"))
neck_depth = float(PARAM(lambda: neck_depth, 15.0))
heel_length = float(PARAM(lambda: heel_length, 40.0))
heel_depth = float(PARAM(lambda: heel_depth, 45.0))
rod_width = float(PARAM(lambda: rod_width, 6.0))
rod_depth = float(PARAM(lambda: rod_depth, 8.0))
nut_thickness = float(PARAM(lambda: nut_thickness, 5.0))
tuner_layout = int(PARAM(lambda: tuner_layout, "2"))
tuner_spacing = float(PARAM(lambda: tuner_spacing, 40.0))
tuner_first = float(PARAM(lambda: tuner_first, 45.0))
tuner_inset = float(PARAM(lambda: tuner_inset, 12.0))
tuner_hole = float(PARAM(lambda: tuner_hole, 10.3))
headstock_width = float(PARAM(lambda: headstock_width, 72.0))
headstock_thickness = float(PARAM(lambda: headstock_thickness, 14.0))
headstock_angle = float(PARAM(lambda: headstock_angle, 12.0))
corner_radius = float(PARAM(lambda: corner_radius, 6.0))

# ── Derived ──────────────────────────────────────────────────────────────────
# Fret n sits scale x (1 - 2^(-n/12)) from the nut; the body starts at one of them.
joint_x = scale_length * (1.0 - 2.0 ** (-joint_fret / 12.0))
# The back is one arc: the circle through both edges of the glue face at the heel end
# and the deepest point of the shaft.
back_r = ((heel_width / 2.0) ** 2 + neck_depth**2) / (2.0 * neck_depth)
side_count = (string_count + 1) // 2 if tuner_layout == 2 else 0
row_count = side_count if tuner_layout == 2 else string_count
shoulder = tuner_first - nut_thickness - tuner_hole / 2.0 - 4.0
head_length = tuner_first - nut_thickness + (row_count - 1) * tuner_spacing + tuner_inset + 8.0
tail = nut_thickness + 15.0  # the shaft runs on under the headstock so the two fuse


def tuner_posts():
    """(x, y) of every post on the flat headstock, whose front edge is at x = 0. String 1 is
    nearest the nut on its own side, and so is the last string on the other."""
    edge = headstock_width / 2.0 - tuner_inset
    first = nut_thickness - tuner_first
    for k in range(1, string_count + 1):
        treble = k <= side_count
        row = k - 1 if treble else string_count - k
        yield first - row * tuner_spacing, edge if treble else -edge


def lean(shape):
    """Tip a shape built flat at x < 0 back by the headstock's angle, behind the nut."""
    return shape.rotate((0, 0, 0), (0, 1, 0), -headstock_angle).translate((-nut_thickness, 0, 0))


# ── Shaft and heel ───────────────────────────────────────────────────────────
half_nut, half_heel = nut_width / 2.0, heel_width / 2.0
plan = (
    cq.Workplane("XY")
    .polyline([(-tail, -half_nut), (0, -half_nut), (joint_x, -half_heel),
               (joint_x, half_heel), (0, half_nut), (-tail, half_nut)])
    .close()
    .extrude(-150.0)
)
back = cq.Workplane("YZ").center(0, back_r - neck_depth).circle(back_r).extrude(1000.0, both=True)
heel = cq.Workplane("XY").box(heel_length, 200.0, heel_depth).translate(
    (joint_x - heel_length / 2.0, 0, -heel_depth / 2.0))
shaft = plan.intersect(back.union(heel))

# ── Headstock ────────────────────────────────────────────────────────────────
half_head = headstock_width / 2.0
paddle = (
    cq.Workplane("XY")
    .polyline([(0, -half_nut), (0, half_nut), (-shoulder, half_head), (-head_length, half_head),
               (-head_length, -half_head), (-shoulder, -half_head)])
    .close()
    .extrude(-headstock_thickness)
    .edges("|Z and <X")
    .fillet(corner_radius)
)
for x, y in tuner_posts():
    paddle = paddle.cut(
        cq.Workplane("XY").center(x, y).circle(tuner_hole / 2.0).extrude(30.0, both=True))

# Nothing stands above the headstock's face: the shaft's tail under it is trimmed flush.
above = lean(cq.Workplane("XY").box(600.0, 300.0, 100.0).translate((-300.0, 0, 50.0)))
result = shaft.union(lean(paddle)).cut(above)

# ── Stiffener channel ────────────────────────────────────────────────────────
if rod_depth > 0:
    length = joint_x - 5.0
    result = result.cut(
        cq.Workplane("XY").box(length, rod_width, rod_depth + 1.0)
        .translate((length / 2.0, 0, (1.0 - rod_depth) / 2.0)))
