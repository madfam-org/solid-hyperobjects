"""Cimbalom stand · Soporte de címbalo · CERN-OHL-W-2.0

Two rails and four uprights keep the trapezoid clear of the floor. The front rail supports the damper pedal.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


height = float(PARAM(lambda: height, 555))
run = float(PARAM(lambda: run, 750))
span = float(PARAM(lambda: span, 907))
foot = float(PARAM(lambda: foot, 57))
sill = float(PARAM(lambda: sill, 33))
shift = float(PARAM(lambda: shift, -453.5))
inset = float(PARAM(lambda: inset, 54))

shoe_blank = (
    cq.Workplane("XY")
    .rect(span + foot, foot)
    .extrude(sill)
    .translate((0, 0, -(sill) / 2))
)
shoe = shoe_blank.translate((shift, inset, (-height) + ((sill) * (0.5))))
leg_0_0_blank = (
    cq.Workplane("XY").rect(foot, foot).extrude(height).translate((0, 0, -(height) / 2))
)
leg_0_0 = leg_0_0_blank.translate(
    (shift - span * 0.5, inset, (-height) + ((height) * (0.5)))
)
front_0 = shoe.union(leg_0_0)
leg_0_1_blank = (
    cq.Workplane("XY").rect(foot, foot).extrude(height).translate((0, 0, -(height) / 2))
)
leg_0_1 = leg_0_1_blank.translate(
    (shift + span * 0.5, inset, (-height) + ((height) * (0.5)))
)
front_1 = front_0.union(leg_0_1)
leg_1_0_blank = (
    cq.Workplane("XY").rect(foot, foot).extrude(height).translate((0, 0, -(height) / 2))
)
leg_1_0 = leg_1_0_blank.translate(
    (shift - span * 0.5, run - inset, (-height) + ((height) * (0.5)))
)
rail_0_blank = (
    cq.Workplane("XY")
    .rect(foot * 0.55, run - 2 * inset)
    .extrude(sill)
    .translate((0, 0, -(sill) / 2))
)
rail_0 = rail_0_blank.translate(
    (shift - span * 0.5, run * 0.5, (-height) + ((sill) * (0.5)))
)
back_0 = leg_1_0.union(rail_0)
joined_0 = front_1.union(back_0)
leg_1_1_blank = (
    cq.Workplane("XY").rect(foot, foot).extrude(height).translate((0, 0, -(height) / 2))
)
leg_1_1 = leg_1_1_blank.translate(
    (shift + span * 0.5, run - inset, (-height) + ((height) * (0.5)))
)
rail_1_blank = (
    cq.Workplane("XY")
    .rect(foot * 0.55, run - 2 * inset)
    .extrude(sill)
    .translate((0, 0, -(sill) / 2))
)
rail_1 = rail_1_blank.translate(
    (shift + span * 0.5, run * 0.5, (-height) + ((sill) * (0.5)))
)
back_1 = leg_1_1.union(rail_1)
joined_1 = joined_0.union(back_1)
result = joined_1
