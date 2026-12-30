"""Percussion stand · Pie de percusión · CERN-OHL-W-2.0

A fixed post on a round foot with a narrower head. The head fits under a radial shoe or under a cymbal hub.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


height = float(PARAM(lambda: height, 682))
stem = float(PARAM(lambda: stem, 12))
foot = float(PARAM(lambda: foot, 44))

plate_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(foot, 5, cq.Vector(0, 0, -(5) / 2))]
)
plate = plate_blank.translate((0, 0, 2.5))
shaft_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(stem, height * 0.46, cq.Vector(0, 0, -(height * 0.46) / 2))]
)
shaft = shaft_blank.translate((0, 0, (4.5) + ((height * 0.46) * (0.5))))
tip_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(7, height * 0.54, cq.Vector(0, 0, -(height * 0.54) / 2))]
)
tip = tip_blank.translate((0, 0, (height * 0.46) + ((height * 0.54) * (0.5))))
trunk = plate.union(shaft)
mount = trunk.union(tip)
result = mount
