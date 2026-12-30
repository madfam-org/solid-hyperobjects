"""Duct flute head · Cabeza de flauta de conducto · CERN-OHL-W-2.0

A duct flute with an integral block. A rectangular windway feeds a window with an inclined labium.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 97))
bore = float(PARAM(lambda: bore, 14.7))
wall = float(PARAM(lambda: wall, 4.8))
windway = float(PARAM(lambda: windway, 39))
window = float(PARAM(lambda: window, 4.8))
lip = float(PARAM(lambda: lip, 8))
gap = float(PARAM(lambda: gap, 0.84))

r = bore / 2
outside = r + wall
level = -r * 0.73
edge = windway + window
stock_blank = (
    cq.Workplane("XY").circle(outside).extrude(length).translate((0, 0, -(length) / 2))
)
stock = stock_blank.translate((0, 0, (length) * (0.5)))
column_blank = (
    cq.Workplane("XY")
    .circle(r)
    .extrude(length - windway + 1)
    .translate((0, 0, -(length - windway + 1) / 2))
)
column = column_blank.translate((0, 0, (windway) + ((length - windway + 1) * (0.5))))
neck = stock.cut(column)
flue_blank = (
    cq.Workplane("XY")
    .rect(lip, gap)
    .extrude(windway + 1)
    .translate((0, 0, -(windway + 1) / 2))
)
flue = flue_blank.translate((0, level, (-0.5) + ((windway + 1) * (0.5))))
channel = neck.cut(flue)
ramp_profile = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-outside - 1, windway),
            (level + gap, windway),
            (level + gap, edge),
            (level, edge),
            (-outside - 1, edge + bore * 0.8),
        )
    )
    .close()
)
ramp_blank = ramp_profile.extrude(lip)
ramp = ramp_blank.translate((-lip / 2, 0, 0))
head = channel.cut(ramp)
result = head
