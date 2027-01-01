"""Brass valve housing · Camisa de válvula · CERN-OHL-W-2.0

One changeover valve at rest. The straight bore is open and the side circuit has two blind seats. Both are perpendicular to the finger stem.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 11.8))
wall = float(PARAM(lambda: wall, 0.81))
length = float(PARAM(lambda: length, 29))
radius = float(PARAM(lambda: radius, 16))
reach = float(PARAM(lambda: reach, 16))
guide_diameter = float(PARAM(lambda: guide_diameter, 9))

r = bore / 2
s = r + wall
shell = r + wall * 3.4
top = radius + s + 4
mid = length / 2
piston_blank_y_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(shell, 2 * top, cq.Vector(0, 0, -(2 * top) / 2))]
)
piston_blank_y = piston_blank_y_blank.translate((0, 0, (2 * top) * (0.5)))
piston_across = piston_blank_y.rotate((0, 0, 0), (1, 0, 0), 90)
piston = piston_across.translate((0, top, mid))
trunk_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(s, length, cq.Vector(0, 0, -(length) / 2))]
)
trunk = trunk_blank.translate((0, 0, (length) * (0.5)))
case = piston.union(trunk)
low_foot_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(s, reach, cq.Vector(0, 0, -(reach) / 2))]
)
low_foot = low_foot_blank.translate((0, 0, (reach) * (0.5)))
low_side = low_foot.rotate((0, 0, 0), (0, 1, 0), 90)
low_seat = low_side.translate((0, -1 * radius, mid))
with_low = case.union(low_seat)
high_foot_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(s, reach, cq.Vector(0, 0, -(reach) / 2))]
)
high_foot = high_foot_blank.translate((0, 0, (reach) * (0.5)))
high_side = high_foot.rotate((0, 0, 0), (0, 1, 0), 90)
high_seat = high_side.translate((0, 1 * radius, mid))
with_high = with_low.union(high_seat)
wind_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, length + 2, cq.Vector(0, 0, -(length + 2) / 2))]
)
wind = wind_blank.translate((0, 0, (-1) + ((length + 2) * (0.5))))
straight = with_high.cut(wind)
low_tool_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, reach + 1, cq.Vector(0, 0, -(reach + 1) / 2))]
)
low_tool = low_tool_blank.translate((0, 0, (reach + 1) * (0.5)))
low_turned = low_tool.rotate((0, 0, 0), (0, 1, 0), 90)
low_channel = low_turned.translate((0, -1 * radius, mid))
low_closed = straight.cut(low_channel)
high_tool_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, reach + 1, cq.Vector(0, 0, -(reach + 1) / 2))]
)
high_tool = high_tool_blank.translate((0, 0, (reach + 1) * (0.5)))
high_turned = high_tool.rotate((0, 0, 0), (0, 1, 0), 90)
# The side socket is closed at rest. Its blind end keeps a full wall
# between the return and the guide, even when the stem is fully down.
guide = guide_diameter / 2
high_channel = high_turned.translate((guide + wall, radius, mid))
high_closed = low_closed.cut(high_channel)
# The stem enters from +Y. End the cut at y = s so the open bore keeps
# its wall. The four socket axes and all external seat positions stay put.
guide_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(guide, radius + 5, cq.Vector(0, 0, -(radius + 5) / 2))]
)
guide_turned = guide_blank.rotate((0, 0, 0), (1, 0, 0), -90)
guide_tool = guide_turned.translate((0, s + (radius + 5) / 2, mid))
guided = high_closed.cut(guide_tool)
result = guided
