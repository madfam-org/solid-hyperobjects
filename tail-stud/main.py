"""Tailpiece ferrule · Casquillo de cordal · CERN-OHL-W-2.0

Small ferrule at the tail. The afterlength leaves the leading edge toward negative x. It is a structural string with no separate playing target.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


base = float(PARAM(lambda: base, 5))
width = float(PARAM(lambda: width, 4))
rise = float(PARAM(lambda: rise, 1.6))

stud_blank = (
    cq.Workplane("XY").rect(base, width).extrude(rise).translate((0, 0, -(rise) / 2))
)
stud = stud_blank.translate((base / 2, 0, (rise) * (0.5)))
result = stud
