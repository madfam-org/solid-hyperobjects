"""Drum membrane · Parche de tambor · CERN-OHL-W-2.0

A single tensioned film in its unloaded, flat position. Thickness changes the moving mass. The thin sheet turns down beyond the hoop and wraps around the flesh ring.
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
stock = float(PARAM(lambda: stock, 0.254))
fold = float(PARAM(lambda: fold, 5.6))

r = diameter / 2
formed_section = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (r + 0.24, 0),
            (r + 0.24, -fold + 1.4),
            (r + 0.05, -fold + 1),
            (r + 0.05, -fold + 0.32),
            (r + 0.42, -fold),
            (r + 1.53, -fold),
            (r + 1.8, -fold + 0.28),
            (r + 1.8, -fold + 1.2),
            (r + 0.24 + stock, -fold + 1.64),
            (r + 0.24 + stock, 0),
            (r + 0.24, stock),
            (0, stock),
        )
    )
    .close()
)
film = formed_section.revolve(360, (0, 0), (0, 1))
result = film
