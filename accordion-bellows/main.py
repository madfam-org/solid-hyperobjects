"""Accordion bellows · Fuelle de acordeón · CERN-OHL-W-2.0

Eight pleats on a common hollow chamber. Local y follows the draw direction.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 344))
height = float(PARAM(lambda: height, 97))
extension = float(PARAM(lambda: extension, 145))
wall = float(PARAM(lambda: wall, 3))
fold = float(PARAM(lambda: fold, 12))

pitch = extension / 8
h = height / 2
profile = (
    cq.Workplane("YZ")
    .polyline(
        (
            (0 * pitch / 4, h),
            (1 * pitch / 4, h),
            (2 * pitch / 4, h - fold),
            (3 * pitch / 4, h - fold),
            (4 * pitch / 4, h),
            (5 * pitch / 4, h),
            (6 * pitch / 4, h - fold),
            (7 * pitch / 4, h - fold),
            (8 * pitch / 4, h),
            (9 * pitch / 4, h),
            (10 * pitch / 4, h - fold),
            (11 * pitch / 4, h - fold),
            (12 * pitch / 4, h),
            (13 * pitch / 4, h),
            (14 * pitch / 4, h - fold),
            (15 * pitch / 4, h - fold),
            (16 * pitch / 4, h),
            (17 * pitch / 4, h),
            (18 * pitch / 4, h - fold),
            (19 * pitch / 4, h - fold),
            (20 * pitch / 4, h),
            (21 * pitch / 4, h),
            (22 * pitch / 4, h - fold),
            (23 * pitch / 4, h - fold),
            (24 * pitch / 4, h),
            (25 * pitch / 4, h),
            (26 * pitch / 4, h - fold),
            (27 * pitch / 4, h - fold),
            (28 * pitch / 4, h),
            (29 * pitch / 4, h),
            (30 * pitch / 4, h - fold),
            (31 * pitch / 4, h - fold),
            (32 * pitch / 4, h),
            (32 * pitch / 4, -(h)),
            (31 * pitch / 4, -(h - fold)),
            (30 * pitch / 4, -(h - fold)),
            (29 * pitch / 4, -(h)),
            (28 * pitch / 4, -(h)),
            (27 * pitch / 4, -(h - fold)),
            (26 * pitch / 4, -(h - fold)),
            (25 * pitch / 4, -(h)),
            (24 * pitch / 4, -(h)),
            (23 * pitch / 4, -(h - fold)),
            (22 * pitch / 4, -(h - fold)),
            (21 * pitch / 4, -(h)),
            (20 * pitch / 4, -(h)),
            (19 * pitch / 4, -(h - fold)),
            (18 * pitch / 4, -(h - fold)),
            (17 * pitch / 4, -(h)),
            (16 * pitch / 4, -(h)),
            (15 * pitch / 4, -(h - fold)),
            (14 * pitch / 4, -(h - fold)),
            (13 * pitch / 4, -(h)),
            (12 * pitch / 4, -(h)),
            (11 * pitch / 4, -(h - fold)),
            (10 * pitch / 4, -(h - fold)),
            (9 * pitch / 4, -(h)),
            (8 * pitch / 4, -(h)),
            (7 * pitch / 4, -(h - fold)),
            (6 * pitch / 4, -(h - fold)),
            (5 * pitch / 4, -(h)),
            (4 * pitch / 4, -(h)),
            (3 * pitch / 4, -(h - fold)),
            (2 * pitch / 4, -(h - fold)),
            (1 * pitch / 4, -(h)),
            (0 * pitch / 4, -(h)),
        )
    )
    .close()
)
stock_blank = profile.extrude(width)
stock = stock_blank.translate((-width / 2, 0, 0))
passage_blank = (
    cq.Workplane("XY")
    .rect(width - 2 * wall, extension + 2)
    .extrude(height - 2 * wall - 2 * fold)
    .translate((0, 0, -(height - 2 * wall - 2 * fold) / 2))
)
passage = passage_blank.translate(
    (0, extension / 2, (-h + wall + fold) + ((height - 2 * wall - 2 * fold) * (0.5)))
)
bellows = stock.cut(passage)
result = bellows
