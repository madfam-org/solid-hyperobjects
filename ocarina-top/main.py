"""Ocarina top · Tapa de ocarina · CERN-OHL-W-2.0

One open half of a vessel flute. The seam is the ellipse in the z = 0 plane. Each tone hole passes through the flat roof into the air space.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 158))
depth = float(PARAM(lambda: depth, 85))
height = float(PARAM(lambda: height, 21))
wall = float(PARAM(lambda: wall, 3.5))
aperture = float(PARAM(lambda: aperture, 9.5))
window = float(PARAM(lambda: window, 8.706696))
drill_1 = float(PARAM(lambda: drill_1, 7.264517))
drill_2 = float(PARAM(lambda: drill_2, 7.887012))
drill_3 = float(PARAM(lambda: drill_3, 10.356015))
drill_4 = float(PARAM(lambda: drill_4, 11.735244))
drill_5 = float(PARAM(lambda: drill_5, 9.180231))
drill_6 = float(PARAM(lambda: drill_6, 3.578862))
drill_7 = float(PARAM(lambda: drill_7, 2.665369))
drill_8 = float(PARAM(lambda: drill_8, 2.315536))

a = length / 2
b = depth / 2
inner = height - wall
joint = cq.Workplane("XY").center(0, 0).ellipse(a, b)
face = cq.Workplane("XY").center(0, 0).ellipse(a * 0.84, b * 0.82)
bowl_station_1 = face.val().translate((0, 0, height))
bowl = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([joint.val(), bowl_station_1], True)]
)
open_seam = cq.Workplane("XY").center(0, 0).ellipse(a - wall, b - wall)
roof = cq.Workplane("XY").center(0, 0).ellipse(a * 0.84 - wall, b * 0.82 - wall)
air_station_1 = roof.val().translate((0, 0, inner))
air = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([open_seam.val(), air_station_1], True)]
)
dome = bowl.cut(air)
hole_1_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_1 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_1_tool = hole_1_tool_blank.translate(
    (-0.3 * length, 0.016 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_1 = dome.cut(hole_1_tool)
hole_2_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_2 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_2_tool = hole_2_tool_blank.translate(
    (-0.214 * length, 0.122 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_2 = with_hole_1.cut(hole_2_tool)
hole_3_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_3 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_3_tool = hole_3_tool_blank.translate(
    (-0.124 * length, 0.185 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_3 = with_hole_2.cut(hole_3_tool)
hole_4_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_4 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_4_tool = hole_4_tool_blank.translate(
    (-0.06 * length, 0.003 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_4 = with_hole_3.cut(hole_4_tool)
hole_5_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_5 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_5_tool = hole_5_tool_blank.translate(
    (0.067 * length, 0.003 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_5 = with_hole_4.cut(hole_5_tool)
hole_6_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_6 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_6_tool = hole_6_tool_blank.translate(
    (0.137 * length, 0.183 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_6 = with_hole_5.cut(hole_6_tool)
hole_7_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_7 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_7_tool = hole_7_tool_blank.translate(
    (0.224 * length, 0.134 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_7 = with_hole_6.cut(hole_7_tool)
hole_8_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_8 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_8_tool = hole_8_tool_blank.translate(
    (0.312 * length, 0.019 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_8 = with_hole_7.cut(hole_8_tool)
port_tool_blank = (
    cq.Workplane("XY")
    .circle(window / 2)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
port_tool = port_tool_blank.translate(
    (0 * length, -0.204 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_port = with_hole_8.cut(port_tool)
result = with_port
