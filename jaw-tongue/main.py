"""Bent harp tongue · Lengüeta de birimbao · CERN-OHL-W-2.0

A flat spring extends beyond the two jaws and returns upwards at the tip. Root length is the part inside the clamp.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 89))
width = float(PARAM(lambda: width, 3.88))
root = float(PARAM(lambda: root, 5.7))
stock = float(PARAM(lambda: stock, 1.107))
tip = float(PARAM(lambda: tip, 13.5))

a = length + root / 2
b = -root / 2
return_bend = (
    cq.Workplane("XZ")
    .polyline(
        (
            (b, 0),
            (a, 0),
            (a + stock, stock),
            (a + stock, tip),
            (a, tip),
            (a, stock),
            (b, stock),
        )
    )
    .close()
)
tongue_blank = return_bend.extrude(width)
tongue = tongue_blank.translate((0, width / 2, 0))
result = tongue
