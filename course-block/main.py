"""Course bearing block · Apoyo de orden · CERN-OHL-W-2.0

A bearing block places a course at any distance along its lane. The cross rail on its upper face receives individual string witnesses.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


base = float(PARAM(lambda: base, 6))
width = float(PARAM(lambda: width, 10))
height = float(PARAM(lambda: height, 11))

block_blank = (
    cq.Workplane("XY")
    .rect(base, width)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
block = block_blank.translate((0, 0, (height) * (0.5)))
result = block
