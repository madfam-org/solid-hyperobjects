"""Rectangular bridge skin · Parche rectangular de puente · CERN-OHL-W-2.0

A purchased rectangular patch spanning one opening. An overlap on all four edges defines the adhesive land. A bridge foot stands at its centre.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


span = float(PARAM(lambda: span, 42))
land = float(PARAM(lambda: land, 6))
width = float(PARAM(lambda: width, 85))
stock = float(PARAM(lambda: stock, 0.38))

film_blank = (
    cq.Workplane("XY")
    .rect(span + 2 * land, width)
    .extrude(stock)
    .translate((0, 0, -(stock) / 2))
)
film = film_blank.translate((0, 0, (stock) * (0.5)))
result = film
