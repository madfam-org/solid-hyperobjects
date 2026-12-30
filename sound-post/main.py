"""Soundpost · Alma · CERN-OHL-W-2.0

A removable cylinder reaches from the inside of the belly to the inside of the matching back.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 61))
diameter = float(PARAM(lambda: diameter, 6.25))

post_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(diameter / 2, length, cq.Vector(0, 0, -(length) / 2))]
)
post = post_blank.translate((0, 0, (-length) + ((length) * (0.5))))
result = post
