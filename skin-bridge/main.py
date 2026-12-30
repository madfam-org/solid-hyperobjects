"""Membrane bridge · Puente para membrana · CERN-OHL-W-2.0

A short light bridge rests on a stretched membrane. A broad central arch leaves a foot at each end.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 56))
height = float(PARAM(lambda: height, 5.7))
stock = float(PARAM(lambda: stock, 5))

section = (
    cq.Workplane("YZ")
    .moveTo(*(-width / 2, height * 0.46))
    .lineTo(*(-width / 2, 0))
    .lineTo(*(-width * 0.36, 0))
    .threePointArc((0, height * 0.35), (width * 0.36, 0))
    .lineTo(*(width / 2, 0))
    .lineTo(*(width / 2, height * 0.46))
    .lineTo(*(width * 0.45, height))
    .lineTo(*(-width * 0.45, height))
    .lineTo(*(-width / 2, height * 0.46))
    .close()
)
koma_blank = section.extrude(stock)
koma = koma_blank.translate((-stock / 2, 0, 0))
result = koma
