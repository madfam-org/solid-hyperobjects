"""Slotted peghead · Clavijero ranurado · CERN-OHL-W-2.0

A flat or dropped head with two open slots. Each string post is held at the edges of one slot. The offset from the nut is measured horizontally.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 64))
thickness = float(PARAM(lambda: thickness, 13))
drop = float(PARAM(lambda: drop, 34))
run = float(PARAM(lambda: run, 146))
end = float(PARAM(lambda: end, 13))
slot = float(PARAM(lambda: slot, 7.3))

a = width / 2
base_x = -run * 0.235
b = run - 2 * end
leg = -thickness / 2 - drop
top_z = thickness / 2 - drop
angle = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, -thickness / 2),
            (base_x, leg),
            (base_x - b - end, leg),
            (base_x - b - 2 * end, leg + thickness * 0.28),
            (base_x - b - 2 * end, top_z - thickness * 0.18),
            (base_x - b - end, top_z),
            (base_x, top_z),
            (0, thickness / 2),
        )
    )
    .close()
)
base_blank = angle.extrude(width)
base = base_blank.translate((0, a, 0))
groove_0_blank = (
    cq.Workplane("XY")
    .rect(b, slot)
    .extrude(thickness + 2)
    .translate((0, 0, -(thickness + 2) / 2))
)
groove_0 = groove_0_blank.translate(
    (-run * 0.235 - end - b / 2, -width * 0.27, (leg - 1) + ((thickness + 2) * (0.5)))
)
side_0 = base.cut(groove_0)
groove_1_blank = (
    cq.Workplane("XY")
    .rect(b, slot)
    .extrude(thickness + 2)
    .translate((0, 0, -(thickness + 2) / 2))
)
groove_1 = groove_1_blank.translate(
    (-run * 0.235 - end - b / 2, width * 0.27, (leg - 1) + ((thickness + 2) * (0.5)))
)
side_1 = side_0.cut(groove_1)
result = side_1
