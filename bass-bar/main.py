"""Bass bar · Barra armónica · CERN-OHL-W-2.0

A longitudinal stiffener. The upper contour shares the stations and crown rise of the belly. Its lower edge leaves extra depth at the bridge.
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
height = float(PARAM(lambda: height, 15))
rise = float(PARAM(lambda: rise, 12))
width = float(PARAM(lambda: width, 5.7))

taper = (
    cq.Workplane("XZ")
    .polyline(
        (
            (length * 0.152, height * 0.512),
            (length * 0.206, height * 0.692),
            (length * 0.247, height * 0.802),
            (length * 0.286, height * 0.887),
            (length * 0.318, height * 0.933),
            (length * 0.342, height * 0.956),
            (length * 0.357, height * 0.972),
            (length * 0.369, height * 0.977),
            (length * 0.38, height * 0.984),
            (length * 0.405, height * 1),
            (length * 0.443, height * 1),
            (length * 0.485, height * 1),
            (length * 0.515, height * 1),
            (length * 0.54, height * 1),
            (length * 0.555, height * 1),
            (length * 0.565, height * 1),
            (length * 0.58, height * 1),
            (length * 0.603, height * 1),
            (length * 0.637, height * 1),
            (length * 0.671, height * 0.985),
            (length * 0.71, height * 0.942),
            (length * 0.758, height * 0.877),
            (length * 0.801, height * 0.792),
            (length * 0.836, height * 0.709),
            (length * 0.879, height * 0.574),
            (length * 0.879, height * 0.574 - rise * 0.275),
            (length * 0.836, height * 0.709 - rise * 0.325296447),
            (length * 0.801, height * 0.792 - rise * 0.401205221),
            (length * 0.758, height * 0.877 - rise * 0.517021482),
            (length * 0.71, height * 0.942 - rise * 0.6574316),
            (length * 0.671, height * 0.985 - rise * 0.76718861),
            (length * 0.637, height * 1 - rise * 0.851852525),
            (length * 0.603, height * 1 - rise * 0.920758876),
            (length * 0.58, height * 1 - rise * 0.956289366),
            (length * 0.565, height * 1 - rise * 0.974066528),
            (length * 0.555, height * 1 - rise * 0.983423319),
            (length * 0.54, height * 1 - rise * 0.993596518),
            (length * 0.515, height * 1 - rise * 0.999997326),
            (length * 0.485, height * 1 - rise * 0.99009004),
            (length * 0.443, height * 1 - rise * 0.945033334),
            (length * 0.405, height * 1 - rise * 0.876093539),
            (length * 0.38, height * 0.984 - rise * 0.818624454),
            (length * 0.369, height * 0.977 - rise * 0.790857108),
            (length * 0.357, height * 0.972 - rise * 0.759128508),
            (length * 0.342, height * 0.956 - rise * 0.717726235),
            (length * 0.318, height * 0.933 - rise * 0.648670453),
            (length * 0.286, height * 0.887 - rise * 0.554673375),
            (length * 0.247, height * 0.802 - rise * 0.44483627),
            (length * 0.206, height * 0.692 - rise * 0.346705721),
            (length * 0.152, height * 0.512 - rise * 0.275),
        )
    )
    .close()
)
rib_blank = taper.extrude(width)
rib = rib_blank.translate((0, width / 2, 0))
result = rib
