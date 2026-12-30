"""Five-string neck · Mástil de cinco cuerdas · CERN-OHL-W-2.0

Four full courses land on the end shelf. A bored boss locates the recessed fifth peg. The high string bears on the fifth wire and reaches the common bridge.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 424))
nut_width = float(PARAM(lambda: nut_width, 49))
heel_width = float(PARAM(lambda: heel_width, 61))
depth = float(PARAM(lambda: depth, 16))
joint_depth = float(PARAM(lambda: joint_depth, 49))
heel = float(PARAM(lambda: heel, 37))
shelf = float(PARAM(lambda: shelf, 5.6))
peg_hole = float(PARAM(lambda: peg_hole, 6.5))
scale = float(PARAM(lambda: scale, 666))

half = nut_width / 2
w = heel_width / 2
knee = heel * 0.81
last = w - (w - half) * knee / length
grip_0 = (
    cq.Workplane("XY")
    .moveTo(*(half, 0))
    .lineTo(*(-(half), 0))
    .lineTo(*(-(half), -0.44 * depth))
    .threePointArc((0, -depth), (half, -0.44 * depth))
    .lineTo(*(half, 0))
    .close()
)
grip_1 = (
    cq.Workplane("XY")
    .moveTo(*(last, 0))
    .lineTo(*(-(last), 0))
    .lineTo(*(-(last), -0.44 * depth * 1.11))
    .threePointArc((0, -depth * 1.11), (last, -0.44 * depth * 1.11))
    .lineTo(*(last, 0))
    .close()
)
grip_2 = (
    cq.Workplane("XY")
    .moveTo(*(w, 0))
    .lineTo(*(-(w), 0))
    .lineTo(*(-(w), -0.44 * depth * 1.14))
    .threePointArc((0, -depth * 1.14), (w, -0.44 * depth * 1.14))
    .lineTo(*(w, 0))
    .close()
)
neck_station_1 = grip_1.val().translate((0, 0, length - knee))
neck_station_2 = grip_2.val().translate((0, 0, length))
neck = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([grip_0.val(), neck_station_1, neck_station_2], True)]
)
grip_across = neck.rotate((0, 0, 0), (1, 0, 0), 90)
grip = grip_across.rotate((0, 0, 0), (0, 0, 1), 90)
heel_outline = (
    cq.Workplane("XZ")
    .polyline(
        (
            (length - heel, -depth * 0.44),
            (length - heel * 0.49, -joint_depth),
            (length, -joint_depth),
            (length, -depth * 0.44),
        )
    )
    .close()
)
block_blank = heel_outline.extrude(heel_width * 0.647)
block = block_blank.translate((0, heel_width * 0.3235, 0))
joint = grip.union(block)
shelf_piece_blank = (
    cq.Workplane("XY")
    .rect(shelf, nut_width)
    .extrude(depth * 0.8)
    .translate((0, 0, -(depth * 0.8) / 2))
)
shelf_piece = shelf_piece_blank.translate(
    (-shelf / 2, 0, (-depth * 0.8) + ((depth * 0.8) * (0.5)))
)
wood = joint.union(shelf_piece)
stop = scale * (1 - 0.74915353843834)
peg_x = stop - 12
cheek = half + (w - half) * peg_x / length + 8
flat_blank = (
    cq.Workplane("XY")
    .rect(23, cheek)
    .extrude(depth * 0.72)
    .translate((0, 0, -(depth * 0.72) / 2))
)
flat = flat_blank.translate(
    (peg_x, -cheek / 2, (-depth * 0.72) + ((depth * 0.72) * (0.5)))
)
blank_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            peg_hole / 2, cheek * 0.84, cq.Vector(0, 0, -(cheek * 0.84) / 2)
        )
    ]
)
blank = blank_blank.translate((0, 0, (cheek * 0.84) * (0.5)))
boring = blank.rotate((0, 0, 0), (1, 0, 0), -90)
landing = wood.union(flat)
bore = boring.translate((peg_x, -cheek - 1, -depth * 0.36))
bored = landing.cut(bore)
result = bored
