"""Vented drum shell · Casco de tambor ventilado · CERN-OHL-W-2.0

Z follows the cylinder axis. The hollow wall is vented. Two opposed radial shoes give a choice of vertical or horizontal mount.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 355.6))
depth = float(PARAM(lambda: depth, 139.7))
wall = float(PARAM(lambda: wall, 6))
vent = float(PARAM(lambda: vent, 10))

r = diameter / 2
blank_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, depth, cq.Vector(0, 0, -(depth) / 2))]
)
blank = blank_blank.translate((0, 0, (depth) * (0.5)))
inside_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r - wall, depth + 2, cq.Vector(0, 0, -(depth + 2) / 2))]
)
inside = inside_blank.translate((0, 0, (-1) + ((depth + 2) * (0.5))))
shell = blank.cut(inside)
block_0_blank = cq.Workplane("XY").rect(30, 22).extrude(42).translate((0, 0, -(42) / 2))
block_0 = block_0_blank.translate((0, -r - 7, (depth / 2 - 21) + (21.0)))
bearing_0 = shell.union(block_0)
block_1_blank = cq.Workplane("XY").rect(30, 22).extrude(42).translate((0, 0, -(42) / 2))
block_1 = block_1_blank.translate((0, r + 7, (depth / 2 - 21) + (21.0)))
bearing_1 = bearing_0.union(block_1)
drill_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(vent / 2, wall + 4, cq.Vector(0, 0, -(wall + 4) / 2))]
)
drill = drill_blank.translate((0, 0, (wall + 4) * (0.5)))
vent_x = drill.rotate((0, 0, 0), (0, 1, 0), 90)
side_air = vent_x.translate((r - wall - 2, 0, depth * 0.55))
vented = bearing_1.cut(side_air)
result = vented
