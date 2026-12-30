"""Harp pedal base · Base de pedales de arpa · CERN-OHL-W-2.0

An end shoe projects past the bottom of the soundbox. The rack carries seven foot controls. In the assembly positive x points down the strings.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 354))
depth = float(PARAM(lambda: depth, 63))
width = float(PARAM(lambda: width, 412))

base_blank = (
    cq.Workplane("XY")
    .rect(length, depth)
    .extrude(width)
    .translate((0, 0, -(width) / 2))
)
base = base_blank.translate(
    (length * 0.5 - 76, -depth / 2, (-width * 0.5) + ((width) * (0.5)))
)
step_blank = (
    cq.Workplane("XY").rect(28, 73).extrude(width).translate((0, 0, -(width) / 2))
)
step = step_blank.translate(
    (length - 90, -depth - 31.5, (-width * 0.5) + ((width) * (0.5)))
)
plinth = base.union(step)
result = plinth
