"""Extended bridge · Puente extendido · CERN-OHL-W-2.0

Two feet carry a common plate for an extended bridge. The rail runs across the line where the strings last contact the top in the rest configuration.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


height = float(PARAM(lambda: height, 22))
deck = float(PARAM(lambda: deck, 5))
width = float(PARAM(lambda: width, 112))
run = float(PARAM(lambda: run, 25))
tail = float(PARAM(lambda: tail, 6))

crown_blank = (
    cq.Workplane("XY")
    .rect(run + tail, width)
    .extrude(deck)
    .translate((0, 0, -(deck) / 2))
)
crown = crown_blank.translate(
    ((tail - run) * 0.5, 0, (height - deck) + ((deck) * (0.5)))
)
foot_0_blank = (
    cq.Workplane("XY")
    .rect(run + tail, width * 0.26)
    .extrude(height - deck * 0.6)
    .translate((0, 0, -(height - deck * 0.6) / 2))
)
foot_0 = foot_0_blank.translate(
    ((tail - run) * 0.5, -1 * width * 0.37, (height - deck * 0.6) * (0.5))
)
bed_0 = crown.union(foot_0)
foot_1_blank = (
    cq.Workplane("XY")
    .rect(run + tail, width * 0.26)
    .extrude(height - deck * 0.6)
    .translate((0, 0, -(height - deck * 0.6) / 2))
)
foot_1 = foot_1_blank.translate(
    ((tail - run) * 0.5, 1 * width * 0.37, (height - deck * 0.6) * (0.5))
)
bed_1 = bed_0.union(foot_1)
sole_blank = (
    cq.Workplane("XY")
    .rect(2.7, width)
    .extrude(deck * 0.5)
    .translate((0, 0, -(deck * 0.5) / 2))
)
sole = sole_blank.translate((0, 0, (deck * 0.5) * (0.5)))
web = bed_1.union(sole)
result = web
