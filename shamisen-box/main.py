"""Shamisen rim · Aro de shamisen · CERN-OHL-W-2.0

An open frame supports two opposed skins.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 218))
width = float(PARAM(lambda: width, 193))
corner = float(PARAM(lambda: corner, 33))
wall = float(PARAM(lambda: wall, 12))
depth = float(PARAM(lambda: depth, 91))
front = float(PARAM(lambda: front, 0.546))

contour = (
    cq.Workplane("XY")
    .moveTo(*(0, -(width * 0.5 - corner)))
    .lineTo(*(0, width * 0.5 - corner))
    .threePointArc(
        (
            corner - 0.70710678118655 * (corner - 0),
            width * 0.5 - corner + 0.70710678118655 * (corner - 0),
        ),
        (corner, width * 0.5 - 0),
    )
    .lineTo(*(length - corner, width * 0.5 - 0))
    .threePointArc(
        (
            length - (corner - 0.70710678118655 * (corner - 0)),
            width * 0.5 - corner + 0.70710678118655 * (corner - 0),
        ),
        (length - 0, width * 0.5 - corner),
    )
    .lineTo(*(length - 0, -(width * 0.5 - corner)))
    .threePointArc(
        (
            length - (corner - 0.70710678118655 * (corner - 0)),
            -(width * 0.5 - corner + 0.70710678118655 * (corner - 0)),
        ),
        (length - corner, -(width * 0.5 - 0)),
    )
    .lineTo(*(corner, -(width * 0.5 - 0)))
    .threePointArc(
        (
            corner - 0.70710678118655 * (corner - 0),
            -(width * 0.5 - corner + 0.70710678118655 * (corner - 0)),
        ),
        (0, -(width * 0.5 - corner)),
    )
    .close()
)
inside = (
    cq.Workplane("XY")
    .moveTo(*(wall, -(width * 0.5 - corner)))
    .lineTo(*(wall, width * 0.5 - corner))
    .threePointArc(
        (
            corner - 0.70710678118655 * (corner - wall),
            width * 0.5 - corner + 0.70710678118655 * (corner - wall),
        ),
        (corner, width * 0.5 - wall),
    )
    .lineTo(*(length - corner, width * 0.5 - wall))
    .threePointArc(
        (
            length - (corner - 0.70710678118655 * (corner - wall)),
            width * 0.5 - corner + 0.70710678118655 * (corner - wall),
        ),
        (length - wall, width * 0.5 - corner),
    )
    .lineTo(*(length - wall, -(width * 0.5 - corner)))
    .threePointArc(
        (
            length - (corner - 0.70710678118655 * (corner - wall)),
            -(width * 0.5 - corner + 0.70710678118655 * (corner - wall)),
        ),
        (length - corner, -(width * 0.5 - wall)),
    )
    .lineTo(*(corner, -(width * 0.5 - wall)))
    .threePointArc(
        (
            corner - 0.70710678118655 * (corner - wall),
            -(width * 0.5 - corner + 0.70710678118655 * (corner - wall)),
        ),
        (wall, -(width * 0.5 - corner)),
    )
    .close()
)
wood_blank = contour.extrude(depth - 2 * front)
wood = wood_blank.translate((0, 0, front - depth))
air_blank = inside.extrude(depth + 2)
air = air_blank.translate((0, 0, -depth - 1))
rim = wood.cut(air)
result = rim
