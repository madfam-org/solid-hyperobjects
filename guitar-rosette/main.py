"""Rosette · CERN-OHL-W-2.0

A single annular wood inlay. The bottom sits in the soundboard
groove at z = 0. Keep three millimetres of wood clear of the hole.
"""

import cadquery as cq


def PARAM(getter, default):
    """Manifest parameters arrive as globals in the CAD sandbox."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


hole_diameter = float(PARAM(lambda: hole_diameter, 87.0))
ring_width = float(PARAM(lambda: ring_width, 6.0))
ring_depth = float(PARAM(lambda: ring_depth, 0.7))

r = hole_diameter / 2 + 3
result = cq.Workplane("XY").circle(r + ring_width).circle(r).extrude(ring_depth)
