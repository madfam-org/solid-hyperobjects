"""Bore section · Tramo de conducto · CERN-OHL-W-2.0

Straight-sided bore with independent entrance and exit diameters. Equal values give a cylinder.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 191))
bore = float(PARAM(lambda: bore, 16))
exit_diameter = float(PARAM(lambda: exit_diameter, 19.3))
wall = float(PARAM(lambda: wall, 1.5))

pipe_profile = (
    cq.Workplane("XZ")
    .polyline(
        (
            (bore / 2, 0),
            ((bore / 2) + (wall), 0),
            ((exit_diameter / 2) + (wall), length),
            (exit_diameter / 2, length),
        )
    )
    .close()
)
pipe = pipe_profile.revolve(360, (0, 0), (0, 1))
result = pipe
