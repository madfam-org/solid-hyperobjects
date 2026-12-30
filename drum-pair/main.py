"""Paired drum base · Base para dos tambores · CERN-OHL-W-2.0

A low rectangular support with two round seating cushions and an open gap between them.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 649))
width = float(PARAM(lambda: width, 314))
stock = float(PARAM(lambda: stock, 15))
spacing = float(PARAM(lambda: spacing, 321))
left_seat = float(PARAM(lambda: left_seat, 84))
right_seat = float(PARAM(lambda: right_seat, 67))
lift = float(PARAM(lambda: lift, 18))

board_blank = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(stock)
    .translate((0, 0, -(stock) / 2))
)
board = board_blank.translate((0, 0, (stock) * (0.5)))
pad_0_blank = (
    cq.Workplane("XY").circle(left_seat).extrude(lift).translate((0, 0, -(lift) / 2))
)
pad_0 = pad_0_blank.translate((-spacing / 2, 0, (stock) + ((lift) * (0.5))))
seat_0 = board.union(pad_0)
pad_1_blank = (
    cq.Workplane("XY").circle(right_seat).extrude(lift).translate((0, 0, -(lift) / 2))
)
pad_1 = pad_1_blank.translate((spacing / 2, 0, (stock) + ((lift) * (0.5))))
seat_1 = seat_0.union(pad_1)
result = seat_1
