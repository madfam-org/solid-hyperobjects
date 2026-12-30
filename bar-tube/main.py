"""Tone bar resonator · Resonador de lámina · CERN-OHL-W-2.0

A bridge strip ties the two supports together. The air column opens through its centre. The cavity closes against a bottom wall.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 48))
reach = float(PARAM(lambda: reach, 371))
aperture = float(PARAM(lambda: aperture, 0.795))
wall = float(PARAM(lambda: wall, 1.2))
column = float(PARAM(lambda: column, 285))
support = float(PARAM(lambda: support, 135))
lift = float(PARAM(lambda: lift, 9))

bore = width * aperture
r = bore / 2
strip_blank = (
    cq.Workplane("XY").rect(width, 2 * reach).extrude(8).translate((0, 0, -(8) / 2))
)
strip = strip_blank.translate((0, 0, -4.0))
pipe_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            r + wall, column + wall, cq.Vector(0, 0, -(column + wall) / 2)
        )
    ]
)
pipe = pipe_blank.translate((0, 0, (-column - wall) + ((column + wall) * (0.5))))
air_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, column + 1, cq.Vector(0, 0, -(column + 1) / 2))]
)
air = air_blank.translate((0, 0, (-column) + ((column + 1) * (0.5))))
base = strip.union(pipe)
sounding_well = base.cut(air)
pad_0_blank = (
    cq.Workplane("XY")
    .rect(width * 0.63, 2.4)
    .extrude(lift)
    .translate((0, 0, -(lift) / 2))
)
pad_0 = pad_0_blank.translate((0, -support, (lift) * (0.5)))
rest_0 = sounding_well.union(pad_0)
pad_1_blank = (
    cq.Workplane("XY")
    .rect(width * 0.63, 2.4)
    .extrude(lift)
    .translate((0, 0, -(lift) / 2))
)
pad_1 = pad_1_blank.translate((0, support, (lift) * (0.5)))
rest_1 = rest_0.union(pad_1)
result = rest_1
