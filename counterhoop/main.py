"""Drum counterhoop · Aro tensor · CERN-OHL-W-2.0

The lower land clamps the film to the bearing. A rolled lip stiffens the upper edge.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 355.6))
rise = float(PARAM(lambda: rise, 14))
stock = float(PARAM(lambda: stock, 1.85))
grip = float(PARAM(lambda: grip, 5.4))
lip = float(PARAM(lambda: lip, 2.4))

r = diameter / 2
section = (
    cq.Workplane("XZ")
    .polyline(
        (
            (r - grip, 0),
            (r, 0),
            (r, rise - stock),
            (r + lip, rise - stock),
            (r + lip, rise),
            (r - stock, rise),
            (r - stock, stock),
            (r - grip, stock),
        )
    )
    .close()
)
rim = section.revolve(360, (0, 0), (0, 1))
result = rim
