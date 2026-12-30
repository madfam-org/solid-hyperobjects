"""Waisted soundbox · Caja entallada · CERN-OHL-W-2.0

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
waist = float(PARAM(lambda: waist, 141))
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
    .threePointArc(
        (
            length * 0.58 + (0.054) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0.694) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.184) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0.802) * (width / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.307) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0.722) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.411) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (1) * (waist / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.553) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0.834) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.73) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (1.0) * (width / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.847) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0.916) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.959) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0.594) * (width / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (1) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (0) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.959) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-0.594) * (width / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.847) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-0.916) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.73) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1.0) * (width / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.553) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-0.834) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.411) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1) * (waist / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.307) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-0.722) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0.184) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-0.802) * (width / 2 - (0)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58 + (0.054) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-0.694) * (width / 2 - (0)) * 1,
        ),
        (
            length * 0.58 + (0) * (length - 0) * 1 - 0.58 * (length - (0)) * 1,
            (-1) * (shoulder / 2 - (0)) * 1,
        ),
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
    .threePointArc(
        (
            length * 0.58
            + (0.054) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0.694) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.184) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0.802) * (width / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.307) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0.722) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.411) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (1) * (waist / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.553) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0.834) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.73) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (1.0) * (width / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.847) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0.916) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.959) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0.594) * (width / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (1) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (0) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.959) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-0.594) * (width / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.847) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-0.916) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.73) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1.0) * (width / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.553) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-0.834) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.411) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1) * (waist / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.307) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-0.722) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0.184) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-0.802) * (width / 2 - (wall)) * 1,
        ),
    )
    .threePointArc(
        (
            length * 0.58
            + (0.054) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-0.694) * (width / 2 - (wall)) * 1,
        ),
        (
            length * 0.58
            + (0) * (length - 2 * wall) * 1
            - 0.58 * (length - (2 * wall)) * 1,
            (-1) * (shoulder / 2 - (wall)) * 1,
        ),
    )
    .close()
)
inside = inside_edge.extrude(air)
core = inside.translate((0, 0, back))
cup = outside.cut(core)
case = cup.translate((0, 0, -depth))
result = case
