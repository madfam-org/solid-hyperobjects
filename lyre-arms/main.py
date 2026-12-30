"""Lyre arms and yoke · Brazos y yugo de lira · CERN-OHL-W-2.0

Two curved arms meet a transverse yoke. The string bearings can move across the yoke. Their seating plane is above the bowl rim.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


span = float(PARAM(lambda: span, 229))
arm = float(PARAM(lambda: arm, 15))
bar = float(PARAM(lambda: bar, 22))
flare = float(PARAM(lambda: flare, 26))
height = float(PARAM(lambda: height, 27))
reach = float(PARAM(lambda: reach, 284))

w = span / 2
arms = (
    cq.Workplane("XY")
    .moveTo(*(0, -w - arm / 2))
    .lineTo(*(-bar, -w - arm / 2))
    .lineTo(*(-bar, w + arm / 2))
    .lineTo(*(0, w + arm / 2))
    .threePointArc((reach * 0.5, w + flare + arm / 2), (reach, w + arm / 2))
    .lineTo(*(reach + 12, w + arm / 2))
    .lineTo(*(reach + 12, w - arm / 2))
    .lineTo(*(reach, w - arm / 2))
    .threePointArc((reach * 0.5, w + flare - arm / 2), (0, w - arm / 2))
    .lineTo(*(0, -w + arm / 2))
    .threePointArc((reach * 0.5, -w - flare + arm / 2), (reach, -w + arm / 2))
    .lineTo(*(reach + 12, -w + arm / 2))
    .lineTo(*(reach + 12, -w - arm / 2))
    .lineTo(*(reach, -w - arm / 2))
    .threePointArc((reach * 0.5, -w - flare - arm / 2), (0, -w - arm / 2))
    .close()
)
frame = arms.extrude(height)
result = frame
