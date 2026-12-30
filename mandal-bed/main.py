"""Mandal rail · Carril de mandales · CERN-OHL-W-2.0

One row carries the string witnesses at its low end and the line of moving bearings at increasing distances from the nut.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


run = float(PARAM(lambda: run, 61))
base = float(PARAM(lambda: base, 6))
width = float(PARAM(lambda: width, 12))
height = float(PARAM(lambda: height, 22))

bank_blank = (
    cq.Workplane("XY")
    .rect(run + base, width)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
bank = bank_blank.translate(((run - base) / 2, 0, (height) * (0.5)))
result = bank
