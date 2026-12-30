"""Celesta frame · Armazón de celesta · CERN-OHL-W-2.0

Open back. Each tier has a rail carrying the wooden chambers and an overhead beam carrying the hammers. The end walls and the bottom shelf also support the keyboard.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


span = float(PARAM(lambda: span, 792))
reach = float(PARAM(lambda: reach, 225))
height = float(PARAM(lambda: height, 663))
wall = float(PARAM(lambda: wall, 24))
drop = float(PARAM(lambda: drop, 90))
spacing = float(PARAM(lambda: spacing, 245))

run = reach * 2 + 36
sill_blank = (
    cq.Workplane("XY")
    .rect(span + 2 * wall, run + 130)
    .extrude(wall)
    .translate((0, 0, -(wall) / 2))
)
sill = sill_blank.translate((0, (run - 130) / 2, (-height) + ((wall) * (0.5))))
cheek_0_blank = (
    cq.Workplane("XY")
    .rect(wall, run)
    .extrude(height + 32)
    .translate((0, 0, -(height + 32) / 2))
)
cheek_0 = cheek_0_blank.translate(
    (-1 * (span + wall) / 2, run / 2, (-height) + ((height + 32) * (0.5)))
)
side_0 = sill.union(cheek_0)
cheek_1_blank = (
    cq.Workplane("XY")
    .rect(wall, run)
    .extrude(height + 32)
    .translate((0, 0, -(height + 32) / 2))
)
cheek_1 = cheek_1_blank.translate(
    (1 * (span + wall) / 2, run / 2, (-height) + ((height + 32) * (0.5)))
)
side_1 = side_0.union(cheek_1)
lid_blank = (
    cq.Workplane("XY")
    .rect(span + 2 * wall, run)
    .extrude(15)
    .translate((0, 0, -(15) / 2))
)
lid = lid_blank.translate((0, run / 2, 39.5))
closed = side_1.union(lid)
key_rail_blank = (
    cq.Workplane("XY").rect(span + wall, 18).extrude(48).translate((0, 0, -(48) / 2))
)
key_rail = key_rail_blank.translate((0, 9, 8.0))
under_keys = closed.union(key_rail)
upper_base_blank = (
    cq.Workplane("XY").rect(span + wall, 18).extrude(27).translate((0, 0, -(27) / 2))
)
upper_base = upper_base_blank.translate((0, 9, (-drop - 13.5) + (13.5)))
upper_shank_blank = (
    cq.Workplane("XY").rect(span + wall, 38).extrude(14).translate((0, 0, -(14) / 2))
)
upper_shank = upper_shank_blank.translate((0, reach + 18, (-20) + (7.0)))
upper_beam = under_keys.union(upper_shank)
upper_joined = upper_beam.union(upper_base)
lower_base_blank = (
    cq.Workplane("XY").rect(span + wall, 18).extrude(27).translate((0, 0, -(27) / 2))
)
lower_base = lower_base_blank.translate((0, 9, (-drop - spacing - 13.5) + (13.5)))
lower_shank_blank = (
    cq.Workplane("XY").rect(span + wall, 38).extrude(14).translate((0, 0, -(14) / 2))
)
lower_shank = lower_shank_blank.translate((0, reach + 18, (-20 - spacing) + (7.0)))
lower_beam = upper_joined.union(lower_shank)
lower_joined = lower_beam.union(lower_base)
result = lower_joined
