"""Rounded lip ring · Aro de soplo · CERN-OHL-W-2.0

Annular seat for lip vibration. Two rounded radial shoulders lead into a smooth throat.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 33))
wall = float(PARAM(lambda: wall, 7))
length = float(PARAM(lambda: length, 22))

r = bore / 2
s = r + wall
roll = wall * 0.36
rim_profile = (
    cq.Workplane("XZ")
    .moveTo(*(r + roll, 0))
    .lineTo(*(s - roll, 0))
    .threePointArc((s - roll * 0.29, roll * 0.29), (s, roll))
    .lineTo(*(s, length))
    .lineTo(*(r, length))
    .lineTo(*(r, roll))
    .threePointArc((r + roll * 0.29, roll * 0.29), (r + roll, 0))
    .close()
)
rim = rim_profile.revolve(360, (0, 0), (0, 1))
result = rim
