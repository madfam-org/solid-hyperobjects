"""Clapper · Badajo · CERN-OHL-W-2.0

A central suspended stem and its rounded impact mass. Length is measured from the underside of the crown to the centre of the ball.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 108))
radius = float(PARAM(lambda: radius, 14.2))
stem = float(PARAM(lambda: stem, 2.35))

seat = -length + radius * 0.866025403784
swing = (
    cq.Workplane("XZ")
    .moveTo(*(0, 0))
    .lineTo(*(stem, 0))
    .lineTo(*(stem, seat))
    .lineTo(*(radius * 0.5, seat))
    .threePointArc(
        (radius, -length), (radius * 0.10, -length - radius * 0.994987437107)
    )
    .lineTo(*(0, -length - radius * 0.994987437107))
    .lineTo(*(0, 0))
    .close()
)
clapper = swing.revolve(360, (0, 0), (0, 1))
result = clapper
