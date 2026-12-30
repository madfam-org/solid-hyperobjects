"""Saddle · CERN-OHL-W-2.0

A saddle with a two-sided crown and six individual string seats.
The origin is on the slot floor. The break line is at x = 0.
The string axis rises 5.8 mm in 650 mm. Each land sits below its
axis by one projected radius. The slopes clear both sides of the break.
"""

import cadquery as cq


def PARAM(getter, default):
    """Manifest parameters arrive as globals in the CAD sandbox."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


slot_length = float(PARAM(lambda: slot_length, 78.0))
slot_width = float(PARAM(lambda: slot_width, 3.0))
string_spread = float(PARAM(lambda: string_spread, 58.0))
axis_height = float(PARAM(lambda: axis_height, 8.5))
gauge_1 = float(PARAM(lambda: gauge_1, 0.711))
gauge_2 = float(PARAM(lambda: gauge_2, 0.813))
gauge_3 = float(PARAM(lambda: gauge_3, 1.016))
gauge_4 = float(PARAM(lambda: gauge_4, 0.762))
gauge_5 = float(PARAM(lambda: gauge_5, 0.889))
gauge_6 = float(PARAM(lambda: gauge_6, 1.092))

half = slot_width / 2
top = axis_height - 0.1
blank = [
    (-half, 0), (half, 0), (half, top - 0.5 * half),
    (0, top), (-half, top - 0.5 * half),
]
result = (
    cq.Workplane("XZ").polyline(blank).close()
    .extrude(slot_length).translate((0, slot_length / 2, 0))
)
gauges = [gauge_1, gauge_2, gauge_3, gauge_4, gauge_5, gauge_6]
projection = math.sqrt(1 + (5.8 / 650) ** 2)
for i, diameter in enumerate(gauges):
    z = axis_height - diameter * 0.5 * projection
    y = string_spread * (0.5 - i / 5)
    notch = [(-3, z - 1.5), (0, z), (3, z - 1.5), (3, 18), (-3, 18)]
    cutter = cq.Workplane("XZ").polyline(notch).close().extrude(2).translate((0, y + 1, 0))
    result = result.cut(cutter)
