"""Waisted soundboard · Tapa entallada · CERN-OHL-W-2.0

Flat soundboard with positions for a separate bridge and three transverse bars. A through port opens directly into the cavity.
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
stock = float(PARAM(lambda: stock, 2.3))
mouth_x = float(PARAM(lambda: mouth_x, 116))
port = float(PARAM(lambda: port, 55))

form = (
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
blank = form.extrude(stock)
mouth_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(port / 2, stock + 2, cq.Vector(0, 0, -(stock + 2) / 2))]
)
mouth = mouth_blank.translate((mouth_x, 0, (-1) + ((stock + 2) * (0.5))))
plate = blank.cut(mouth)
result = plate
