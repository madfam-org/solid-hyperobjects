"""Qanun table · Tapa de qanun · CERN-OHL-W-2.0

The lid bears on the shell ledge. Each string course has its own bearing datum and can slide along the projected length of the wire.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


left_a = float(PARAM(lambda: left_a, 873))
left_b = float(PARAM(lambda: left_b, 192))
right_a = float(PARAM(lambda: right_a, 54))
right_b = float(PARAM(lambda: right_b, 54))
width = float(PARAM(lambda: width, 391))
stock = float(PARAM(lambda: stock, 2.7))
hole = float(PARAM(lambda: hole, 56))
port_x = float(PARAM(lambda: port_x, -214))
window = float(PARAM(lambda: window, 42))

contour = (
    cq.Workplane("XY")
    .polyline(((-left_a, 0), (right_a, 0), (right_b, width), (-left_b, width)))
    .close()
)
plate = contour.extrude(stock)
drill_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(hole * 0.5, stock + 2, cq.Vector(0, 0, -(stock + 2) / 2))]
)
drill = drill_blank.translate((port_x, width / 2, (-1) + ((stock + 2) * (0.5))))
sound_port = plate.cut(drill)
slot_0_blank = (
    cq.Workplane("XY")
    .rect(window, width * 0.19)
    .extrude(stock + 2)
    .translate((0, 0, -(stock + 2) / 2))
)
slot_0 = slot_0_blank.translate((0, width * 1 / 8, (-1) + ((stock + 2) * (0.5))))
opening_0 = sound_port.cut(slot_0)
slot_1_blank = (
    cq.Workplane("XY")
    .rect(window, width * 0.19)
    .extrude(stock + 2)
    .translate((0, 0, -(stock + 2) / 2))
)
slot_1 = slot_1_blank.translate((0, width * 3 / 8, (-1) + ((stock + 2) * (0.5))))
opening_1 = opening_0.cut(slot_1)
slot_2_blank = (
    cq.Workplane("XY")
    .rect(window, width * 0.19)
    .extrude(stock + 2)
    .translate((0, 0, -(stock + 2) / 2))
)
slot_2 = slot_2_blank.translate((0, width * 5 / 8, (-1) + ((stock + 2) * (0.5))))
opening_2 = opening_1.cut(slot_2)
slot_3_blank = (
    cq.Workplane("XY")
    .rect(window, width * 0.19)
    .extrude(stock + 2)
    .translate((0, 0, -(stock + 2) / 2))
)
slot_3 = slot_3_blank.translate((0, width * 7 / 8, (-1) + ((stock + 2) * (0.5))))
opening_3 = opening_2.cut(slot_3)
result = opening_3
