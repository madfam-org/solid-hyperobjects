"""Horsehead pegbox · Clavijero de cabeza de caballo · CERN-OHL-W-2.0

An original stepped equine profile with a tapered muzzle, two ears, an eye and two separate cross bores for the pegs.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


run = float(PARAM(lambda: run, 177))
width = float(PARAM(lambda: width, 39))
eye = float(PARAM(lambda: eye, 9))
bore = float(PARAM(lambda: bore, 10.45))

outline = (
    cq.Workplane("XZ")
    .polyline(
        (
            (-run * 0, run * 0.09),
            (-run * 0.49, run * 0.09),
            (-run * 0.66, run * 0.22),
            (-run * 0.79, run * 0.39),
            (-run * 0.91, run * 0.38),
            (-run * 1.07, run * 0.32),
            (-run * 1.1, run * 0.225),
            (-run * 0.96, run * 0.176),
            (-run * 0.87, run * 0.12),
            (-run * 0.92, run * 0.035),
            (-run * 0.94, run * -0.122),
            (-run * 0.83, run * -0.058),
            (-run * 0.795, run * -0.148),
            (-run * 0.734, run * -0.021),
            (-run * 0.655, run * 0.007),
            (-run * 0.56, run * -0.124),
            (-run * 0.43, run * -0.173),
            (-run * 0, run * -0.104),
        )
    )
    .close()
)
neck_blank = outline.extrude(width)
neck = neck_blank.translate((0, width / 2, 0))
drill_0_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(bore / 2, width + 2, cq.Vector(0, 0, -(width + 2) / 2))]
)
drill_0 = drill_0_blank.translate((0, 0, (width + 2) * (0.5)))
axis_0 = drill_0.rotate((0, 0, 0), (1, 0, 0), -90)
bore_0 = axis_0.translate((run * -0.176, -width / 2 - 1, run * -0.01))
cut_0 = neck.cut(bore_0)
drill_1_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(bore / 2, width + 2, cq.Vector(0, 0, -(width + 2) / 2))]
)
drill_1 = drill_1_blank.translate((0, 0, (width + 2) * (0.5)))
axis_1 = drill_1.rotate((0, 0, 0), (1, 0, 0), -90)
bore_1 = axis_1.translate((run * -0.414, -width / 2 - 1, run * -0.018))
cut_1 = cut_0.cut(bore_1)
drill_2_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(eye / 2, width + 2, cq.Vector(0, 0, -(width + 2) / 2))]
)
drill_2 = drill_2_blank.translate((0, 0, (width + 2) * (0.5)))
axis_2 = drill_2.rotate((0, 0, 0), (1, 0, 0), -90)
bore_2 = axis_2.translate((run * -0.803, -width / 2 - 1, run * 0.112))
cut_2 = cut_1.cut(bore_2)
result = cut_2
