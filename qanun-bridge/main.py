"""Qanun bridge · Puente de qanun · CERN-OHL-W-2.0

Four feet carry a continuous bridge. The spacing follows the four apertures in the soundboard. The top rail holds the string saddles.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


base = float(PARAM(lambda: base, 8))
width = float(PARAM(lambda: width, 391))
height = float(PARAM(lambda: height, 34))
crown = float(PARAM(lambda: crown, 9))
foot = float(PARAM(lambda: foot, 22))

rail_blank = (
    cq.Workplane("XY")
    .rect(base, width * 0.94)
    .extrude(crown)
    .translate((0, 0, -(crown) / 2))
)
rail = rail_blank.translate((0, width / 2, (height - crown) + ((crown) * (0.5))))
foot_0_blank = (
    cq.Workplane("XY")
    .rect(base, foot)
    .extrude(height - crown * 0.67)
    .translate((0, 0, -(height - crown * 0.67) / 2))
)
foot_0 = foot_0_blank.translate((0, width * 1 / 8, (height - crown * 0.67) * (0.5)))
span_0 = rail.union(foot_0)
foot_1_blank = (
    cq.Workplane("XY")
    .rect(base, foot)
    .extrude(height - crown * 0.67)
    .translate((0, 0, -(height - crown * 0.67) / 2))
)
foot_1 = foot_1_blank.translate((0, width * 3 / 8, (height - crown * 0.67) * (0.5)))
span_1 = span_0.union(foot_1)
foot_2_blank = (
    cq.Workplane("XY")
    .rect(base, foot)
    .extrude(height - crown * 0.67)
    .translate((0, 0, -(height - crown * 0.67) / 2))
)
foot_2 = foot_2_blank.translate((0, width * 5 / 8, (height - crown * 0.67) * (0.5)))
span_2 = span_1.union(foot_2)
foot_3_blank = (
    cq.Workplane("XY")
    .rect(base, foot)
    .extrude(height - crown * 0.67)
    .translate((0, 0, -(height - crown * 0.67) / 2))
)
foot_3 = foot_3_blank.translate((0, width * 7 / 8, (height - crown * 0.67) * (0.5)))
span_3 = span_2.union(foot_3)
result = span_3
