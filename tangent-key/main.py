"""Tangent key · Tecla con tangentes · CERN-OHL-W-2.0

The outer cap rests beyond both drone wires. The two pins stand on a common slider and meet the chanters only after moving through the free stroke.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


reach = float(PARAM(lambda: reach, 82))
stock = float(PARAM(lambda: stock, 3.87))
face = float(PARAM(lambda: face, 5))
pitch = float(PARAM(lambda: pitch, 14))
pin_height = float(PARAM(lambda: pin_height, 35))
height = float(PARAM(lambda: height, 4))
stroke = float(PARAM(lambda: stroke, 4.5))
gauge = float(PARAM(lambda: gauge, 0.79))

bar_blank = (
    cq.Workplane("XY")
    .rect(stock, reach + 27)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
bar = bar_blank.translate((0, (27 - reach) / 2, (height) * (0.5)))
tip_0_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            stock * 0.407, pin_height, cq.Vector(0, 0, -(pin_height) / 2)
        )
    ]
)
tip_0 = tip_0_blank.translate(
    (0, -1 * pitch * 0.5 - stroke - stock * 0.407 - gauge * 0.5, (pin_height) * (0.5))
)
actuator_0 = bar.union(tip_0)
tip_1_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            stock * 0.407, pin_height, cq.Vector(0, 0, -(pin_height) / 2)
        )
    ]
)
tip_1 = tip_1_blank.translate(
    (0, 1 * pitch * 0.5 - stroke - stock * 0.407 - gauge * 0.5, (pin_height) * (0.5))
)
actuator_1 = actuator_0.union(tip_1)
cap_blank = (
    cq.Workplane("XY")
    .rect(face, 8)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
cap = cap_blank.translate((0, 4 - reach, (-0.5) + ((height + 2) * (0.5))))
key = actuator_1.union(cap)
result = key
