"""Tabla membrane · Parche de tabla · CERN-OHL-W-2.0

The outer skin turns over a synthetic binding cord below the bearing. The edge strike lies outside the separately placed load.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 156))
stock = float(PARAM(lambda: stock, 0.45))

r = diameter / 2
binding = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (r + 0.35, 0),
            (r + 0.35, -4.18),
            (r + 1, -4.8),
            (r + 1.9, -4.8),
            (r + 2.5, -4.1),
            (r + 2.5, -3.4),
            (r + 0.35 + stock, -2.7),
            (r + 0.35 + stock, 0),
            (r + 0.35, stock),
            (0, stock),
        )
    )
    .close()
)
film = binding.revolve(360, (0, 0), (0, 1))
result = film
