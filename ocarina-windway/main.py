"""Ocarina windway · Canal de ocarina · CERN-OHL-W-2.0

A low rectangular jet aimed along positive y. Its outlet is flush with the near edge of the vessel window.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 14.2))
length = float(PARAM(lambda: length, 49))
height = float(PARAM(lambda: height, 11))
sill = float(PARAM(lambda: sill, 0.86))
gap = float(PARAM(lambda: gap, 1))

stock_blank = (
    cq.Workplane("XY")
    .rect(width, length)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
stock = stock_blank.translate((0, -length / 2, (height) * (0.5)))
airway_blank = (
    cq.Workplane("XY")
    .rect(width * 0.58, length + 2)
    .extrude(gap)
    .translate((0, 0, -(gap) / 2))
)
airway = airway_blank.translate((0, -length / 2, (sill) + ((gap) * (0.5))))
channel = stock.cut(airway)
bevel = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-length - 1, height * 0.58),
            (-length * 0.32, height + 0.1),
            (-length - 1, height + 1),
        )
    )
    .close()
)
plane_blank = bevel.extrude(width + 2)
plane = plane_blank.translate((-width / 2 - 1, 0, 0))
duct = channel.cut(plane)
result = duct
