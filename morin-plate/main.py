"""Morin khuur soundboard · Tapa de morin khuur · CERN-OHL-W-2.0

A pierced wooden soundboard with a free post seat and coupled bridge feet.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 261))
width = float(PARAM(lambda: width, 269))
upper = float(PARAM(lambda: upper, 178))
stock = float(PARAM(lambda: stock, 3.33))
opening = float(PARAM(lambda: opening, 73))

outline = (
    cq.Workplane("XY")
    .polyline(
        (
            (0, -upper * 0.5 + 0),
            (length - 0, -width * 0.5 + 0),
            (length - 0, width * 0.5 - 0),
            (0, upper * 0.5 - 0),
        )
    )
    .close()
)
front = outline.extrude(stock)
port_0 = (
    cq.Workplane("XY")
    .center(length * 0.455, -width * 0.267)
    .ellipse(opening / 2, opening * 0.106)
)
drill_0_blank = port_0.extrude(stock + 2)
drill_0 = drill_0_blank.translate((0, 0, -1))
deck_0 = front.cut(drill_0)
port_1 = (
    cq.Workplane("XY")
    .center(length * 0.455, width * 0.267)
    .ellipse(opening / 2, opening * 0.106)
)
drill_1_blank = port_1.extrude(stock + 2)
drill_1 = drill_1_blank.translate((0, 0, -1))
deck_1 = deck_0.cut(drill_1)
result = deck_1
