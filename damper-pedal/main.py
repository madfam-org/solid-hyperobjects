"""Damper pedal · Pedal de resonancia · CERN-OHL-W-2.0

An inclined lever in its released position. The remote damper mechanism uses the vertical component of the toe stroke.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 68))
reach = float(PARAM(lambda: reach, 215))
rise = float(PARAM(lambda: rise, 48))

slope = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-16, 0),
            (12, 0),
            (reach, rise - 9),
            (reach, rise),
            (reach * 0.68, rise),
            (0, 13),
            (-16, 10),
        )
    )
    .close()
)
lever_blank = slope.extrude(width)
lever = lever_blank.translate((-width / 2, 0, 0))
result = lever
