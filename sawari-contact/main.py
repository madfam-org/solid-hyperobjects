"""Buzz contact · Contacto de sawari · CERN-OHL-W-2.0

A low contact strip under the thick string. The lateral tongue rises above its foot. A small positive clearance allows intermittent contact.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


base = float(PARAM(lambda: base, 1.86))
height = float(PARAM(lambda: height, 2.1))
reach = float(PARAM(lambda: reach, 9.17))

foot_blank = (
    cq.Workplane("XY")
    .rect(base, reach + 4)
    .extrude(height * 0.31)
    .translate((0, 0, -(height * 0.31) / 2))
)
foot = foot_blank.translate((0, -reach / 2, (height * 0.31) * (0.5)))
block_blank = (
    cq.Workplane("XY")
    .rect(base, 3)
    .extrude(height * 0.58)
    .translate((0, 0, -(height * 0.58) / 2))
)
block = block_blank.translate((0, -reach, (height * 0.58) * (0.5)))
tip_blank = cq.Workplane("XY").circle(base / 2).extrude(3).translate((0, 0, -(3) / 2))
tip = tip_blank.translate((0, 0, 1.5))
crown = tip.rotate((0, 0, 0), (1, 0, 0), -90)
shoe = foot.union(block)
surface = crown.translate((0, -reach - 1.5, height - base / 2))
ridge = shoe.union(surface)
result = ridge
