"""Brace · CERN-OHL-W-2.0

A spruce strip with two feathered ends. Centre of the glue face at
the origin. The long axis is x, with the ridge in the +z direction.
"""

import cadquery as cq


def PARAM(getter, default):
    """Manifest parameters arrive as globals in the CAD sandbox."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bar_length = float(PARAM(lambda: bar_length, 194.0))
bar_width = float(PARAM(lambda: bar_width, 5.6))
bar_height = float(PARAM(lambda: bar_height, 5.4))
ramp_length = float(PARAM(lambda: ramp_length, 46.0))
tip_height = float(PARAM(lambda: tip_height, 1.2))

a = bar_length / 2
b = a - ramp_length
h = bar_height
section = [(-a, 0), (a, 0), (a, tip_height), (b, h), (-b, h), (-a, tip_height)]
result = (
    cq.Workplane("XZ")
    .polyline(section)
    .close()
    .extrude(bar_width)
    .translate((0, bar_width / 2, 0))
)
