"""Bell handle · Mango de campana · CERN-OHL-W-2.0

Turned handle with a central waist and rounded stop. The bottom land contacts the crown.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 132))
radius = float(PARAM(lambda: radius, 16.4))

r = radius
grip = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (r, 0),
            (r, length * 0.087),
            (r * 0.65, length * 0.16),
            (r * 0.648, length * 0.34),
            (r * 0.71, length * 0.66),
            (r * 0.768, length * 0.78),
            (r, length * 0.85),
            (r, length * 0.915),
            (r * 0.81, length * 0.964),
            (r * 0.56, length),
            (0, length),
        )
    )
    .close()
)
handle = grip.revolve(360, (0, 0), (0, 1))
result = handle
