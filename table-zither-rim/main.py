"""Table zither rim · Aro de cítara de mesa · CERN-OHL-W-2.0

An integral back and rim. Independent left and right slopes can follow the path of both bass and treble courses. The upper ledge is at zero.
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
depth = float(PARAM(lambda: depth, 47))
wall = float(PARAM(lambda: wall, 11))
back = float(PARAM(lambda: back, 3.9))

perimeter = (
    cq.Workplane("XY")
    .polyline(((-left_a, 0), (right_a, 0), (right_b, width), (-left_b, width)))
    .close()
)
blank_blank = perimeter.extrude(depth)
blank = blank_blank.translate((0, 0, -depth))
inside = (
    cq.Workplane("XY")
    .polyline(
        (
            (-(left_a + (left_b - left_a) * wall / width - wall), wall),
            ((right_a + (right_b - right_a) * wall / width - wall), wall),
            ((right_b + (right_a - right_b) * wall / width - wall), width - wall),
            (-(left_b + (left_a - left_b) * wall / width - wall), width - wall),
        )
    )
    .close()
)
cavity_blank = inside.extrude(depth + 1)
cavity = cavity_blank.translate((0, 0, back - depth))
vessel = blank.cut(cavity)
result = vessel
