"""
Word Clock — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A clock with no hands and no figures: it lights the words that say the time, five minutes at a
time. A thin face with nine rows of letters lets the light through, a grid of cells keeps each
light behind its own letter, and a plate holds the lights. In Spanish or in English.

Parts:
  - letter_face: the letters are cut from behind and leave a skin that light passes through
  - light_grid: one cell for each letter
  - lamp_plate: one hole for each light
  - wall_frame: holds the three together and hangs on a nail

Model frame: millimetres, +z toward the reader, x to the right and y up, centred on the face. The
parts lie one behind the other as they work: the front of the face is the highest.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write word-clock`.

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


target_part = str(PARAM(lambda: target_part, "letter_face"))
cell = float(PARAM(lambda: cell, 14))
language = int(PARAM(lambda: language, 0))
margin = float(PARAM(lambda: margin, 8))
face_thick = float(PARAM(lambda: face_thick, 2))
skin = float(PARAM(lambda: skin, 0.6))
grid_depth = float(PARAM(lambda: grid_depth, 14))
wall = float(PARAM(lambda: wall, 1.2))
plate_thick = float(PARAM(lambda: plate_thick, 2.4))
lamp_dia = float(PARAM(lambda: lamp_dia, 5.1))
rim = float(PARAM(lambda: rim, 5))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_wheels clock_marks

SPANISH = ("ESONDLASKUNAR", "DOSTRESCUATRO", "CINCOSEISOCHO", "SIETEFNUEVELM", "DIEZONCEPDOCE", "YBMENOSVEINTE", "GVEINTICINCOH", "CINCORDIEZNLV", "CUARTOJMEDIAS")
ENGLISH = ("ITRISHALFXTEN", "QUARTERTWENTY", "FIVEMINUTESKB", "PASTLTOONETWO", "THREEFOURFIVE", "SIXSEVENEIGHT", "NINETENELEVEN", "TWELVEROCLOCK", "NOONZMIDNIGHT")
ROWS = ENGLISH if language else SPANISH
ACROSS, DOWN = 13, 9
WIDE, HIGH = ACROSS * cell + 2.0 * margin, DOWN * cell + 2.0 * margin
BACK = -grid_depth                            # the grid lies behind z = 0, the face in front of it


def middles():
    """The middle of every cell, row by row from the top left."""
    return [((k - (ACROSS - 1) / 2.0) * cell, ((DOWN - 1) / 2.0 - r) * cell) for r in range(DOWN) for k in range(ACROSS)]


def block(wide, high, deep, z):
    return cq.Workplane("XY").box(wide, high, deep, centered=(True, True, False)).translate((0, 0, z))


def letter_face():
    tools = None
    for (x, y), letter in zip(middles(), "".join(ROWS)):
        shape = cq.Workplane("XY").text(letter, 0.85 * cell, face_thick - skin + 1.0, font=DIAL_FONT, kind="bold", combine=False).translate((x, y, -1.0))
        tools = shape if tools is None else tools.add(shape)
    return block(WIDE, HIGH, face_thick, 0.0).cut(tools)


def light_grid():
    holes = cq.Workplane("XY").pushPoints(middles()).rect(cell - wall, cell - wall).extrude(grid_depth + 2.0).translate((0, 0, BACK - 1.0))
    return block(WIDE, HIGH, grid_depth, BACK).cut(holes)


def lamp_plate():
    holes = cq.Workplane("XY").pushPoints(middles()).circle(lamp_dia / 2.0).extrude(plate_thick + 2.0).translate((0, 0, BACK - plate_thick - 1.0))
    return block(WIDE, HIGH, plate_thick, BACK - plate_thick).cut(holes)


def wall_frame():
    """Open behind; a lip in front keeps the face in."""
    low, high = BACK - plate_thick - 2.0, face_thick + play + 1.6
    lip = min(0.5 * margin, 3.0)
    body = block(WIDE + 2.0 * (play + rim), HIGH + 2.0 * (play + rim), high - low, low)
    body = body.cut(block(WIDE + 2.0 * play, HIGH + 2.0 * play, face_thick + play - low + 1.0, low - 1.0)).cut(block(WIDE - 2.0 * lip, HIGH - 2.0 * lip, high - low + 2.0, low - 1.0))
    nail = cq.Workplane("XY").box(0.4 * WIDE, 0.55 * rim + 1.0, 3.0, centered=(True, False, False)).translate((0, HIGH / 2.0 + play - 1.0, low + 2.0))
    return body.cut(nail)


MAKERS = {"letter_face": letter_face, "light_grid": light_grid, "lamp_plate": lamp_plate, "wall_frame": wall_frame}
result = MAKERS.get(target_part, letter_face)()
