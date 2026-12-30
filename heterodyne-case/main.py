"""Theremin case · Caja de theremín · CERN-OHL-W-2.0

An enclosure for two held oscillators and two variable ones. The hands play in free space on opposite sides of the box.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 508))
depth = float(PARAM(lambda: depth, 181))
height = float(PARAM(lambda: height, 85))
wall = float(PARAM(lambda: wall, 7))

well = width - 2 * wall
housing_blank = (
    cq.Workplane("XY")
    .rect(width, depth)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
housing = housing_blank.translate((0, depth / 2, (height) * (0.5)))
inside_blank = (
    cq.Workplane("XY")
    .rect(well, depth - 2 * wall)
    .extrude(height - 2 * wall)
    .translate((0, 0, -(height - 2 * wall) / 2))
)
inside = inside_blank.translate((0, depth / 2, (wall) + ((height - 2 * wall) * (0.5))))
walled = housing.cut(inside)
cable_access_blank = (
    cq.Workplane("XY")
    .rect(well * 0.45, (depth - 2 * wall) * 0.45)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
cable_access = cable_access_blank.translate((0, depth / 2, (-1) + ((wall + 2) * (0.5))))
case = walled.cut(cable_access)
result = case
