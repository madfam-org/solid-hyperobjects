"""Sides and end blocks · CERN-OHL-W-2.0

A continuous wooden shell. The ledges and two end blocks are integral.
The top face of the closed box is z = 0. The heel is at x = 0.
"""

import cadquery as cq


def PARAM(getter, default):
    """Manifest parameters arrive as globals in the CAD sandbox."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


body_length = float(PARAM(lambda: body_length, 490.0))
body_width = float(PARAM(lambda: body_width, 370.0))
body_depth = float(PARAM(lambda: body_depth, 99.0))
top_thickness = float(PARAM(lambda: top_thickness, 2.7))
back_thickness = float(PARAM(lambda: back_thickness, 2.6))
wall = float(PARAM(lambda: wall, 2.1))
lining_width = float(PARAM(lambda: lining_width, 5.5))
lining_height = float(PARAM(lambda: lining_height, 9.0))

def bout(offset):
    """A constant-distance inset of a symmetric double bout, in the XY plane.

    The upper and lower circle centres meet the heel and tail flats on their
    horizontal radii. The two common normals to the waist lean 31 and 48
    degrees from the transverse direction. Resolve their horizontal components
    to recover R. Offsetting shrinks the convex radii and grows the concave
    one by exactly the same distance, so the joins are still tangent.
    """
    upper = body_length * 103 / 490
    lower = body_length * 140 / 490
    a, b = math.radians(31), math.radians(48)
    sa, sb, ca, cb = math.sin(a), math.sin(b), math.cos(a), math.cos(b)
    radius = (body_length - upper * (1 + sa) - lower * (1 + sb)) / (sa + sb)
    tail = body_width / 2 - lower
    x = upper + (upper + radius) * sa
    y = tail + (lower + radius) * cb
    heel = y - (upper + radius) * ca

    u, v, w = upper - offset, lower - offset, radius + offset
    ux, uy = upper + u * sa, heel + u * ca
    lx, ly = body_length - lower - v * sb, tail + v * cb
    return (
        cq.Workplane("XY")
        .moveTo(offset, -heel)
        .threePointArc((upper, -heel - u), (ux, -uy))
        .threePointArc((x, -y + w), (lx, -ly))
        .threePointArc((body_length - lower, -tail - v), (body_length - offset, -tail))
        .lineTo(body_length - offset, tail)
        .threePointArc((body_length - lower, tail + v), (lx, ly))
        .threePointArc((x, y - w), (ux, uy))
        .threePointArc((upper, heel + u), (offset, heel))
        .close()
    )


# Cut a through cavity and relieve the middle, leaving two wider glue faces.
span = body_depth - top_thickness - back_thickness
stock = bout(0).extrude(span)
bore = bout(wall + lining_width).extrude(span + 2).translate((0, 0, -1))
relief = bout(wall).extrude(span - 2 * lining_height).translate((0, 0, lining_height))
shell = stock.cut(bore).cut(relief)
# Bury a millimetre of each block in the side. Both clear the rounded bouts.
head = cq.Workplane("XY").box(21, 62, span).translate((wall + 9.5, 0, span / 2))
end = cq.Workplane("XY").box(15, 48, span).translate((body_length - wall - 6.5, 0, span / 2))
result = shell.union(head).union(end).translate((0, 0, back_thickness - body_depth))
