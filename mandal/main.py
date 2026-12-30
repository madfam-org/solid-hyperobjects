"""Mandal · Mandal · CERN-OHL-W-2.0

The movable crown sits below the three strings of one course. Its upward stroke takes up the rest clearance. The assembly sets its x position from the chosen interval.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 10))
base = float(PARAM(lambda: base, 2.45))
height = float(PARAM(lambda: height, 9))

crown = (
    cq.Workplane("XZ")
    .moveTo(*(base / 2, 0))
    .lineTo(*(-base / 2, 0))
    .lineTo(*(-base / 2, height - base / 2))
    .threePointArc((0, height), (base / 2, height - base / 2))
    .lineTo(*(base / 2, 0))
    .close()
)
tooth_blank = crown.extrude(width)
tooth = tooth_blank.translate((0, width / 2, 0))
result = tooth
