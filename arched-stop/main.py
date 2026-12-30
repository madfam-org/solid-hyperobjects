"""Raised fret · Traste elevado · CERN-OHL-W-2.0

A raised arched fret spans a second bank of strings. Two flat feet take the seating load. The crown curves gently across the playing width.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


span = float(PARAM(lambda: span, 60))
sag = float(PARAM(lambda: sag, 1.67))
height = float(PARAM(lambda: height, 22))
wall = float(PARAM(lambda: wall, 4))
stock = float(PARAM(lambda: stock, 3.16))

half = span * 0.5
section = (
    cq.Workplane("YZ")
    .moveTo(*(-half + wall, 0))
    .lineTo(*(-half, 0))
    .lineTo(*(-half, height - sag))
    .threePointArc((0, height), (half, height - sag))
    .lineTo(*(half, 0))
    .lineTo(*(half - wall, 0))
    .lineTo(*(half - wall, height - sag - wall))
    .threePointArc((0, height - wall), (-half + wall, height - sag - wall))
    .lineTo(*(-half + wall, 0))
    .close()
)
arch_blank = section.extrude(stock)
arch = arch_blank.translate((-stock * 0.5, 0, 0))
result = arch
