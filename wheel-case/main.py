"""Wheel fiddle case · Caja de zanfona · CERN-OHL-W-2.0

A hollow case with a journal in its tail and another on an internal block. Each journal locates a catalogue bearing. The slot and two soundholes are cut separately into the table.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


scale = float(PARAM(lambda: scale, 360))
tail = float(PARAM(lambda: tail, 78))
head = float(PARAM(lambda: head, 69))
width = float(PARAM(lambda: width, 281))
table = float(PARAM(lambda: table, 3.13))
depth = float(PARAM(lambda: depth, 152))
axle = float(PARAM(lambda: axle, 47))
wall = float(PARAM(lambda: wall, 10.6))
back = float(PARAM(lambda: back, 3.42))

outer_edge = (
    cq.Workplane("XY")
    .moveTo(*(-head + 0, -(width - 2 * 0) * 0.186))
    .lineTo(*(-head + 0, (width - 2 * 0) * 0.186))
    .threePointArc(
        (scale * 0.066, (width - 2 * 0) * 0.389),
        (scale * 0.385, (width - 2 * 0) * 0.297),
    )
    .threePointArc(
        (scale * 0.55, (width - 2 * 0) * 0.274), (scale * 0.68, (width - 2 * 0) * 0.419)
    )
    .threePointArc(
        (scale * 0.921, (width - 2 * 0) * 0.502),
        (scale + tail - 0, (width - 2 * 0) * 0.244),
    )
    .lineTo(*(scale + tail - 0, -(width - 2 * 0) * 0.244))
    .threePointArc(
        (scale * 0.921, -(width - 2 * 0) * 0.502),
        (scale * 0.68, -(width - 2 * 0) * 0.419),
    )
    .threePointArc(
        (scale * 0.55, -(width - 2 * 0) * 0.274),
        (scale * 0.385, -(width - 2 * 0) * 0.297),
    )
    .threePointArc(
        (scale * 0.066, -(width - 2 * 0) * 0.389), (-head + 0, -(width - 2 * 0) * 0.186)
    )
    .close()
)
outer_blank = outer_edge.extrude(depth - table)
outer = outer_blank.translate((0, 0, -depth))
inner_edge = (
    cq.Workplane("XY")
    .moveTo(*(-head + wall, -(width - 2 * wall) * 0.186))
    .lineTo(*(-head + wall, (width - 2 * wall) * 0.186))
    .threePointArc(
        (scale * 0.066, (width - 2 * wall) * 0.389),
        (scale * 0.385, (width - 2 * wall) * 0.297),
    )
    .threePointArc(
        (scale * 0.55, (width - 2 * wall) * 0.274),
        (scale * 0.68, (width - 2 * wall) * 0.419),
    )
    .threePointArc(
        (scale * 0.921, (width - 2 * wall) * 0.502),
        (scale + tail - wall, (width - 2 * wall) * 0.244),
    )
    .lineTo(*(scale + tail - wall, -(width - 2 * wall) * 0.244))
    .threePointArc(
        (scale * 0.921, -(width - 2 * wall) * 0.502),
        (scale * 0.68, -(width - 2 * wall) * 0.419),
    )
    .threePointArc(
        (scale * 0.55, -(width - 2 * wall) * 0.274),
        (scale * 0.385, -(width - 2 * wall) * 0.297),
    )
    .threePointArc(
        (scale * 0.066, -(width - 2 * wall) * 0.389),
        (-head + wall, -(width - 2 * wall) * 0.186),
    )
    .close()
)
inner_blank = inner_edge.extrude(depth - table - back + 2)
inner = inner_blank.translate((0, 0, back - depth))
rim = outer.cut(inner)
pedestal_blank = (
    cq.Workplane("XY")
    .rect(wall, 37)
    .extrude(depth - axle + 19)
    .translate((0, 0, -(depth - axle + 19) / 2))
)
pedestal = pedestal_blank.translate(
    (scale - 18 - wall / 2, 0, (-depth) + ((depth - axle + 19) * (0.5)))
)
shell = rim.union(pedestal)
tip = scale + tail
shaft_stock_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            5.1, tail + wall + 30, cq.Vector(0, 0, -(tail + wall + 30) / 2)
        )
    ]
)
shaft_stock = shaft_stock_blank.translate((0, 0, (tail + wall + 30) * (0.5)))
shaft_axis = shaft_stock.rotate((0, 0, 0), (0, 1, 0), 90)
shaft = shaft_axis.translate((scale - 24 - wall, 0, -axle))
journal = shell.cut(shaft)
housing_0_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(11.06, 8, cq.Vector(0, 0, -(8) / 2))]
)
housing_0_stock = housing_0_stock_blank.translate((0, 0, 4.0))
housing_0_axis = housing_0_stock.rotate((0, 0, 0), (0, 1, 0), 90)
housing_0 = housing_0_axis.translate((tip - 7, 0, -axle))
seat_0 = journal.cut(housing_0)
housing_1_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(11.06, 8, cq.Vector(0, 0, -(8) / 2))]
)
housing_1_stock = housing_1_stock_blank.translate((0, 0, 4.0))
housing_1_axis = housing_1_stock.rotate((0, 0, 0), (0, 1, 0), 90)
housing_1 = housing_1_axis.translate((scale - 18 - 7, 0, -axle))
seat_1 = seat_0.cut(housing_1)
result = seat_1
