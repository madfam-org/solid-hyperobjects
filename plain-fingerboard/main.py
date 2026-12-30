"""Plain fingerboard · Diapasón liso · CERN-OHL-W-2.0

A tapered surface without fixed frets. The upper face accepts continuous stopping and a row of optional tied crowns.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


nut = float(PARAM(lambda: nut, 50))
width = float(PARAM(lambda: width, 65))
length = float(PARAM(lambda: length, 302))
stock = float(PARAM(lambda: stock, 4.8))

taper = (
    cq.Workplane("XY")
    .polyline(((0, -nut / 2), (length, -width / 2), (length, width / 2), (0, nut / 2)))
    .close()
)
board = taper.extrude(stock)
result = board
