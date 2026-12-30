"""Slotted reed plate · Placa de lengüeta ranurada · CERN-OHL-W-2.0

One plate for one tongue. The opening follows the active span. The clamp centre is half a grip behind the slot.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 14.5))
width = float(PARAM(lambda: width, 9))
depth = float(PARAM(lambda: depth, 31))
stock = float(PARAM(lambda: stock, 0.95))
tongue = float(PARAM(lambda: tongue, 2))
clearance = float(PARAM(lambda: clearance, 0.115))

slit = length + clearance
plate_blank = (
    cq.Workplane("XY").rect(width, depth).extrude(stock).translate((0, 0, -(stock) / 2))
)
plate = plate_blank.translate((0, 0, (stock) * (0.5)))
opening_blank = (
    cq.Workplane("XY")
    .rect(tongue + clearance * 2, slit)
    .extrude(stock + 1)
    .translate((0, 0, -(stock + 1) / 2))
)
opening = opening_blank.translate((0, 0, (-0.5) + ((stock + 1) * (0.5))))
frame = plate.cut(opening)
result = frame
