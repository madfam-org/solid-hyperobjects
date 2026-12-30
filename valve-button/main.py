"""Valve button · Pulsador de válvula · CERN-OHL-W-2.0

A metal stem and a flanged finger cap at its home position.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


rise = float(PARAM(lambda: rise, 28))
width = float(PARAM(lambda: width, 17.5))
depth = float(PARAM(lambda: depth, 4.2))

stem_blank = (
    cq.Workplane("XY")
    .circle(width * 0.17)
    .extrude(rise - depth * 0.7)
    .translate((0, 0, -(rise - depth * 0.7) / 2))
)
stem = stem_blank.translate((0, 0, (rise - depth * 0.7) * (0.5)))
cap_blank = (
    cq.Workplane("XY")
    .circle(width * 0.5)
    .extrude(depth)
    .translate((0, 0, -(depth) / 2))
)
cap = cap_blank.translate((0, 0, (rise - depth) + ((depth) * (0.5))))
button = stem.union(cap)
result = button
