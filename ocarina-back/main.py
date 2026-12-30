"""Ocarina back · Fondo de ocarina · CERN-OHL-W-2.0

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
height = float(PARAM(lambda: height, 23))
wall = float(PARAM(lambda: wall, 3.5))
aperture = float(PARAM(lambda: aperture, 9.5))
drill_1 = float(PARAM(lambda: drill_1, 11.984072))
drill_2 = float(PARAM(lambda: drill_2, 12.02187))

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
    (-0.143 * length, 0.019 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_1 = dome.cut(hole_1_tool)
hole_2_tool_blank = (
    cq.Workplane("XY")
    .circle(aperture * drill_2 / 19)
    .extrude(wall + 2)
    .translate((0, 0, -(wall + 2) / 2))
)
hole_2_tool = hole_2_tool_blank.translate(
    (0.127 * length, 0.014 * depth, (inner - 1) + ((wall + 2) * (0.5)))
)
with_hole_2 = with_hole_1.cut(hole_2_tool)
result = with_hole_2
