"""Back · CERN-OHL-W-2.0

The inner face is z = 0, with its three brace beds above it.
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
back_thickness = float(PARAM(lambda: back_thickness, 2.6))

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


result = bout(0).extrude(-back_thickness)
