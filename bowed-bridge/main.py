"""Pierced bridge · Puente calado · CERN-OHL-W-2.0

Two discrete feet transmit rocking forces. A waist and three openings lighten the web. A horizontal crown rail carries the individually raised string seats.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 44))
height = float(PARAM(lambda: height, 24))
spacing = float(PARAM(lambda: spacing, 30))
stock = float(PARAM(lambda: stock, 5))
shoe = float(PARAM(lambda: shoe, 9.5))
port = float(PARAM(lambda: port, 0.081))

w = width / 2
p = spacing / 2
a = p - shoe / 2
b = p + shoe / 2
waist = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-b, 0),
            (-a, 0),
            (-a, height * 0.126),
            (-a * 0.71, height * 0.226),
            (0, height * 0.271),
            (a * 0.71, height * 0.226),
            (a, height * 0.126),
            (a, 0),
            (b, 0),
            (b, height * 0.108),
            (p + 0.1 * shoe, height * 0.148),
            (p + 0.1 * shoe, height * 0.284),
            (w * 0.844, height * 0.345),
            (w * 0.633, height * 0.395),
            (w * 0.586, height * 0.465),
            (w * 0.672, height * 0.576),
            (w, height * 0.569),
            (w, height * 0.725),
            (w * 0.953, height),
            (-w * 0.953, height),
            (-w, height * 0.725),
            (-w, height * 0.569),
            (-w * 0.672, height * 0.576),
            (-w * 0.586, height * 0.465),
            (-w * 0.633, height * 0.395),
            (-w * 0.844, height * 0.345),
            (-p - 0.1 * shoe, height * 0.284),
            (-p - 0.1 * shoe, height * 0.148),
            (-b, height * 0.108),
        )
    )
    .close()
)
sides_blank = waist.extrude(stock)
sides = sides_blank.translate((-stock / 2, 0, 0))
heart = (
    cq.Workplane("YZ")
    .polyline(
        (
            (0, height * 0.511),
            (w * 0.254, height * 0.692),
            (w * 0.212, height * 0.772),
            (w * 0.098, height * 0.809),
            (0, height * 0.746),
            (-w * 0.098, height * 0.809),
            (-w * 0.212, height * 0.772),
            (-w * 0.254, height * 0.692),
        )
    )
    .close()
)
heart_cut_blank = heart.extrude(stock + 2)
heart_cut = heart_cut_blank.translate((-stock / 2 - 1, 0, 0))
openwork = sides.cut(heart_cut)
kidney_0 = (
    cq.Workplane("YZ")
    .center(-w * 0.37, height * 0.407)
    .ellipse(width * port, height * 0.053)
)
hole_0_blank = kidney_0.extrude(stock + 2)
hole_0 = hole_0_blank.translate((-stock / 2 - 1, 0, 0))
pierced_0 = openwork.cut(hole_0)
kidney_1 = (
    cq.Workplane("YZ")
    .center(w * 0.37, height * 0.407)
    .ellipse(width * port, height * 0.053)
)
hole_1_blank = kidney_1.extrude(stock + 2)
hole_1 = hole_1_blank.translate((-stock / 2 - 1, 0, 0))
pierced_1 = pierced_0.cut(hole_1)
result = pierced_1
