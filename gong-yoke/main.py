"""Gong stand · Soporte de gong · CERN-OHL-W-2.0

Two trestles with a crossbar above the plate. Flat vertical ties suspend the gong from two locations on its rear lip.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 508))
rise = float(PARAM(lambda: rise, 628))
clearance = float(PARAM(lambda: clearance, 86))
foot_depth = float(PARAM(lambda: foot_depth, 394))

r = diameter / 2
h = rise + r + clearance
seat = rise + diameter * 0.465
rail_blank = (
    cq.Workplane("XY").rect(diameter + 204, 37).extrude(44).translate((0, 0, -(44) / 2))
)
rail = rail_blank.translate((0, 20, (h) + (22.0)))
post_0_blank = (
    cq.Workplane("XY").rect(34, 37).extrude(h - 24).translate((0, 0, -(h - 24) / 2))
)
post_0 = post_0_blank.translate((-(r + 54), 20, (24) + ((h - 24) * (0.5))))
foot_0_blank = (
    cq.Workplane("XY").rect(55, foot_depth).extrude(24).translate((0, 0, -(24) / 2))
)
foot_0 = foot_0_blank.translate((-(r + 54), 0, 12.0))
bar_0 = post_0.union(foot_0)
strap_0_blank = (
    cq.Workplane("XY")
    .rect(12, 7)
    .extrude(h - seat + 5)
    .translate((0, 0, -(h - seat + 5) / 2))
)
strap_0 = strap_0_blank.translate(
    (-diameter * 0.13, 3.5, (seat - 5) + ((h - seat + 5) * (0.5)))
)
leg_0 = rail.union(bar_0)
section_0 = leg_0.union(strap_0)
post_1_blank = (
    cq.Workplane("XY").rect(34, 37).extrude(h - 24).translate((0, 0, -(h - 24) / 2))
)
post_1 = post_1_blank.translate(((r + 54), 20, (24) + ((h - 24) * (0.5))))
foot_1_blank = (
    cq.Workplane("XY").rect(55, foot_depth).extrude(24).translate((0, 0, -(24) / 2))
)
foot_1 = foot_1_blank.translate(((r + 54), 0, 12.0))
bar_1 = post_1.union(foot_1)
strap_1_blank = (
    cq.Workplane("XY")
    .rect(12, 7)
    .extrude(h - seat + 5)
    .translate((0, 0, -(h - seat + 5) / 2))
)
strap_1 = strap_1_blank.translate(
    (diameter * 0.13, 3.5, (seat - 5) + ((h - seat + 5) * (0.5)))
)
leg_1 = section_0.union(bar_1)
section_1 = leg_1.union(strap_1)
result = section_1
