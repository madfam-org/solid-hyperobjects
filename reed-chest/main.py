"""Reed chest · Caja de lengüetas · CERN-OHL-W-2.0

A rectangular reed block open toward the bellows. An outlet in each horizontal face carries a removable row of reeds.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 344))
height = float(PARAM(lambda: height, 97))
depth = float(PARAM(lambda: depth, 65))
wall = float(PARAM(lambda: wall, 7))

well = width - 2 * wall
cabinet_blank = (
    cq.Workplane("XY")
    .rect(width, depth)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
cabinet = cabinet_blank.translate((0, depth / 2, (height) * (0.5)))
plenum_blank = (
    cq.Workplane("XY")
    .rect(well, depth - wall + 1)
    .extrude(height - 2 * wall)
    .translate((0, 0, -(height - 2 * wall) / 2))
)
plenum = plenum_blank.translate(
    (0, (depth + wall + 1) / 2, (wall) + ((height - 2 * wall) * (0.5)))
)
shell = cabinet.cut(plenum)
outlets_blank = (
    cq.Workplane("XY")
    .rect(well, depth - 2 * wall)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
outlets = outlets_blank.translate((0, depth / 2, (-1) + ((height + 2) * (0.5))))
chest = shell.cut(outlets)
result = chest
