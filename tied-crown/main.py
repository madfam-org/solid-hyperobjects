"""Tied fret crown · Corona de traste atado · CERN-OHL-W-2.0

A round crown on a narrow flattened seat. The coordinate of the crown comes from its location in the assembly and can move independently of the other ties.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 48))
diameter = float(PARAM(lambda: diameter, 1.2))
height = float(PARAM(lambda: height, 0.91))

cord = (
    cq.Workplane("XZ")
    .moveTo(*(0.5 * diameter, 0))
    .lineTo(*(-0.5 * diameter, 0))
    .lineTo(*(-0.5 * diameter, height * 0.34))
    .threePointArc((0, height), (0.5 * diameter, height * 0.34))
    .lineTo(*(0.5 * diameter, 0))
    .close()
)
tie_blank = cord.extrude(width)
tie = tie_blank.translate((0, width / 2, 0))
result = tie
