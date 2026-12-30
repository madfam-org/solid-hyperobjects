"""Open flue pipe · Tubo labial abierto · CERN-OHL-W-2.0

Vertical pipe with a mouth facing the player. Air enters through the circular foot. The length parameter begins halfway up the window.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 522))
foot = float(PARAM(lambda: foot, 95))
bore = float(PARAM(lambda: bore, 47))
wall = float(PARAM(lambda: wall, 1.1))
cutup = float(PARAM(lambda: cutup, 0.184))
width = float(PARAM(lambda: width, 0.69))
slit = float(PARAM(lambda: slit, 0.018))

r = bore / 2
c = bore * cutup
total = length + foot + c / 2
lip = width * bore
gap = slit * bore
stock_blank = (
    cq.Workplane("XY").circle(r + wall).extrude(total).translate((0, 0, -(total) / 2))
)
stock = stock_blank.translate((0, 0, (total) * (0.5)))
airway_blank = (
    cq.Workplane("XY").circle(r).extrude(total + 2).translate((0, 0, -(total + 2) / 2))
)
airway = airway_blank.translate((0, 0, (-1) + ((total + 2) * (0.5))))
tube = stock.cut(airway)
window_blank = (
    cq.Workplane("XY").rect(lip, r + wall + 2).extrude(c).translate((0, 0, -(c) / 2))
)
window = window_blank.translate((0, -(r + wall) / 2 - 1, (foot) + ((c) * (0.5))))
mouth = tube.cut(window)
block_blank = (
    cq.Workplane("XY")
    .circle(r + wall / 2)
    .extrude(bore * 0.09)
    .translate((0, 0, -(bore * 0.09) / 2))
)
block = block_blank.translate((0, 0, (foot - bore * 0.09) + ((bore * 0.09) * (0.5))))
with_block = mouth.union(block)
windway_blank = (
    cq.Workplane("XY")
    .rect(lip * 0.9, gap)
    .extrude(bore * 0.14)
    .translate((0, 0, -(bore * 0.14) / 2))
)
windway = windway_blank.translate(
    (0, -bore * 0.32, (foot - bore * 0.1) + ((bore * 0.14) * (0.5)))
)
pipe = with_block.cut(windway)
result = pipe
