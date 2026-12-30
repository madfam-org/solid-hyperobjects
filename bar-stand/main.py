"""Tone bar stand · Bastidor de láminas · CERN-OHL-W-2.0

A central beam carries a lower row on the near face and a higher row on the opposite face. Two trestles sit outside the sounding cells.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 1790))
height = float(PARAM(lambda: height, 795))
rise = float(PARAM(lambda: rise, 38))
span = float(PARAM(lambda: span, 510))

beam_blank = (
    cq.Workplane("XY")
    .rect(width, 48)
    .extrude(rise + 22)
    .translate((0, 0, -(rise + 22) / 2))
)
beam = beam_blank.translate((0, 0, (-11) + ((rise + 22) * (0.5))))
post_0_blank = (
    cq.Workplane("XY")
    .rect(40, 58)
    .extrude(height + rise - 14)
    .translate((0, 0, -(height + rise - 14) / 2))
)
post_0 = post_0_blank.translate(
    (-(width / 2 - 20), 0, (25 - height) + ((height + rise - 14) * (0.5)))
)
foot_0_blank = (
    cq.Workplane("XY").rect(40, span).extrude(25).translate((0, 0, -(25) / 2))
)
foot_0 = foot_0_blank.translate((-(width / 2 - 20), 0, (-height) + (12.5)))
trestle_0 = post_0.union(foot_0)
leg_0 = beam.union(trestle_0)
post_1_blank = (
    cq.Workplane("XY")
    .rect(40, 58)
    .extrude(height + rise - 14)
    .translate((0, 0, -(height + rise - 14) / 2))
)
post_1 = post_1_blank.translate(
    ((width / 2 - 20), 0, (25 - height) + ((height + rise - 14) * (0.5)))
)
foot_1_blank = (
    cq.Workplane("XY").rect(40, span).extrude(25).translate((0, 0, -(25) / 2))
)
foot_1 = foot_1_blank.translate(((width / 2 - 20), 0, (-height) + (12.5)))
trestle_1 = post_1.union(foot_1)
leg_1 = leg_0.union(trestle_1)
result = leg_1
