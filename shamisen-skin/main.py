"""Shamisen head · Parche de shamisen · CERN-OHL-W-2.0

A stretched skin with a movable contact for the bridge. Both faces use the same outline in the assembly.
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
stock = float(PARAM(lambda: stock, 0.546))

outline = (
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
front = outline.extrude(stock)
result = front
