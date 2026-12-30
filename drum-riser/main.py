"""Drum riser · Tarima de batería · CERN-OHL-W-2.0

A common platform establishes horizontal and vertical datums for the feet. Mounting lanes provide independent left and right position.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 1940))
reach = float(PARAM(lambda: reach, 1060))
stock = float(PARAM(lambda: stock, 22))

platform_blank = (
    cq.Workplane("XY").rect(width, reach).extrude(stock).translate((0, 0, -(stock) / 2))
)
platform = platform_blank.translate((0, 0, (-stock) + ((stock) * (0.5))))
result = platform
