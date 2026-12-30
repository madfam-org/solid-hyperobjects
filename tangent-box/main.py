"""Tangent box · Teclero de zanfona · CERN-OHL-W-2.0

Two perforated rails support the tangents on their lower lips. A cover joins the side walls and leaves an uninterrupted route for both chanters.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


span = float(PARAM(lambda: span, 44))
run = float(PARAM(lambda: run, 280))
slot = float(PARAM(lambda: slot, 6.8))
wall = float(PARAM(lambda: wall, 5.2))
height = float(PARAM(lambda: height, 51))
floor = float(PARAM(lambda: floor, 10))

carcass_blank = (
    cq.Workplane("XY")
    .rect(run, span + wall)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
carcass = carcass_blank.translate((run / 2 + 4, 0, (height) * (0.5)))
channel_blank = (
    cq.Workplane("XY")
    .rect(run + 2, span - wall)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
channel = channel_blank.translate((run / 2 + 4, 0, (-1) + ((height + 2) * (0.5))))
walls = carcass.cut(channel)
light_blank = (
    cq.Workplane("XY")
    .rect(run - 13, span + wall + 3)
    .extrude(slot)
    .translate((0, 0, -(slot) / 2))
)
light = light_blank.translate((run / 2 + 4, 0, (floor) + ((slot) * (0.5))))
slotted = walls.cut(light)
lid_blank = (
    cq.Workplane("XY")
    .rect(run, span + wall + 2)
    .extrude(wall)
    .translate((0, 0, -(wall) / 2))
)
lid = lid_blank.translate((run / 2 + 4, 0, (height - 1) + ((wall) * (0.5))))
case = slotted.union(lid)
result = case
