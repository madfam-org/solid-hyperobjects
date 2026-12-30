"""Pipe bag · Fuelle de gaita · CERN-OHL-W-2.0

Wind reservoir in a filled state. Two sloping faces leave rounded ends and space for the four outlet stocks and a blowpipe.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 446))
depth = float(PARAM(lambda: depth, 178))
height = float(PARAM(lambda: height, 174))
wall = float(PARAM(lambda: wall, 3.1))
bass = float(PARAM(lambda: bass, 12))
tenor = float(PARAM(lambda: tenor, 8.6))
pipe = float(PARAM(lambda: pipe, 6.5))
intake = float(PARAM(lambda: intake, 11))

a = length * 0.5
b = depth * 0.5
h = height
outside_end = cq.Workplane("XY").center(0, 0).ellipse(a * 0.82, b * 0.72)
outside_middle = cq.Workplane("XY").center(0, 0).ellipse(a, b)
outside_top = cq.Workplane("XY").center(0, 0).ellipse(a * 0.82, b * 0.72)
outside_station_1 = outside_middle.val().translate((0, 0, (height) / 2))
outside_station_2 = outside_top.val().translate((0, 0, height))
outside = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([outside_end.val(), outside_station_1, outside_station_2], True)]
)
inside_end = cq.Workplane("XY").center(0, 0).ellipse(a * 0.82 - wall, b * 0.72 - wall)
inside_middle = cq.Workplane("XY").center(0, 0).ellipse(a - wall, b - wall)
inside_top = cq.Workplane("XY").center(0, 0).ellipse(a * 0.82 - wall, b * 0.72 - wall)
inside_station_1 = inside_middle.val().translate((0, 0, (h - 2 * wall) / 2))
inside_station_2 = inside_top.val().translate((0, 0, h - 2 * wall))
inside = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([inside_end.val(), inside_station_1, inside_station_2], True)]
)
air = inside.translate((0, 0, wall))
shell = outside.cut(air)
bass_hole_blank = (
    cq.Workplane("XY")
    .circle(bass / 2)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
bass_hole = bass_hole_blank.translate(
    (-0.276 * length, 0 * depth, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_bass = shell.cut(bass_hole)
tenor_l_hole_blank = (
    cq.Workplane("XY")
    .circle(tenor / 2)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
tenor_l_hole = tenor_l_hole_blank.translate(
    (-0.09 * length, 0.06 * depth, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_tenor_l = with_bass.cut(tenor_l_hole)
tenor_r_hole_blank = (
    cq.Workplane("XY")
    .circle(tenor / 2)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
tenor_r_hole = tenor_r_hole_blank.translate(
    (0.084 * length, 0.06 * depth, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_tenor_r = with_tenor_l.cut(tenor_r_hole)
blow_hole_blank = (
    cq.Workplane("XY")
    .circle(intake / 2)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
blow_hole = blow_hole_blank.translate(
    (0.258 * length, -0.07 * depth, (height - wall - 1) + ((wall + 2) * (0.5)))
)
with_blow = with_tenor_r.cut(blow_hole)
chanter_hole_blank = (
    cq.Workplane("XY")
    .circle(pipe / 2)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
chanter_hole = chanter_hole_blank.translate(
    (0.257 * length, 0 * depth, (-1) + ((wall + 2) * (0.5)))
)
with_chanter = with_blow.cut(chanter_hole)
result = with_chanter
