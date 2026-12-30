"""Buzzing bridge · Puente móvil de zanfona · CERN-OHL-W-2.0

A narrow heel and a wider free nose support the buzzing string. There is air below the nose at rest. The heel defines the rocking line.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 16))
height = float(PARAM(lambda: height, 11))
gap = float(PARAM(lambda: gap, 0.13))

section = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-width * 0.5, 0),
            (-width * 0.23, 0),
            (-width * 0.17, height * 0.31),
            (width * 0.5, gap),
            (width * 0.5, height * 0.67),
            (width * 0.19, height),
            (-width * 0.5, height),
        )
    )
    .close()
)
shoe_blank = section.extrude(6)
shoe = shoe_blank.translate((-3, 0, 0))
result = shoe
