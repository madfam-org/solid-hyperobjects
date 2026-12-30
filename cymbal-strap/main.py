"""Cymbal handle · Asa de platillo · CERN-OHL-W-2.0

A folded leather loop has a flat heel and a rounded arch in the vertical plane. The folded tail passes through a hole in the cymbal. A circular pad stands for the retaining knot.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


span = float(PARAM(lambda: span, 86))
gauge = float(PARAM(lambda: gauge, 3.2))
width = float(PARAM(lambda: width, 9.2))
land = float(PARAM(lambda: land, 11.6))
pad = float(PARAM(lambda: pad, 5.5))

r = span / 2
tail_blank = cq.Workplane("XY").rect(4, width).extrude(17).translate((0, 0, -(17) / 2))
tail = tail_blank.translate((0, 0, 7.5))
knot_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(land, pad, cq.Vector(0, 0, -(pad) / 2))]
)
knot = knot_blank.translate((0, 0, (-pad) + ((pad) * (0.5))))
outer = (
    cq.Workplane("XZ")
    .moveTo(*(10, 10 + 0))
    .lineTo(*((r - 0), 10 + r))
    .threePointArc((0, 10 + r + (r - 0)), (-(r - 0), 10 + r))
    .lineTo(*(-10, 10 + 0))
    .lineTo(*(10, 10 + 0))
    .close()
)
outside_blank = outer.extrude(width)
outside = outside_blank.translate((0, width / 2, 0))
inner = (
    cq.Workplane("XZ")
    .moveTo(*(10, 10 + gauge))
    .lineTo(*((r - gauge), 10 + r))
    .threePointArc((0, 10 + r + (r - gauge)), (-(r - gauge), 10 + r))
    .lineTo(*(-10, 10 + gauge))
    .lineTo(*(10, 10 + gauge))
    .close()
)
opening_blank = inner.extrude(width + 2)
opening = opening_blank.translate((0, width / 2 + 1, 0))
stop = knot.union(tail)
handle = stop.union(outside)
loop = handle.cut(opening)
result = loop
