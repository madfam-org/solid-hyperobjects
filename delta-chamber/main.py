"""Triangular soundbox · Caja triangular · CERN-OHL-W-2.0

Open upper edge for a separate soundboard. The cavity follows the outer contour with allowances for the back, side and end beds. The neck joint is at x zero.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 326))
width = float(PARAM(lambda: width, 227))
shoulder = float(PARAM(lambda: shoulder, 51))
depth = float(PARAM(lambda: depth, 69))
lid = float(PARAM(lambda: lid, 2.3))
back = float(PARAM(lambda: back, 3.2))
wall = float(PARAM(lambda: wall, 4.3))

bottom = depth - lid
air = bottom - back
outside_edge = (
    cq.Workplane("XY")
    .moveTo(
        *(
            length * 0.58 + (0) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1) * (shoulder / 2 - (0)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58 + (0) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (1) * (shoulder / 2 - (0)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58 + (0.94) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (1.0) * (width / 2 - (0)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58 + (1) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (1.0) * (width / 2 - (0)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58 + (1) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1.0) * (width / 2 - (0)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58 + (0.94) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1.0) * (width / 2 - (0)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58 + (0) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1) * (shoulder / 2 - (0)) * 1,
        )
    )
    .close()
)
outside = outside_edge.extrude(bottom)
inside_edge = (
    cq.Workplane("XY")
    .moveTo(
        *(
            length * 0.58
            + (0) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1) * (shoulder / 2 - (wall)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58
            + (0) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (1) * (shoulder / 2 - (wall)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58
            + (0.94) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (1.0) * (width / 2 - (wall)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58
            + (1) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (1.0) * (width / 2 - (wall)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58
            + (1) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1.0) * (width / 2 - (wall)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58
            + (0.94) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1.0) * (width / 2 - (wall)) * 1,
        )
    )
    .lineTo(
        *(
            length * 0.58
            + (0) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1) * (shoulder / 2 - (wall)) * 1,
        )
    )
    .close()
)
inside = inside_edge.extrude(air)
core = inside.translate((0, 0, back))
cup = outside.cut(core)
case = cup.translate((0, 0, -depth))
result = case
