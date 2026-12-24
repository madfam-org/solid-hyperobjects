"""
String Nut — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The nut of a guitar, a bass or a ukulele: the slotted bar at the end of the fingerboard where
the vibrating length of every string starts.

Model frame, shared with `fretted-neck` and `fingerboard`: the origin is where the strings
leave the nut, on the centreline, on the level of the glue face. +x runs toward the saddle,
+z toward the player, +y toward string 1 (the highest). The nut is at -nut_thickness < x < 0.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


string_count = int(PARAM(lambda: string_count, 6))
nut_width = float(PARAM(lambda: nut_width, 52.0))
nut_thickness = float(PARAM(lambda: nut_thickness, 5.0))
nut_height = float(PARAM(lambda: nut_height, 9.0))
string_spread_nut = float(PARAM(lambda: string_spread_nut, 43.0))
slot_width = float(PARAM(lambda: slot_width, 1.2))
slot_floor = float(PARAM(lambda: slot_floor, 7.1))

result = cq.Workplane("XY").box(nut_thickness, nut_width, nut_height).translate(
    (-nut_thickness / 2.0, 0, nut_height / 2.0))
pitch = string_spread_nut / (string_count - 1)
for k in range(string_count):
    y = string_spread_nut / 2.0 - k * pitch
    result = result.cut(
        cq.Workplane("XY").box(40.0, slot_width, 40.0).translate((0, y, slot_floor + 20.0)))
