"""Folded bass resonator · Resonador de graves plegado · CERN-OHL-W-2.0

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
column = float(PARAM(lambda: column, 918))
support = float(PARAM(lambda: support, 135))
lift = float(PARAM(lambda: lift, 9))

bore = width * aperture
r = bore / 2
strip_blank = (
    cq.Workplane("XY").rect(width, 2 * reach).extrude(8).translate((0, 0, -(8) / 2))
)
strip = strip_blank.translate((0, 0, -4.0))
leg = (column - bore) / 2
drop = leg + r
bend = bore + wall
pipe_blank = (
    cq.Workplane("XY")
    .rect(bore + 2 * wall, 2 * bore + 3 * wall)
    .extrude(drop + wall)
    .translate((0, 0, -(drop + wall) / 2))
)
pipe = pipe_blank.translate((0, bend / 2, (-drop - wall) + ((drop + wall) * (0.5))))
open_leg_blank = (
    cq.Workplane("XY")
    .rect(bore, bore)
    .extrude(drop + 1)
    .translate((0, 0, -(drop + 1) / 2))
)
open_leg = open_leg_blank.translate((0, 0, (-drop) + ((drop + 1) * (0.5))))
elbow_blank = (
    cq.Workplane("XY")
    .rect(bore, bend + bore)
    .extrude(bore)
    .translate((0, 0, -(bore) / 2))
)
elbow = elbow_blank.translate((0, bend / 2, (-drop) + ((bore) * (0.5))))
stopped_leg_blank = (
    cq.Workplane("XY")
    .rect(bore, bore)
    .extrude(drop - wall)
    .translate((0, 0, -(drop - wall) / 2))
)
stopped_leg = stopped_leg_blank.translate((0, bend, (-drop) + ((drop - wall) * (0.5))))
bottom = open_leg.union(elbow)
air = bottom.union(stopped_leg)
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
