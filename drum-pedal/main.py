"""Drum pedal · Pedal de batería · CERN-OHL-W-2.0

Side profile of an inclined treadle, with the hinge at the heel. The toe presses down to control a remote beater or clutch.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 74))
reach = float(PARAM(lambda: reach, 225))
rise = float(PARAM(lambda: rise, 47))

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
treadle_blank = slope.extrude(width)
treadle = treadle_blank.translate((-width / 2, 0, 0))
result = treadle
