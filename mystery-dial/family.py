"""
Mystery Dial — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Hands that seem to float in the air. Each hand is fixed to a sheet of glass, and the glass turns
with it. The glass sits in a toothed ring, the ring turns inside a frame, and a pinion hidden in
the frame's foot drives it. Two frames, one behind the other, carry an hour and a minute hand.

Parts:
  - mystery_rim: teeth outside, a seat for the glass inside
  - mystery_glass: a clear disc with a stud for one hand
  - mystery_pinion: in the foot of the frame
  - mystery_frame: the ring turns in it; its foot hides the pinion
  - mystery_cover: closes the frame in front

Model frame: millimetres, +z toward the viewer, the dial's middle at the origin and the foot
toward -y, every part where it works. The ring lies on z = 0; the frame's back wall is below it
and the cover in front of it.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write mystery-dial`.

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


target_part = str(PARAM(lambda: target_part, "mystery_rim"))
teeth = int(PARAM(lambda: teeth, 120))
module = float(PARAM(lambda: module, 1))
pinion_teeth = int(PARAM(lambda: pinion_teeth, 12))
ring_wide = float(PARAM(lambda: ring_wide, 5))
thickness = float(PARAM(lambda: thickness, 3))
glass_thick = float(PARAM(lambda: glass_thick, 1.5))
stud_dia = float(PARAM(lambda: stud_dia, 4))
stud_height = float(PARAM(lambda: stud_height, 4))
wall = float(PARAM(lambda: wall, 2.5))
play = float(PARAM(lambda: play, 0.4))
bore = float(PARAM(lambda: bore, 4))
screw_dia = float(PARAM(lambda: screw_dia, 2.5))

# inline-parts: clock_teeth clock_wheels

TIP = module * teeth / 2.0 + wheel_addendum(teeth, module, pinion_teeth)
ROOT = module * teeth / 2.0 - 1.95 * module
INNER = ROOT - ring_wide                               # radius of the window in the ring
SEAT = INNER + min(1.5, 0.4 * ring_wide)               # radius of the glass's seat
ROOM = TIP + play                                      # the frame round the ring
LIP = ROOT - 0.35 * ring_wide                          # what the frame covers of the ring, front and back
AWAY = module * (teeth + pinion_teeth) / 2.0           # down to the pinion's axis
SMALL = module * pinion_teeth / 2.0 + 1.2 * module + play     # room for the pinion
DEEP = thickness + 2.0 * play                          # from the frame's back wall to the cover
FOOT = SMALL + wall


def screws():
    spots = [(ROOM + wall + 0.9 * screw_dia, a) for a in (0.0, 90.0, 180.0)]
    out = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, a in spots]
    side = FOOT + 0.9 * screw_dia
    return out + [(-side, -AWAY), (side, -AWAY)]


def shell(height, z):
    """The frame's outline: the ring's circle, the foot, an ear for every screw."""
    body = disc(2.0 * (ROOM + wall), height, z).union(capsule((0, 0), (0, -AWAY), 2.0 * FOOT, height, z))
    for x, y in screws():
        far = math.hypot(x, y)
        inner = (0.0, -AWAY) if y < -0.1 * ROOM else (x * (1.0 - 3.0 * screw_dia / far), y * (1.0 - 3.0 * screw_dia / far))
        body = body.union(capsule(inner, (x, y), 2.6 * screw_dia, height, z))
    return body


def mystery_rim():
    body = flat(turn(clock_wheel_outline(teeth, module, pinion_teeth), -90.0 + 180.0 / teeth), thickness).cut(disc(2.0 * INNER, thickness + 2.0, -1.0))
    return body.cut(disc(2.0 * SEAT, glass_thick + 1.0, thickness - glass_thick))


def mystery_glass():
    body = disc(2.0 * SEAT - 0.3, glass_thick, thickness - glass_thick)
    return body.union(disc(stud_dia, stud_height + 0.2, thickness - 0.2))


def mystery_pinion():
    """A leaf points at the ring."""
    body = flat(turn(clock_pinion_outline(pinion_teeth, module, teeth), 90.0), thickness)
    return drill(body, bore).translate((0, -AWAY, 0))


def mystery_frame():
    body = shell(DEEP + wall, -play - wall)
    body = body.cut(disc(2.0 * ROOM, DEEP + 1.0, -play)).cut(disc(2.0 * SMALL, DEEP + 1.0, -play, 0.0, -AWAY))
    body = body.cut(disc(2.0 * LIP, wall + 2.0, -play - wall - 1.0))
    for spot in screws():
        body = drill(body, 0.85 * screw_dia, *spot)
    return drill(body, bore + play, 0.0, -AWAY)


def mystery_cover():
    z = thickness + play + 0.05
    body = shell(wall, z).cut(disc(2.0 * LIP, wall + 2.0, z - 1.0))
    for spot in screws():
        body = drill(body, screw_dia, *spot)
    return drill(body, bore + play, 0.0, -AWAY)


MAKERS = {"mystery_rim": mystery_rim, "mystery_glass": mystery_glass, "mystery_pinion": mystery_pinion, "mystery_frame": mystery_frame, "mystery_cover": mystery_cover}
result = MAKERS.get(target_part, mystery_rim)()
