"""
String Nut — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The nut of a guitar, a bass or a ukulele: the slotted bar at the end of the fingerboard where
the vibrating length of every string starts.

Model frame, shared with `fretted-neck` and `fingerboard`: the origin is where the strings
leave the nut, on the centreline, on the level of the glue face. +x runs toward the saddle,
+z toward the player, +y toward string 1. The foot occupies -nut_thickness < x < 0.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except NameError:
        return default


string_count = int(PARAM(lambda: string_count, 6))
nut_width = float(PARAM(lambda: nut_width, 52.0))
nut_thickness = float(PARAM(lambda: nut_thickness, 5.0))
nut_height = float(PARAM(lambda: nut_height, 9.0))
string_spread_nut = float(PARAM(lambda: string_spread_nut, 43.0))
slot_width = float(PARAM(lambda: slot_width, 1.2))
slot_floor = float(PARAM(lambda: slot_floor, 7.1))
fit_strings = bool(PARAM(lambda: fit_strings, False))
board_thickness = float(PARAM(lambda: board_thickness, 6.0))
scale_length = float(PARAM(lambda: scale_length, 650.0))
string_height_nut = float(PARAM(lambda: string_height_nut, 7.7))
string_height_saddle = float(PARAM(lambda: string_height_saddle, 13.5))
string_spread_saddle = float(PARAM(lambda: string_spread_saddle, 58.0))
gauge_1 = float(PARAM(lambda: gauge_1, 0.711))
gauge_2 = float(PARAM(lambda: gauge_2, 0.813))
gauge_3 = float(PARAM(lambda: gauge_3, 1.016))
gauge_4 = float(PARAM(lambda: gauge_4, 0.762))
gauge_5 = float(PARAM(lambda: gauge_5, 0.889))
gauge_6 = float(PARAM(lambda: gauge_6, 1.092))
gauges = [gauge_1, gauge_2, gauge_3, gauge_4, gauge_5, gauge_6]

rise = string_height_saddle - string_height_nut
if fit_strings and rise > 0:
    # The inclined cut face reaches its lowest point slightly ahead of X=0.
    # Half the slot width bounds the wire radius. Bevel above the board only.
    reach = slot_width * 0.5 * rise / scale_length
    profile = [
        (-nut_thickness, 0),
        (0, 0),
        (0, board_thickness),
        (reach, slot_floor),
        (reach, nut_height),
        (-nut_thickness, nut_height),
    ]
    result = (
        cq.Workplane("XZ")
        .polyline(profile)
        .close()
        .extrude(nut_width)
        .translate((0, nut_width / 2, 0))
    )
else:
    result = (
        cq.Workplane("XY")
        .box(nut_thickness, nut_width, nut_height)
        .translate((-nut_thickness / 2.0, 0, nut_height / 2.0))
    )
pitch = string_spread_nut / (string_count - 1)
for k in range(string_count):
    y = string_spread_nut / 2.0 - k * pitch
    floor = slot_floor
    if fit_strings:
        splay = (0.5 - k / (string_count - 1)) * (
            string_spread_saddle - string_spread_nut
        )
        flat = scale_length**2 + splay**2
        # Project the downward direction onto the plane normal to this wire.
        floor = string_height_nut - 0.5 * gauges[k] * math.sqrt(flat / (flat + rise**2))
    result = result.cut(
        cq.Workplane("XY").box(40.0, slot_width, 40.0).translate((0, y, floor + 20.0))
    )
