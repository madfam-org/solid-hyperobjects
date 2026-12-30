"""Bellows pump board · Tabla del fuelle · CERN-OHL-W-2.0

Back plate of a pressure bellows. The rectangular port represents an open intake. A rail on the outside gives the hand a purchase on the board.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 644))
height = float(PARAM(lambda: height, 105))
stock = float(PARAM(lambda: stock, 13))
reach = float(PARAM(lambda: reach, 36))
grip_span = float(PARAM(lambda: grip_span, 133))

plate_blank = (
    cq.Workplane("XY")
    .rect(width, stock)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
plate = plate_blank.translate((0, stock / 2, (-height / 2) + ((height) * (0.5))))
port_blank = (
    cq.Workplane("XY")
    .rect(width * 0.15, stock + 2)
    .extrude(height * 0.43)
    .translate((0, 0, -(height * 0.43) / 2))
)
port = port_blank.translate(
    (width * 0.26, stock / 2, (-height * 0.18) + ((height * 0.43) * (0.5)))
)
inlet = plate.cut(port)
support_0_blank = (
    cq.Workplane("XY").rect(12, reach).extrude(18).translate((0, 0, -(18) / 2))
)
support_0 = support_0_blank.translate(
    (-width * 0.19 + -grip_span / 2, stock + reach / 2, 0.0)
)
root_0 = inlet.union(support_0)
support_1_blank = (
    cq.Workplane("XY").rect(12, reach).extrude(18).translate((0, 0, -(18) / 2))
)
support_1 = support_1_blank.translate(
    (-width * 0.19 + grip_span / 2, stock + reach / 2, 0.0)
)
root_1 = root_0.union(support_1)
grip_blank = (
    cq.Workplane("XY").rect(grip_span + 12, 13).extrude(18).translate((0, 0, -(18) / 2))
)
grip = grip_blank.translate((-width * 0.19, stock + reach + 6.5, 0.0))
pump = root_1.union(grip)
result = pump
