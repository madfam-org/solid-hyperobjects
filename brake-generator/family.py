"""
Brake generator — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The last wheel of a watch that is driven by a mainspring and held to time by quartz. Two discs
full of small magnets turn on either side of flat coils. The coils feed the circuit, and when the
wheel runs ahead the circuit shorts them for an instant and the wheel is braked without being
touched.

Parts:
  - glide_wheel: lower disc with staff and pinion
  - upper_disc: pressed on to the staff's flat
  - magnet: north and south by turns round each disc
  - coil: one for each pair of magnets
  - coil_bridge: holds the coils between the discs

Model frame: millimetres, the staff on z, the middle of the coils at z = 0, the pinion below. The
magnet and the coil are drawn on the x axis, the magnet in the lower disc

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write brake-generator`.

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


target_part = str(PARAM(lambda: target_part, "glide_wheel"))
wheel_dia = float(PARAM(lambda: wheel_dia, 90))
pairs = int(PARAM(lambda: pairs, 3))
magnet_dia = float(PARAM(lambda: magnet_dia, 16))
disc_thick = float(PARAM(lambda: disc_thick, 4))
staff_dia = float(PARAM(lambda: staff_dia, 8))
coil_thick = float(PARAM(lambda: coil_thick, 5))
gap = float(PARAM(lambda: gap, 1))
leaves = int(PARAM(lambda: leaves, 8))
module = float(PARAM(lambda: module, 1.6))
wheel_teeth = int(PARAM(lambda: wheel_teeth, 72))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels

CIRCLE = wheel_dia / 2.0 - magnet_dia / 2.0 - 2.0     # where the magnets pass
LOW = -coil_thick / 2.0 - gap                 # upper face of the lower disc
HIGH = coil_thick / 2.0 + gap                 # lower face of the upper disc
DEEP = 0.75 * disc_thick                      # of the magnets
WIRE = 1.5 * magnet_dia                       # outer diameter of a coil
EYE = 0.6 * magnet_dia                        # and of the hole in it
TENON = 0.8 * staff_dia                       # the upper disc sits on this
PIVOT = 0.3 * staff_dia
TALL = 3.0 * module + 2.0                     # length of the pinion
FOOT = LOW - disc_thick - TALL                # lower end of the pinion
FRAME = wheel_dia / 2.0 + 8.0                 # radius of the bridge


def pocketed(body, z):
    for k in range(2 * pairs):
        x, y = polar(CIRCLE, 180.0 * k / pairs)
        body = body.cut(disc(magnet_dia + play, DEEP + 1.0, z, x, y))
    return body


def lightened(body, z):
    """Holes between the magnets' circle and the hub, where there is room."""
    room = CIRCLE - magnet_dia / 2.0 - 0.8 * staff_dia - 3.0
    if room > 4.0:
        for k in range(2 * pairs):
            x, y = polar(0.8 * staff_dia + 1.5 + room / 2.0, 180.0 * (k + 0.5) / pairs)
            size = min(0.8 * room, 1.2 * math.pi * (0.8 * staff_dia + 1.5 + room / 2.0) / (2.0 * pairs))
            body = body.cut(disc(size, disc_thick + 2.0, z - 1.0, x, y))
    return body


def tenon(size, height, z):
    """Round, with a flat on the +y side that keeps the poles of the two discs facing each other."""
    return disc(size, height, z).intersect(cq.Workplane("XY").box(2.0 * size, 2.0 * size, height, centered=(True, False, False)).translate((0, 0.32 * size - 2.0 * size, z)))


def glide_wheel():
    body = lightened(pocketed(disc(wheel_dia, disc_thick, LOW - disc_thick), LOW - DEEP), LOW - disc_thick)
    body = body.union(disc(staff_dia, HIGH - LOW + 0.5 * disc_thick, LOW - 0.5 * disc_thick))
    body = body.union(tenon(TENON, disc_thick + 0.5, HIGH - 0.5)).union(disc(PIVOT, 2.0 * PIVOT + disc_thick, HIGH + 0.5))
    body = body.union(flat(clock_pinion_outline(leaves, module, wheel_teeth), TALL + 0.5, FOOT))
    return body.union(disc(PIVOT, 2.0 * PIVOT + 1.0, FOOT - 2.0 * PIVOT))


def upper_disc():
    body = lightened(pocketed(disc(wheel_dia, disc_thick, HIGH), HIGH - 1.0), HIGH)
    return body.cut(tenon(TENON + 0.1, disc_thick + 2.0, HIGH - 1.0))


def magnet():
    e = 0.06 * magnet_dia
    r = magnet_dia / 2.0
    return turned([(0.0, LOW - DEEP), (r - e, LOW - DEEP), (r, LOW - DEEP + e), (r, LOW - e), (r - e, LOW), (0.0, LOW)]).translate((CIRCLE, 0, 0))


def coil():
    """Drawn as its turns: a ring with rounded edges and shallow grooves."""
    a, b, h = EYE / 2.0, WIRE / 2.0, coil_thick / 2.0
    e = 0.12 * coil_thick
    body = turned([(a + e, -h), (b - e, -h), (b, -h + e), (b, h - e), (b - e, h), (a + e, h), (a, h - e), (a, -h + e)])
    n = max(3, int((b - a) / 1.2))
    for k in range(1, n):
        r = a + (b - a) * k / n
        for z in (-h - 1.0, h - 0.15):
            body = body.cut(tube(2.0 * r + 0.3, 2.0 * r - 0.3, 1.15, z))
    return body.translate((CIRCLE, 0, 0))


def coil_bridge():
    """Three ears take the screws; every coil lies in its own hole, with a groove for its ends."""
    h = 0.8 * coil_thick
    body = disc(2.0 * FRAME, h, -h / 2.0)
    body = drill(body, max(1.6 * staff_dia, 2.0 * (CIRCLE - WIRE / 2.0 - 2.5) if CIRCLE - WIRE / 2.0 - 2.5 > 0.8 * staff_dia else 1.6 * staff_dia))
    for k in range(pairs):
        a = 360.0 * k / pairs
        body = drill(body, WIRE + play, *polar(CIRCLE, a))
        body = body.cut(cq.Workplane("XY").box(FRAME, 1.4, 0.4 * h, centered=(False, True, False)).translate((CIRCLE, 0, 0.2 * h)).rotate((0, 0, 0), (0, 0, 1), a))
    for k in range(3):
        a = 180.0 / pairs + 120.0 * k if pairs == 3 or pairs == 6 else 45.0 + 360.0 / pairs * int(k * pairs / 3.0)
        x, y = polar(FRAME + 2.0, a)
        body = drill(body.union(disc(12.0, h, -h / 2.0, x, y)), 4.0, x, y)
    return body


MAKERS = {"glide_wheel": glide_wheel, "upper_disc": upper_disc, "magnet": magnet, "coil": coil, "coil_bridge": coil_bridge}
result = MAKERS.get(target_part, glide_wheel)()
