"""Bridge · CERN-OHL-W-2.0

A six-hole tie bridge in one piece. The origin is the projection of
the centre of the saddle onto the soundboard. The wings fall to the tips.
Positive x runs away from the nut. All heights refer to the glue plane.
"""

import cadquery as cq


def PARAM(getter, default):
    """Manifest parameters arrive as globals in the CAD sandbox."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bridge_span = float(PARAM(lambda: bridge_span, 184.0))
wing_tip = float(PARAM(lambda: wing_tip, 1.9))
wing_root = float(PARAM(lambda: wing_root, 3.2))
rail_height = float(PARAM(lambda: rail_height, 8.6))
tie_height = float(PARAM(lambda: tie_height, 9.5))
tie_spread = float(PARAM(lambda: tie_spread, 58.0))
slot_floor = float(PARAM(lambda: slot_floor, 5.0))
slot_length = float(PARAM(lambda: slot_length, 78.0))
slot_width = float(PARAM(lambda: slot_width, 3.0))

half = bridge_span / 2
section = [
    (-half, 0), (half, 0), (half, wing_tip),
    (42, wing_root), (-42, wing_root), (-half, wing_tip),
]
wings = cq.Workplane("YZ").polyline(section).close().extrude(29).translate((-6, 0, 0))
rail = cq.Workplane("XY").box(12, 84, rail_height).translate((0, 0, rail_height / 2))
block = cq.Workplane("XY").box(12, 84, tie_height).translate((17, 0, tie_height / 2))
seat = cq.Workplane("XY").box(slot_width, slot_length, 16).translate((0, 0, slot_floor + 8))
result = wings.union(rail).union(block).cut(seat)
for i in range(6):
    y = (0.5 - i / 5) * tie_spread
    bore = cq.Workplane("YZ").center(y, 6.7).circle(0.9).extrude(14).translate((10, 0, 0))
    result = result.cut(bore)
