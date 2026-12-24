"""
Jewel Bearing — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Where a watch's arbors turn: a small ruby with a rounded hole and a cup that holds the oil. For
the balance, the most delicate arbor of all, a second flat jewel takes the end of the pivot, and
both sit in a loose cone held down by a spring. When the watch is dropped the cone slides aside,
the thick part of the staff meets the metal block and the thin pivot is spared.

Parts:
  - hole_jewel: the pivot turns in its rounded hole
  - cap_jewel: the end of the pivot rests on its flat face
  - setting: the cone that carries both jewels
  - block: fixed in the plate; the cone's seat and the staff's stop
  - spring: presses the cap jewel and lets the cone come home

Model frame: millimetres, every part on the staff's axis, along z. The staff comes from below; its
pivot ends at z = 0, on the flat face of the cap jewel. The hole jewel is under z = 0, the cap
jewel over it.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write jewel-bearing`.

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
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "hole_jewel"))
pivot_dia = float(PARAM(lambda: pivot_dia, 1.2))
shoulder_dia = float(PARAM(lambda: shoulder_dia, 3))
play = float(PARAM(lambda: play, 0.2))
jewel_dia = float(PARAM(lambda: jewel_dia, 10))
jewel_height = float(PARAM(lambda: jewel_height, 3))
cap_height = float(PARAM(lambda: cap_height, 2.5))
wall = float(PARAM(lambda: wall, 1.5))
travel = float(PARAM(lambda: travel, 1.2))
strip = float(PARAM(lambda: strip, 0.8))

# inline-parts: clock_teeth clock_wheels

J = jewel_dia / 2.0
OIL = 0.25 + play                             # room for oil between the two jewels
FOOT = -OIL - jewel_height                    # lower face of the hole jewel
CAP = J + 0.4 * wall                          # radius of the cap jewel
OUT = J + 1.6 * wall                          # the setting's largest radius
LEDGE = 0.5 * wall
SEAT = FOOT - 0.6 * wall                      # lower end of the setting
BLOCK = OUT + travel + 1.8 * wall             # radius of the block
LIP = cap_height + 0.5                        # underside of the block's lip, over the cap jewel's edge
TOP = LIP + strip + 0.3 + 0.8 * wall


def hole_jewel():
    r = pivot_dia / 2.0 + play / 2.0
    olive = 0.35 * jewel_height
    land = FOOT + 0.45 * jewel_height
    rim = 0.62 * J
    # The hole is an olive, narrowest in the middle; the oil cup is above it, toward the cap jewel.
    return turned([(r + 0.12 * olive, land - olive), (r, land), (r + 0.12 * olive, land + 0.3 * olive), (rim, -OIL), (J, -OIL), (J, FOOT + 0.12 * J), (J - 0.12 * J, FOOT),
                   (r + 0.12 * olive + 0.1 * J, FOOT)])


def cap_jewel():
    """Flat below, domed above; the crown of the dome is a small flat, where the spring presses."""
    edge = 0.3 * cap_height
    rise = cap_height - edge
    ball = (CAP * CAP + rise * rise) / (2.0 * rise)
    crown = 0.16 * CAP
    def height(r):
        return cap_height - ball + math.sqrt(ball * ball - r * r)
    dome = (cq.Workplane("XZ").moveTo(0, 0).lineTo(CAP - 0.3, 0).lineTo(CAP, 0.3 * edge).lineTo(CAP, edge)
            .threePointArc((0.6 * CAP, height(0.6 * CAP)), (crown, height(crown))).lineTo(0, height(crown)).close())
    return dome.revolve(360.0, (0, 0, 0), (0, 1, 0))


def setting():
    lip = J + 0.4 * wall + 0.15
    return turned([(J, FOOT), (J, 0.0), (lip, 0.0), (lip, 0.5 * cap_height * 0.6), (OUT, 0.5 * cap_height * 0.6), (OUT, FOOT + 0.45 * jewel_height),
                   (OUT - 0.55 * wall, SEAT), (J - LEDGE, SEAT), (J - LEDGE, FOOT)])


def slope(z, away=0.0):
    """Radius of the setting's cone at a height, and the seat's when `away` is a gap."""
    a, b = SEAT, FOOT + 0.45 * jewel_height
    return OUT - 0.55 * wall * (b - z) / (b - a) + away


def block():
    low = SEAT - 0.4 * wall
    floor = SEAT - 1.4 * wall
    hole = shoulder_dia / 2.0 + travel
    high = FOOT + 0.45 * jewel_height
    room = OUT + travel + 0.2
    body = turned([(hole, floor), (BLOCK, floor), (BLOCK, TOP), (room - 0.55 * wall, TOP), (room - 0.55 * wall, LIP + strip + 0.3), (room, LIP + strip + 0.3),
                   (room, high), (OUT + 0.05, high), (slope(SEAT, 0.05), SEAT), (max(hole, slope(SEAT) - 0.5 * wall), low), (hole, low)])
    for k in range(3):                        # the gaps the spring's ears go down through
        body = body.cut(sector(room - 2.0 * wall, room + 0.15 * wall, 120.0 * k + 40.0, 120.0 * k + 72.0, TOP, LIP + strip + 0.2))
    return body


def spring():
    room = OUT + travel + 0.2
    ring = room - 0.55 * wall - 0.4
    band = max(0.9, 0.11 * J)
    body = tube(2.0 * ring, 2.0 * (ring - band), strip, LIP)
    for k in range(3):
        ear = sector(ring - 0.5 * band, room - 0.15, 120.0 * k - 11.0, 120.0 * k + 11.0, strip, LIP)
        # Each finger leaves the ring away from an ear and reaches in to the crown of the cap jewel.
        root, tip = polar(ring - 0.5 * band, 120.0 * k + 60.0), polar(0.3 * CAP, 120.0 * k + 25.0)
        body = body.union(ear).union(capsule(root, tip, band, strip, LIP))
    return body


MAKERS = {"hole_jewel": hole_jewel, "cap_jewel": cap_jewel, "setting": setting, "block": block, "spring": spring}
result = MAKERS.get(target_part, hole_jewel)()
