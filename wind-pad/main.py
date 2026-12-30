"""Tone hole pad · Zapatilla de llave · CERN-OHL-W-2.0

Cylindrical sealing pad with a raised cup and circular finger touch. The lower face sits flush on the chimney at closure.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 11))
lip = float(PARAM(lambda: lip, 0.65))
depth = float(PARAM(lambda: depth, 4.3))

pad_blank = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(depth * 0.55)
    .translate((0, 0, -(depth * 0.55) / 2))
)
pad = pad_blank.translate((0, 0, (depth * 0.55) * (0.5)))
cup_blank = (
    cq.Workplane("XY")
    .circle(diameter / 2 + lip)
    .extrude(depth * 0.49)
    .translate((0, 0, -(depth * 0.49) / 2))
)
cup = cup_blank.translate((0, 0, (depth * 0.45) + ((depth * 0.49) * (0.5))))
plate = pad.union(cup)
button_blank = (
    cq.Workplane("XY")
    .circle(diameter * 0.36)
    .extrude(depth * 0.4)
    .translate((0, 0, -(depth * 0.4) / 2))
)
button = button_blank.translate((0, 0, (depth * 0.8) + ((depth * 0.4) * (0.5))))
cap = plate.union(button)
result = cap
