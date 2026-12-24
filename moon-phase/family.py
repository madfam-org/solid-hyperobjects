"""
Moon Phase — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A disc with two moons turns behind a plate with two humps. One moon comes out from behind the left
hump, stands full in the middle, and goes behind the right one; then the other begins. The disc
has fifty-nine points, twice twenty-nine and a half days, and a finger moves it one point a day.

Parts:
  - moon_disc: fifty-nine points, two moons and some stars
  - moon_cover: its window has two humps that hide the moon
  - moon_jumper: holds the disc still between two days
  - moon_driver: turns once a day and moves the disc one point

Model frame: millimetres, +z toward the viewer, twelve o'clock toward +y, every part where it
works: the disc's axis at the origin, the disc on z = 0, the finger to the right of it and the
jumper below.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write moon-phase`.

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


target_part = str(PARAM(lambda: target_part, "moon_disc"))
moon_teeth = int(PARAM(lambda: moon_teeth, 59))
disc_dia = float(PARAM(lambda: disc_dia, 90))
moon_dia = float(PARAM(lambda: moon_dia, 26))
stars = int(PARAM(lambda: stars, 9))
relief = float(PARAM(lambda: relief, 0.8))
thickness = float(PARAM(lambda: thickness, 2))
bore = float(PARAM(lambda: bore, 5))
finger_reach = float(PARAM(lambda: finger_reach, 20))
blade = float(PARAM(lambda: blade, 1.2))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_wheels clock_jumps

TIP = disc_dia / 2.0
STEP = 2.0 * math.pi * TIP / moon_teeth
ROOT = TIP - 0.5 * STEP
NOSE = nose_for(moon_teeth, TIP, ROOT)
HOLD = nose_place(moon_teeth, TIP, ROOT, NOSE)
FINGER_X = finger_axis(moon_teeth, TIP, finger_reach, 0.7)
PATH = 0.89 * TIP - moon_dia / 2.0 - 0.4      # the circle the moons run on
PHASE = 180.0 / moon_teeth                    # a gap toward the finger
MOON_AT = 90.0
LEVEL = thickness + relief + 0.5              # lower face of the cover


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def moon_disc():
    """Drawn with one moon full, and with a gap of the points toward the finger."""
    body = flat(star_points(moon_teeth, TIP, ROOT), thickness).rotate((0, 0, 0), (0, 0, 1), PHASE)
    high = relief + 0.2
    for side in (0.0, 180.0):
        body = body.union(disc(moon_dia, high, thickness - 0.2, *spot(PATH, MOON_AT + side)))
    far = 180.0 / math.pi * (0.5 * moon_dia + 0.06 * disc_dia) / PATH          # where the stars may begin
    for k in range(stars):
        half, place = k % 2, (k // 2 + 0.5) / max(1, (stars + 1) // 2)
        turn_ = MOON_AT + 180.0 * half + far + (180.0 - 2.0 * far) * place
        lift = (0.0, 0.7, -0.6)[(k // 2 + half) % 3] * 0.3 * moon_dia
        size = 0.028 * disc_dia * (1.0 + 0.35 * ((k * 5) % 3))
        shape = [((size if i % 2 == 0 else 0.42 * size) * math.cos(math.pi * i / 5.0 + 0.3), (size if i % 2 == 0 else 0.42 * size) * math.sin(math.pi * i / 5.0 + 0.3)) for i in range(10)]
        body = body.union(flat(shape, high, thickness - 0.2).translate((*spot(PATH + lift, turn_), 0)))
    return drill(body, bore)


def moon_cover():
    inner, outer = PATH - moon_dia / 2.0 - 0.6, PATH + moon_dia / 2.0 + 0.6
    plate = disc(disc_dia + 6.0 * screw_dia, thickness, LEVEL)
    window = sector(inner, outer, 0.0, 180.0, thickness + 2.0, LEVEL - 1.0)
    for side in (-1.0, 1.0):
        window = window.cut(disc(moon_dia + 1.4, thickness + 4.0, LEVEL - 2.0, side * PATH, 0.0))
    plate = plate.cut(window)
    edge = disc_dia / 2.0 + 1.6 * screw_dia
    for degrees in (45.0, 135.0, 225.0, 315.0):
        plate = drill(plate, screw_dia, *spot(edge, degrees))
    return plate


DOWN = -90.0 if moon_teeth % 4 == 0 else 360.0 / moon_teeth * round(-90.0 * moon_teeth / 360.0)       # the gap nearest to straight down


def moon_jumper():
    at = spot(HOLD, DOWN)
    knee = spot(TIP + 0.7 * NOSE + blade, DOWN)
    foot = spot(TIP + 0.7 * NOSE + blade + 0.12 * disc_dia, DOWN - 0.42 * 180.0 / math.pi)
    return jumper(at, knee, foot, NOSE, blade, thickness, screw_dia)


def moon_driver():
    """Pointing away from the disc."""
    wide = 0.3 * STEP
    body = finger(bore, bore + 0.3 * finger_reach, finger_reach, max(wide, 0.8), thickness)
    return body.translate((FINGER_X, 0, 0))


MAKERS = {"moon_disc": moon_disc, "moon_cover": moon_cover, "moon_jumper": moon_jumper, "moon_driver": moon_driver}
result = MAKERS.get(target_part, moon_disc)()
