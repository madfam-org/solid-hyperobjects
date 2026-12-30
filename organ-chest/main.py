"""Organ wind chest · Secreto de órgano · CERN-OHL-W-2.0

An open underside feeds a hollow chest. Four long outlet channels run across the upper face, behind the key bed.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 1570))
spacing = float(PARAM(lambda: spacing, 129))
height = float(PARAM(lambda: height, 126))
wall = float(PARAM(lambda: wall, 14))
slot = float(PARAM(lambda: slot, 8))

depth = spacing * 4
stock_blank = (
    cq.Workplane("XY")
    .rect(width, depth)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
stock = stock_blank.translate((0, depth / 2, (height) * (0.5)))
cavity_blank = (
    cq.Workplane("XY")
    .rect(width - 2 * wall, depth - 2 * wall)
    .extrude(height - wall + 1)
    .translate((0, 0, -(height - wall + 1) / 2))
)
cavity = cavity_blank.translate((0, depth / 2, (-1) + ((height - wall + 1) * (0.5))))
plenum = stock.cut(cavity)
passage_1_blank = (
    cq.Workplane("XY")
    .rect(width - wall * 3, slot)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
passage_1 = passage_1_blank.translate(
    (0, spacing * 0.5, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_1 = plenum.cut(passage_1)
passage_2_blank = (
    cq.Workplane("XY")
    .rect(width - wall * 3, slot)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
passage_2 = passage_2_blank.translate(
    (0, spacing * 1.5, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_2 = with_1.cut(passage_2)
passage_3_blank = (
    cq.Workplane("XY")
    .rect(width - wall * 3, slot)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
passage_3 = passage_3_blank.translate(
    (0, spacing * 2.5, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_3 = with_2.cut(passage_3)
passage_4_blank = (
    cq.Workplane("XY")
    .rect(width - wall * 3, slot)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
passage_4 = passage_4_blank.translate(
    (0, spacing * 3.5, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_4 = with_3.cut(passage_4)
result = with_4
