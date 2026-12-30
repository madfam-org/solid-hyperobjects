"""Wheel fiddle table · Tapa de zanfona · CERN-OHL-W-2.0

Two round air ports flank the key box. The wheel enters through a transverse slot. Opposed rails carry independent string bearings on either side of the wheel.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


scale = float(PARAM(lambda: scale, 360))
tail = float(PARAM(lambda: tail, 78))
head = float(PARAM(lambda: head, 69))
width = float(PARAM(lambda: width, 281))
table = float(PARAM(lambda: table, 3.13))
slot = float(PARAM(lambda: slot, 17))
opening = float(PARAM(lambda: opening, 180))
setback = float(PARAM(lambda: setback, 50))
port = float(PARAM(lambda: port, 36))

edge = (
    cq.Workplane("XY")
    .moveTo(*(-head + 0, -(width - 2 * 0) * 0.186))
    .lineTo(*(-head + 0, (width - 2 * 0) * 0.186))
    .threePointArc(
        (scale * 0.066, (width - 2 * 0) * 0.389),
        (scale * 0.385, (width - 2 * 0) * 0.297),
    )
    .threePointArc(
        (scale * 0.55, (width - 2 * 0) * 0.274), (scale * 0.68, (width - 2 * 0) * 0.419)
    )
    .threePointArc(
        (scale * 0.921, (width - 2 * 0) * 0.502),
        (scale + tail - 0, (width - 2 * 0) * 0.244),
    )
    .lineTo(*(scale + tail - 0, -(width - 2 * 0) * 0.244))
    .threePointArc(
        (scale * 0.921, -(width - 2 * 0) * 0.502),
        (scale * 0.68, -(width - 2 * 0) * 0.419),
    )
    .threePointArc(
        (scale * 0.55, -(width - 2 * 0) * 0.274),
        (scale * 0.385, -(width - 2 * 0) * 0.297),
    )
    .threePointArc(
        (scale * 0.066, -(width - 2 * 0) * 0.389), (-head + 0, -(width - 2 * 0) * 0.186)
    )
    .close()
)
deck_blank = edge.extrude(table)
deck = deck_blank.translate((0, 0, -table))
relief_blank = (
    cq.Workplane("XY")
    .rect(slot, opening)
    .extrude(table + 2)
    .translate((0, 0, -(table + 2) / 2))
)
relief = relief_blank.translate(
    (scale - setback, 0, (-table - 1) + ((table + 2) * (0.5)))
)
slotted = deck.cut(relief)
port_0_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(port / 2, table + 2, cq.Vector(0, 0, -(table + 2) / 2))]
)
port_0 = port_0_blank.translate(
    (scale * 0.39, width * -1 * 0.19, (-table - 1) + ((table + 2) * (0.5)))
)
cut_0 = slotted.cut(port_0)
port_1_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(port / 2, table + 2, cq.Vector(0, 0, -(table + 2) / 2))]
)
port_1 = port_1_blank.translate(
    (scale * 0.39, width * 1 * 0.19, (-table - 1) + ((table + 2) * (0.5)))
)
cut_1 = cut_0.cut(port_1)
result = cut_1
