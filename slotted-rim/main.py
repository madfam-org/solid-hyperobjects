"""Tambourine frame · Marco de pandereta · CERN-OHL-W-2.0

Eight radial windows interrupt the rim between two continuous bands. Local z is the head normal. Each window has a flat landing for a captive pin.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 254))
depth = float(PARAM(lambda: depth, 59))
wall = float(PARAM(lambda: wall, 9))
window_height = float(PARAM(lambda: window_height, 21))
window_width = float(PARAM(lambda: window_width, 55))

r = diameter / 2
radius = r - wall / 2
outer_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r, depth, cq.Vector(0, 0, -(depth) / 2))]
)
outer = outer_blank.translate((0, 0, (depth) * (0.5)))
inner_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(r - wall, depth + 2, cq.Vector(0, 0, -(depth + 2) / 2))]
)
inner = inner_blank.translate((0, 0, (-1) + ((depth + 2) * (0.5))))
ring = outer.cut(inner)
window_blank = (
    cq.Workplane("XY")
    .rect(window_width, wall + 36)
    .extrude(window_height)
    .translate((0, 0, -(window_height) / 2))
)
window = window_blank.translate(
    (0, radius, ((depth - window_height) / 2) + ((window_height) * (0.5)))
)
bent_0 = ring.cut(window)
opening_1 = window.rotate((0, 0, 0), (0, 0, 1), 45)
bent_1 = bent_0.cut(opening_1)
opening_2 = window.rotate((0, 0, 0), (0, 0, 1), 90)
bent_2 = bent_1.cut(opening_2)
opening_3 = window.rotate((0, 0, 0), (0, 0, 1), 135)
bent_3 = bent_2.cut(opening_3)
opening_4 = window.rotate((0, 0, 0), (0, 0, 1), 180)
bent_4 = bent_3.cut(opening_4)
opening_5 = window.rotate((0, 0, 0), (0, 0, 1), 225)
bent_5 = bent_4.cut(opening_5)
opening_6 = window.rotate((0, 0, 0), (0, 0, 1), 270)
bent_6 = bent_5.cut(opening_6)
opening_7 = window.rotate((0, 0, 0), (0, 0, 1), 315)
bent_7 = bent_6.cut(opening_7)
result = bent_7
