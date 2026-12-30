"""Arched belly · Tapa abovedada · CERN-OHL-W-2.0

Thirty-five longitudinal stations. The upper and lower profiles in every transverse section are separated by the plate gauge. A flat centre strip supports the post and the bar. Flat lands bear against the ribs.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 355))
neck = float(PARAM(lambda: neck, 37))
upper = float(PARAM(lambda: upper, 166))
middle = float(PARAM(lambda: middle, 111))
lower = float(PARAM(lambda: lower, 205))
tail = float(PARAM(lambda: tail, 35))
height = float(PARAM(lambda: height, 15))
land = float(PARAM(lambda: land, 21))
ledge = float(PARAM(lambda: ledge, 6))
stock = float(PARAM(lambda: stock, 3))
port_x = float(PARAM(lambda: port_x, 0.5327))
opening = float(PARAM(lambda: opening, 74))
eye = float(PARAM(lambda: eye, 9.4))
offset = float(PARAM(lambda: offset, 35))


# (distance along the plate, reference width, fraction of width, fraction of arch height)
stations = [
    (0, neck, 1, 0),
    (0.024, upper, 0.514, 0),
    (0.046, upper, 0.687, 0.048),
    (0.075, upper, 0.811, 0.169),
    (0.111, upper, 0.903, 0.33),
    (0.152, upper, 0.972, 0.512),
    (0.206, upper, 1, 0.692),
    (0.247, upper, 0.975, 0.802),
    (0.286, upper, 0.923, 0.887),
    (0.318, upper, 0.877, 0.933),
    (0.342, upper, 0.87, 0.956),
    (0.357, upper, 0.904, 0.972),
    (0.369, upper, 0.865, 0.977),
    (0.38, middle, 1.144, 0.984),
    (0.405, middle, 1.047, 1),
    (0.443, middle, 1, 1),
    (0.485, middle, 1.008, 1),
    (0.515, middle, 1.064, 1),
    (0.54, middle, 1.181, 1),
    (0.555, lower, 0.751, 1),
    (0.565, lower, 0.806, 1),
    (0.58, lower, 0.773, 1),
    (0.603, lower, 0.786, 1),
    (0.637, lower, 0.837, 1),
    (0.671, lower, 0.902, 0.985),
    (0.71, lower, 0.956, 0.942),
    (0.758, lower, 0.995, 0.877),
    (0.801, lower, 1, 0.792),
    (0.836, lower, 0.98, 0.709),
    (0.879, lower, 0.925, 0.574),
    (0.918, lower, 0.831, 0.399),
    (0.948, lower, 0.699, 0.199),
    (0.969, lower, 0.55, 0.066),
    (0.984, lower, 0.383, 0),
    (1, tail, 1, 0),
]


def transverse_profile(w, h):
    """Circular flanks between a central land and flat rim seats. Ends lie flat."""
    if h == 0:
        return (
            cq.Workplane("XY")
            .moveTo(*(-(w), 0))
            .lineTo(*(-(w), stock))
            .lineTo(*(-(w - (w * 0.15)), stock))
            .lineTo(*(-(w * 0.26), (h + stock)))
            .lineTo(*((w * 0.26), (h + stock)))
            .lineTo(*((w - (w * 0.15)), stock))
            .lineTo(*(w, stock))
            .lineTo(*(w, 0))
            .lineTo(*((w - (w * 0.15)), 0))
            .lineTo(*((w * 0.26), h))
            .lineTo(*(-(w * 0.26), h))
            .lineTo(*(-(w - (w * 0.15)), 0))
            .lineTo(*(-(w), 0))
            .close()
        )
    return (
        cq.Workplane("XY")
        .moveTo(*(-(w), 0))
        .lineTo(*(-(w), stock))
        .lineTo(*(-(w - ledge), stock))
        .threePointArc(
            (-((land + (w - ledge)) / 2), (0.737 * h + stock)), (-(land), (h + stock))
        )
        .lineTo(*(land, (h + stock)))
        .threePointArc(
            (((land + (w - ledge)) / 2), (0.737 * h + stock)), ((w - ledge), stock)
        )
        .lineTo(*(w, stock))
        .lineTo(*(w, 0))
        .lineTo(*((w - ledge), 0))
        .threePointArc((((land + (w - ledge)) / 2), 0.737 * h), (land, h))
        .lineTo(*(-(land), h))
        .threePointArc((-((land + (w - ledge)) / 2), 0.737 * h), (-(w - ledge), 0))
        .lineTo(*(-(w), 0))
        .close()
    )


wires = []
for station, width, fraction, rise in stations:
    wire = transverse_profile(width * fraction / 2, height * rise).val()
    if station:
        wire = wire.translate((0, 0, length * station))
    wires.append(wire)
arched = cq.Workplane("XY").newObject([cq.Solid.makeLoft(wires, True)])
across = arched.rotate((0, 0, 0), (1, 0, 0), 90)
plate = across.rotate((0, 0, 0), (0, 0, 1), 90)
f_0 = (
    cq.Workplane("XY")
    .moveTo(*(length * port_x + opening * -0.413, (1) * (offset + eye * (-0.51))))
    .threePointArc(
        (length * port_x + opening * -0.508, (1) * (offset + eye * (-1.27))),
        (length * port_x + opening * -0.413, (1) * (offset + eye * (-0.83))),
    )
    .threePointArc(
        (length * port_x + opening * -0.28, (1) * (offset + eye * (-0.42))),
        (length * port_x + opening * -0.19, (1) * (offset + eye * (-0.37))),
    )
    .threePointArc(
        (length * port_x + opening * -0.082, (1) * (offset + eye * (-0.355))),
        (length * port_x + opening * -0.019, (1) * (offset + eye * (-0.29))),
    )
    .lineTo(*(length * port_x + opening * 0.012, (1) * (offset + eye * (-0.59))))
    .lineTo(*(length * port_x + opening * 0.014, (1) * (offset + eye * (-0.24))))
    .threePointArc(
        (length * port_x + opening * 0.127, (1) * (offset + eye * (-0.102))),
        (length * port_x + opening * 0.19, (1) * (offset + eye * (0.045))),
    )
    .threePointArc(
        (length * port_x + opening * 0.31, (1) * (offset + eye * (0.399))),
        (length * port_x + opening * 0.38, (1) * (offset + eye * (0.75))),
    )
    .threePointArc(
        (length * port_x + opening * 0.517, (1) * (offset + eye * (0.72))),
        (length * port_x + opening * 0.412, (1) * (offset + eye * (1.092))),
    )
    .threePointArc(
        (length * port_x + opening * 0.295, (1) * (offset + eye * (0.524))),
        (length * port_x + opening * 0.19, (1) * (offset + eye * (0.45))),
    )
    .threePointArc(
        (length * port_x + opening * 0.106, (1) * (offset + eye * (0.365))),
        (length * port_x + opening * 0.014, (1) * (offset + eye * (0.263))),
    )
    .lineTo(*(length * port_x + opening * -0.013, (1) * (offset + eye * (0.582))))
    .lineTo(*(length * port_x + opening * -0.012, (1) * (offset + eye * (0.23))))
    .threePointArc(
        (length * port_x + opening * -0.119, (1) * (offset + eye * (0.173))),
        (length * port_x + opening * -0.205, (1) * (offset + eye * (0.065))),
    )
    .threePointArc(
        (length * port_x + opening * -0.334, (1) * (offset + eye * (-0.1))),
        (length * port_x + opening * -0.413, (1) * (offset + eye * (-0.51))),
    )
    .close()
)
knife_0_blank = f_0.extrude(height + stock + 4)
knife_0 = knife_0_blank.translate((0, 0, -2))
opening_0 = plate.cut(knife_0)
f_1 = (
    cq.Workplane("XY")
    .moveTo(*(length * port_x + opening * -0.413, (-1) * (offset + eye * (-0.51))))
    .threePointArc(
        (length * port_x + opening * -0.508, (-1) * (offset + eye * (-1.27))),
        (length * port_x + opening * -0.413, (-1) * (offset + eye * (-0.83))),
    )
    .threePointArc(
        (length * port_x + opening * -0.28, (-1) * (offset + eye * (-0.42))),
        (length * port_x + opening * -0.19, (-1) * (offset + eye * (-0.37))),
    )
    .threePointArc(
        (length * port_x + opening * -0.082, (-1) * (offset + eye * (-0.355))),
        (length * port_x + opening * -0.019, (-1) * (offset + eye * (-0.29))),
    )
    .lineTo(*(length * port_x + opening * 0.012, (-1) * (offset + eye * (-0.59))))
    .lineTo(*(length * port_x + opening * 0.014, (-1) * (offset + eye * (-0.24))))
    .threePointArc(
        (length * port_x + opening * 0.127, (-1) * (offset + eye * (-0.102))),
        (length * port_x + opening * 0.19, (-1) * (offset + eye * (0.045))),
    )
    .threePointArc(
        (length * port_x + opening * 0.31, (-1) * (offset + eye * (0.399))),
        (length * port_x + opening * 0.38, (-1) * (offset + eye * (0.75))),
    )
    .threePointArc(
        (length * port_x + opening * 0.517, (-1) * (offset + eye * (0.72))),
        (length * port_x + opening * 0.412, (-1) * (offset + eye * (1.092))),
    )
    .threePointArc(
        (length * port_x + opening * 0.295, (-1) * (offset + eye * (0.524))),
        (length * port_x + opening * 0.19, (-1) * (offset + eye * (0.45))),
    )
    .threePointArc(
        (length * port_x + opening * 0.106, (-1) * (offset + eye * (0.365))),
        (length * port_x + opening * 0.014, (-1) * (offset + eye * (0.263))),
    )
    .lineTo(*(length * port_x + opening * -0.013, (-1) * (offset + eye * (0.582))))
    .lineTo(*(length * port_x + opening * -0.012, (-1) * (offset + eye * (0.23))))
    .threePointArc(
        (length * port_x + opening * -0.119, (-1) * (offset + eye * (0.173))),
        (length * port_x + opening * -0.205, (-1) * (offset + eye * (0.065))),
    )
    .threePointArc(
        (length * port_x + opening * -0.334, (-1) * (offset + eye * (-0.1))),
        (length * port_x + opening * -0.413, (-1) * (offset + eye * (-0.51))),
    )
    .close()
)
knife_1_blank = f_1.extrude(height + stock + 4)
knife_1 = knife_1_blank.translate((0, 0, -2))
opening_1 = opening_0.cut(knife_1)
result = opening_1
