"""Tailpiece and end fitting · Cordal y botón · CERN-OHL-W-2.0

The end fitting rises from the end block. A tapered tailpiece continues over the belly. Its level upper face carries four short string segments.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 35))
gauge = float(PARAM(lambda: gauge, 5))
depth = float(PARAM(lambda: depth, 31))
height = float(PARAM(lambda: height, 26))
stock = float(PARAM(lambda: stock, 6))
reach = float(PARAM(lambda: reach, 96))

w = width / 2
h = height
d = depth
crook = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, -d * 0.36),
            (stock, -d * 0.36),
            (stock, d / 2 + h * 0.54),
            (0, d / 2 + h * 0.54),
        )
    )
    .close()
)
cap_blank = crook.extrude(width * 0.643)
cap = cap_blank.translate((0, -width * 0.3215 + width * 0.643, 0))
shield = (
    cq.Workplane("XY")
    .polyline(
        (
            (0, -w * 0.64),
            (-reach * 0.72, -w * 0.83),
            (-reach, -w),
            (-reach, w),
            (-reach * 0.72, w * 0.83),
            (0, w * 0.64),
        )
    )
    .close()
)
web_blank = shield.extrude(gauge)
web = web_blank.translate((0, 0, depth / 2 + height - gauge))
curve = (
    cq.Workplane("XZ")
    .polyline(
        (
            (stock, d / 2 + h * 0.54),
            (stock, d / 2 + h),
            (-stock, d / 2 + h),
            (-stock, d / 2 + h - gauge),
            (0, d / 2 + h * 0.54),
        )
    )
    .close()
)
collar_blank = curve.extrude(width * 0.51)
collar = collar_blank.translate((0, width * 0.255, 0))
end = cap.union(collar)
assembly = end.union(web)
result = assembly
