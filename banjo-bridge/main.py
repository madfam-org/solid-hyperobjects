"""Three-foot bridge · Puente de tres pies · CERN-OHL-W-2.0

The crown bears on three small rectangular feet. Two openings lighten the bridge and divide its load on the head.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


height = float(PARAM(lambda: height, 12))
width = float(PARAM(lambda: width, 72))
top = float(PARAM(lambda: top, 5))
base = float(PARAM(lambda: base, 5))
span = float(PARAM(lambda: span, 9))

deck_blank = (
    cq.Workplane("XY").rect(base, width).extrude(top).translate((0, 0, -(top) / 2))
)
deck = deck_blank.translate((0, 0, (height - top) + ((top) * (0.5))))
foot_0_blank = (
    cq.Workplane("XY")
    .rect(base, span)
    .extrude(height - top * 0.6)
    .translate((0, 0, -(height - top * 0.6) / 2))
)
foot_0 = foot_0_blank.translate(
    (0, -1 * (width - span) / 2, (height - top * 0.6) * (0.5))
)
bridge_0 = deck.union(foot_0)
foot_1_blank = (
    cq.Workplane("XY")
    .rect(base, span)
    .extrude(height - top * 0.6)
    .translate((0, 0, -(height - top * 0.6) / 2))
)
foot_1 = foot_1_blank.translate(
    (0, 0 * (width - span) / 2, (height - top * 0.6) * (0.5))
)
bridge_1 = bridge_0.union(foot_1)
foot_2_blank = (
    cq.Workplane("XY")
    .rect(base, span)
    .extrude(height - top * 0.6)
    .translate((0, 0, -(height - top * 0.6) / 2))
)
foot_2 = foot_2_blank.translate(
    (0, 1 * (width - span) / 2, (height - top * 0.6) * (0.5))
)
bridge_2 = bridge_1.union(foot_2)
result = bridge_2
