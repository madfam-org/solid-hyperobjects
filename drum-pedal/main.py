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

# The contact face is tangent to a 6 mm heel centred on the hinge.
# u is the tangent of half the arc angle. At full toe travel the sole
# still rests on the arc, before the straight underside reaches the deck.
u = 0.4 * rise / reach
via_y = 6 * u / (1 + u * u / 4)
end_y = 12 * u / (1 + u * u)
gradient = 2 * u / (1 - u * u)
toe_bottom = end_y * u + (reach - end_y) * gradient
slope = (
    cq.Workplane("YZ")
    .moveTo(-16, 0)
    .lineTo(0, 0)
    .threePointArc((via_y, via_y * u / 2), (end_y, end_y * u))
    .lineTo(reach, toe_bottom)
    .lineTo(reach, rise)
    .lineTo(reach * 0.68, rise)
    .lineTo(0, 13)
    .lineTo(-16, 10)
    .close()
)
treadle_blank = slope.extrude(width)
treadle = treadle_blank.translate((-width / 2, 0, 0))
result = treadle
