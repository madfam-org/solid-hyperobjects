"""Celesta resonator · Resonador de celesta · CERN-OHL-W-2.0

The channel between two end supports carries a port. Its length through solid wood equals the panel thickness. The rectangular air space below it is independent of the full shelf length.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 27.5))
reach = float(PARAM(lambda: reach, 225))
stock = float(PARAM(lambda: stock, 5))
wall = float(PARAM(lambda: wall, 2.5))
radius = float(PARAM(lambda: radius, 4))
opening = float(PARAM(lambda: opening, 20))
channel = float(PARAM(lambda: channel, 135))
hollow = float(PARAM(lambda: hollow, 76))
lift = float(PARAM(lambda: lift, 8))
support = float(PARAM(lambda: support, 96))

panel_blank = (
    cq.Workplane("XY")
    .rect(width, reach * 2)
    .extrude(stock)
    .translate((0, 0, -(stock) / 2))
)
panel = panel_blank.translate((0, 0, (-stock) + ((stock) * (0.5))))
walls_blank = (
    cq.Workplane("XY")
    .rect(opening + 2 * wall, channel + 2 * wall)
    .extrude(hollow + wall)
    .translate((0, 0, -(hollow + wall) / 2))
)
walls = walls_blank.translate(
    (0, 0, (-stock - hollow - wall) + ((hollow + wall) * (0.5)))
)
cavity_blank = (
    cq.Workplane("XY")
    .rect(opening, channel)
    .extrude(hollow)
    .translate((0, 0, -(hollow) / 2))
)
cavity = cavity_blank.translate((0, 0, (-stock - hollow) + ((hollow) * (0.5))))
closed = panel.union(walls)
box = closed.cut(cavity)
mouth_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(radius, stock + 2, cq.Vector(0, 0, -(stock + 2) / 2))]
)
mouth = mouth_blank.translate((0, 0, (-stock - 1) + ((stock + 2) * (0.5))))
vented = box.cut(mouth)
pad_0_blank = (
    cq.Workplane("XY")
    .rect(width * 0.62, 2.3)
    .extrude(lift)
    .translate((0, 0, -(lift) / 2))
)
pad_0 = pad_0_blank.translate((0, -support, (lift) * (0.5)))
rest_0 = vented.union(pad_0)
pad_1_blank = (
    cq.Workplane("XY")
    .rect(width * 0.62, 2.3)
    .extrude(lift)
    .translate((0, 0, -(lift) / 2))
)
pad_1 = pad_1_blank.translate((0, support, (lift) * (0.5)))
rest_1 = rest_0.union(pad_1)
result = rest_1
