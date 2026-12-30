"""Cimbalom table · Tapa de címbalo · CERN-OHL-W-2.0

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


left_a = float(PARAM(lambda: left_a, 1201))
left_b = float(PARAM(lambda: left_b, 976))
right_a = float(PARAM(lambda: right_a, 219))
right_b = float(PARAM(lambda: right_b, 54))
width = float(PARAM(lambda: width, 750))
stock = float(PARAM(lambda: stock, 3.4))
hole = float(PARAM(lambda: hole, 56))
port_x = float(PARAM(lambda: port_x, -214))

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
result = sound_port
