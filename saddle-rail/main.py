"""Multi-string bridge rail · Puente de selletas individuales · CERN-OHL-W-2.0

The flat base supports a row of separate saddle blocks. A raised rear bar carries the returning ends. The strings depart from the assembly datum at x zero.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 76))
floor = float(PARAM(lambda: floor, 3.5))
approach = float(PARAM(lambda: approach, 8))
run = float(PARAM(lambda: run, 28))
lip = float(PARAM(lambda: lip, 4))
rise = float(PARAM(lambda: rise, 8.1))

deck_blank = (
    cq.Workplane("XY")
    .rect(approach + run, width)
    .extrude(floor)
    .translate((0, 0, -(floor) / 2))
)
deck = deck_blank.translate(((run - approach) / 2, 0, (floor) * (0.5)))
stop_blank = (
    cq.Workplane("XY").rect(lip, width).extrude(rise).translate((0, 0, -(rise) / 2))
)
stop = stop_blank.translate((run - lip / 2, 0, (floor) + ((rise) * (0.5))))
bridge = deck.union(stop)
result = bridge
