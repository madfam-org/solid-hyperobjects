"""Pear soundbox · Caja piriforme · CERN-OHL-W-2.0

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
depth = float(PARAM(lambda: depth, 141))
lid = float(PARAM(lambda: lid, 2.3))
back = float(PARAM(lambda: back, 3.2))
wall = float(PARAM(lambda: wall, 4.3))

bottom = depth - lid
air = bottom - back


# Height above the back and transverse scale of the section.
sections = (
    (0, 0.188),
    (0.047, 0.391),
    (0.124, 0.588),
    (0.239, 0.774),
    (0.373, 0.904),
    (0.54, 0.977),
    (0.666, 1),
    (1, 1),
)


def outline(inset, zoom):
    """Scale the rim path about the same interior point on the centre line."""
    centre = length * 0.58
    span = length - 2 * inset
    neck = shoulder / 2 - inset
    half_width = width / 2 - inset
    return (
        cq.Workplane("XY")
        .moveTo(
            *(
                centre + (0) * span * zoom - 0.58 * span * zoom,
                (-1) * neck * zoom,
            )
        )
        .lineTo(
            *(
                centre + (0) * span * zoom - 0.58 * span * zoom,
                (1) * neck * zoom,
            )
        )
        .threePointArc(
            (
                centre + (0.112) * span * zoom - 0.58 * span * zoom,
                (0.372) * half_width * zoom,
            ),
            (
                centre + (0.264) * span * zoom - 0.58 * span * zoom,
                (0.626) * half_width * zoom,
            ),
        )
        .threePointArc(
            (
                centre + (0.485) * span * zoom - 0.58 * span * zoom,
                (0.918) * half_width * zoom,
            ),
            (
                centre + (0.69) * span * zoom - 0.58 * span * zoom,
                (1.0) * half_width * zoom,
            ),
        )
        .threePointArc(
            (
                centre + (0.85) * span * zoom - 0.58 * span * zoom,
                (0.926) * half_width * zoom,
            ),
            (
                centre + (0.949) * span * zoom - 0.58 * span * zoom,
                (0.596) * half_width * zoom,
            ),
        )
        .threePointArc(
            (
                centre + (1) * span * zoom - 0.58 * span * zoom,
                (0) * half_width * zoom,
            ),
            (
                centre + (0.949) * span * zoom - 0.58 * span * zoom,
                (-0.596) * half_width * zoom,
            ),
        )
        .threePointArc(
            (
                centre + (0.85) * span * zoom - 0.58 * span * zoom,
                (-0.926) * half_width * zoom,
            ),
            (
                centre + (0.69) * span * zoom - 0.58 * span * zoom,
                (-1.0) * half_width * zoom,
            ),
        )
        .threePointArc(
            (
                centre + (0.485) * span * zoom - 0.58 * span * zoom,
                (-0.918) * half_width * zoom,
            ),
            (
                centre + (0.264) * span * zoom - 0.58 * span * zoom,
                (-0.626) * half_width * zoom,
            ),
        )
        .threePointArc(
            (
                centre + (0.112) * span * zoom - 0.58 * span * zoom,
                (-0.372) * half_width * zoom,
            ),
            (
                centre + (0) * span * zoom - 0.58 * span * zoom,
                (-1) * neck * zoom,
            ),
        )
        .close()
    )


def bowl(inset, height):
    wires = []
    for station, zoom in sections:
        wire = outline(inset, zoom).val()
        if station:
            wire = wire.translate((0, 0, height * station))
        wires.append(wire)
    return cq.Workplane("XY").newObject([cq.Solid.makeLoft(wires, True)])


outside = bowl(0, bottom)
inside = bowl(wall, air)
core = inside.translate((0, 0, back))
cup = outside.cut(core)
case = cup.translate((0, 0, -depth))
result = case
