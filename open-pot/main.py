"""Banjo pot · Caja abierta de banjo · CERN-OHL-W-2.0

The open pot carries the head on an annular land. An integral neck shoe clears the folded edge of the skin. Both air openings and the bridge line remain accessible.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 279.4))
depth = float(PARAM(lambda: depth, 76))
wall = float(PARAM(lambda: wall, 13))
reach = float(PARAM(lambda: reach, 45))
width = float(PARAM(lambda: width, 59))
rabbet = float(PARAM(lambda: rabbet, 9))

r = diameter * 0.5
wood_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, depth, cq.Vector(0, 0, -(depth) / 2))]
)
wood = wood_blank.translate((0, 0, (-depth) + ((depth) * (0.5))))
inside_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r - wall, depth + 2, cq.Vector(0, 0, -(depth + 2) / 2))]
)
inside = inside_blank.translate((0, 0, (-depth - 1) + ((depth + 2) * (0.5))))
rim = wood.cut(inside)
shoe_blank = (
    cq.Workplane("XY")
    .rect(reach + wall * 0.76, width)
    .extrude(depth - rabbet)
    .translate((0, 0, -(depth - rabbet) / 2))
)
shoe = shoe_blank.translate(
    (-r - (reach - wall * 0.76) * 0.5, 0, (-depth) + ((depth - rabbet) * (0.5)))
)
pot = rim.union(shoe)
result = pot
