"""
Air-Wound Clock Capsule — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What winds a clock that nobody winds. A sealed capsule with waved walls swells when the room warms
or the air thins, and shrinks when it cools or the air grows heavy. A soft spring keeps pushing it
back. Each swelling moves a rod a few millimetres, a chain turns that into part of a turn of the
mainspring's arbor, and a ratchet keeps it.

Parts:
  - diaphragm: a thin waved shell: two of them, rim to rim, make the capsule
  - capsule_cup: it holds the capsule and lets the air of the room reach it
  - push_rod: the plate that rides on the capsule, with the rod that comes out through the lid
  - return_spring: it pushes the capsule shut again
  - cup_lid: it holds the spring down and guides the rod

Model frame: millimetres, every part on one upright axis and at the height it works at, with the
capsule at its smallest: z = 0 is the bottom of the cup. The half capsule is drawn on its own rim,
z = 0, with its middle up.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write aneroid-capsule`.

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


target_part = str(PARAM(lambda: target_part, "diaphragm"))
capsule_dia = float(PARAM(lambda: capsule_dia, 80))
skin = float(PARAM(lambda: skin, 0.8))
waves = int(PARAM(lambda: waves, 3))
wave_height = float(PARAM(lambda: wave_height, 2.5))
dome = float(PARAM(lambda: dome, 5))
stub_dia = float(PARAM(lambda: stub_dia, 14))
travel = float(PARAM(lambda: travel, 8))
wall = float(PARAM(lambda: wall, 2.5))
rod_dia = float(PARAM(lambda: rod_dia, 6))
play = float(PARAM(lambda: play, 0.3))
strip = float(PARAM(lambda: strip, 1.6))
coils = int(PARAM(lambda: coils, 4))

# inline-parts: clock_bars clock_wheels

RIM = capsule_dia / 2.0
SEAM = max(2.0, 0.04 * capsule_dia)                    # flat rim where the two halves are joined
SHOULDER = max(1.5 * skin, wave_height + 0.3)          # the boss stands higher than the last wave
HALF = dome + skin + SHOULDER                          # from the seam to the shoulder of the boss
PEG = 0.5 * stub_dia
SEAMS = wall + HALF                                    # height of the seam
PLATE = wall + 2.0 * HALF                              # underside of the push rod's plate
INSIDE = RIM + max(1.0, 3.0 * play)                    # of the cup
COIL = 0.5 * rod_dia + 2.0 * strip + 0.12 * capsule_dia          # middle of the spring's strip, radius
FLAT = 1.06 * strip                                    # rise of one flat coil at each end
SOLID = (coils + 3.0) * FLAT                           # height of the spring when it is pressed shut
SPRING = SOLID + travel + 1.0
LID = PLATE + wall + SPRING                            # underside of the lid


def wave(u):
    """Height of the shell's underside, from the seam (0) to the boss (1)."""
    return dome * u + wave_height * (1.0 - math.cos(2.0 * math.pi * waves * u)) / 2.0


def diaphragm():
    first, last = RIM - SEAM, stub_dia / 2.0
    count = 8 * waves
    under = [(first + (last - first) * k / count, wave(k / count)) for k in range(count + 1)]
    over = [(r, z + skin) for r, z in under]
    top = HALF
    shape = (cq.Workplane("XZ").moveTo(0, dome).lineTo(*under[-1]).spline(under[-2::-1], includeCurrent=True).lineTo(RIM, 0).lineTo(RIM, skin).lineTo(*over[0])
             .spline(over[1:], includeCurrent=True).lineTo(last, top).lineTo(PEG / 2.0, top).lineTo(PEG / 2.0, top + wall - 0.3).lineTo(0, top + wall - 0.3).close())
    return shape.revolve(360.0, (0, 0, 0), (0, 1, 0))


def capsule_cup():
    body = turned([(0.0, 0.0), (INSIDE + wall, 0.0), (INSIDE + wall, LID), (INSIDE, LID), (INSIDE, wall), (0.0, wall)])
    sill, lintel = wall + 1.0, LID - 0.2 * (LID - wall) - 2.0
    for k in range(6):
        body = body.cut(sector(INSIDE - 1.0, INSIDE + wall + 1.0, 60.0 * k + 12.0, 60.0 * k + 48.0, lintel - sill, sill))
    for k in range(6):                                 # the floor breathes too
        body = body.cut(disc(0.16 * capsule_dia, wall + 2.0, -1.0, 0.3 * capsule_dia * math.cos(math.radians(60.0 * k)), 0.3 * capsule_dia * math.sin(math.radians(60.0 * k))))
    return drill(body, PEG + play)


def push_rod():
    r = min(COIL + strip + 1.5, INSIDE - 2.0)
    top = LID + wall + travel + 2.0 * rod_dia
    body = disc(2.0 * r, wall, PLATE).union(disc(rod_dia, top - PLATE - wall + 0.5, PLATE + wall - 0.5))
    body = body.cut(disc(PEG + play, 1.0 + wall - 0.3, PLATE - 1.0))
    hole = cq.Workplane("XZ").circle(0.22 * rod_dia).extrude(2.0 * rod_dia).translate((0, rod_dia, top - 0.8 * rod_dia))
    return body.cut(hole)


def height_of(turn):
    """The spring's middle line: a flat coil, the free ones, another flat coil."""
    rise = (SPRING - 2.0 * FLAT - strip) / coils
    low = min(turn, 1.0) * FLAT
    free = max(0.0, min(turn - 1.0, coils)) * rise
    return low + free + max(0.0, turn - 1.0 - coils) * FLAT


def return_spring():
    count = 16 * (coils + 2)
    along = [(coils + 2.0) * k / count for k in range(count + 1)]
    z = PLATE + wall
    return bent_bar([bar_corners(COIL, 360.0 * t, z + strip / 2.0 + height_of(t), strip, strip) for t in along])


def cup_lid():
    body = disc(2.0 * (INSIDE + wall), wall, LID).union(tube(2.0 * INSIDE - 0.3, 2.0 * INSIDE - 0.3 - 2.0 * wall, 0.6 * wall + 0.2, LID - 0.6 * wall))
    for k in range(6):
        body = body.cut(disc(0.14 * capsule_dia, wall + 2.0, LID - 1.0, 0.36 * capsule_dia * math.cos(math.radians(60.0 * k + 30.0)), 0.36 * capsule_dia * math.sin(math.radians(60.0 * k + 30.0))))
    return drill(body, rod_dia + 2.0 * play)


MAKERS = {"diaphragm": diaphragm, "capsule_cup": capsule_cup, "push_rod": push_rod, "return_spring": return_spring, "cup_lid": cup_lid}
result = MAKERS.get(target_part, diaphragm)()
