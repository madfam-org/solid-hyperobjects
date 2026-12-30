"""Trapezoidal fiddle body · Caja trapezoidal de fídula · CERN-OHL-W-2.0

A trapezoidal rim with a flat integral back and a landing for the neck.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 261))
width = float(PARAM(lambda: width, 269))
upper = float(PARAM(lambda: upper, 178))
wall = float(PARAM(lambda: wall, 7.6))
depth = float(PARAM(lambda: depth, 98))
front = float(PARAM(lambda: front, 3.33))
back = float(PARAM(lambda: back, 4.52))

contour = (
    cq.Workplane("XY")
    .polyline(
        (
            (0, -upper * 0.5 + 0),
            (length - 0, -width * 0.5 + 0),
            (length - 0, width * 0.5 - 0),
            (0, upper * 0.5 - 0),
        )
    )
    .close()
)
inside = (
    cq.Workplane("XY")
    .polyline(
        (
            (wall, -upper * 0.5 + wall),
            (length - wall, -width * 0.5 + wall),
            (length - wall, width * 0.5 - wall),
            (wall, upper * 0.5 - wall),
        )
    )
    .close()
)
wood_blank = contour.extrude(depth - front)
wood = wood_blank.translate((0, 0, -depth))
air_blank = inside.extrude(depth + 2)
air = air_blank.translate((0, 0, back - depth))
rim = wood.cut(air)
result = rim
