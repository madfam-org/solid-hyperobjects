"""
Mainspring and Barrel — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Where a watch keeps its strength: a long steel ribbon coiled inside a drum whose edge is the first
wheel of the train. Winding turns the arbor and draws the ribbon tight round it; running down, the
ribbon opens against the wall and turns the drum. The ribbon is drawn both ways, wound and run
down, with the same length in each, so the turns a barrel gives can be counted.

Parts:
  - barrel: the drum, toothed at its edge, with the hook that holds the spring's outer end
  - cover: the lid that snaps into the drum
  - core: the core with its hook, two journals and the winding square
  - spring_wound: the ribbon drawn tight round the arbor
  - spring_down: the same ribbon, open against the wall

Model frame: millimetres, every part on the arbor's axis and at the height it works at: z = 0 is
the outside of the drum's floor, and the cover closes it at `height`. A tooth and both ends of the
spring lie on +x.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write mainspring-barrel`.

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


target_part = str(PARAM(lambda: target_part, "barrel"))
barrel_teeth = int(PARAM(lambda: barrel_teeth, 72))
module = float(PARAM(lambda: module, 1.2))
leaves = int(PARAM(lambda: leaves, 12))
face = float(PARAM(lambda: face, 3))
height = float(PARAM(lambda: height, 14))
wall = float(PARAM(lambda: wall, 2))
ribbon = float(PARAM(lambda: ribbon, 0.8))
air = float(PARAM(lambda: air, 0.4))
core_dia = float(PARAM(lambda: core_dia, 14))
journal_dia = float(PARAM(lambda: journal_dia, 7))
journal_low = float(PARAM(lambda: journal_low, 3))
journal_high = float(PARAM(lambda: journal_high, 3))
square = float(PARAM(lambda: square, 4.5))

# inline-parts: clock_teeth clock_wheels clock_springs

DRUM = module * (barrel_teeth / 2.0 - 2.2)    # outside of the drum, radius
ROOM = DRUM - wall                            # inside of its wall
CORE = core_dia / 2.0
STEP = ribbon + air
MIDDLE = math.sqrt((ROOM ** 2 + CORE ** 2) / 2.0)    # the ribbon fills half the room
INSIDE = height - 2.0 * wall                  # between floor and cover
NEAR = CORE + 0.35 + ribbon / 2.0             # the ribbon's two ends
FAR = ROOM - 0.25 - ribbon / 2.0
PEG, TALL = 1.6, 0.4 * INSIDE                 # width and height of the hooks
EYE = 0.4                                     # the hooks begin this far from the ribbon's ends


def hook_at(inner, outer, first):
    """A peg through the ribbon's eye. A wound ribbon pulls on its two ends, so each hook stands inside the ribbon, not behind it."""
    return cq.Workplane("XY").box(outer - inner, PEG, TALL, centered=(False, False, True)).translate((inner, first, height / 2.0))


def even(count):
    return max(2, 2 * int(round(count / 2.0)))


WOUND = even(2.0 * (MIDDLE - CORE) / STEP)    # half turns round the core, wound
DOWN = even(2.0 * (ROOM - MIDDLE) / STEP)     # half turns against the wall, run down


def ribbon_of(distances):
    """The spiral, a little ribbon beyond each hook, and the two eyes."""
    high, half = INSIDE - 0.8, ribbon / 2.0
    more = math.degrees(2.2 / NEAR), math.degrees(2.2 / FAR)
    body = coil(distances, ribbon, high, wall + 0.4)
    body = body.union(sector(NEAR - half, NEAR + half, -more[0], 0.01, high, wall + 0.4)).union(sector(FAR - half, FAR + half, -0.01, more[1], high, wall + 0.4))
    for x, y in ((NEAR, EYE - 0.2), (FAR, -EYE - PEG - 0.2)):
        body = body.cut(cq.Workplane("XY").box(2.0 * ribbon + 1.0, PEG + 0.4, TALL + 0.4, centered=(True, False, True)).translate((x, y, height / 2.0)))
    return body


def spring_wound():
    turns = [NEAR + STEP / 2.0 * i for i in range(WOUND + 1)]
    return ribbon_of(turns + [(turns[-1] + FAR) / 2.0, FAR])


def spring_down():
    turns = [FAR - STEP / 2.0 * i for i in range(DOWN + 1)][::-1]
    return ribbon_of([NEAR, (NEAR + turns[0]) / 2.0] + turns)


def barrel():
    body = flat(clock_wheel_outline(barrel_teeth, module, leaves), face).union(disc(2.0 * DRUM, height - face / 2.0, face / 2.0))
    body = body.cut(disc(2.0 * ROOM, height, wall)).cut(disc(2.0 * ROOM + wall, height, height - wall))
    return drill(body.union(hook_at(FAR - 0.4 * ribbon, ROOM + 0.5 * wall, -EYE - PEG)), journal_dia + 0.3)


def cover():
    body = disc(2.0 * ROOM + wall - 0.1, wall, height - wall)
    notch = cq.Workplane("XY").box(wall, 0.35 * ROOM, 3.0 * wall).translate((-ROOM - 0.25 * wall, 0, height))
    return drill(body.cut(notch), journal_dia + 0.3)


def core():
    body = arbor([(journal_dia, wall + journal_low + 0.2), (core_dia, INSIDE - 0.4), (journal_dia, wall + journal_high + 0.2)], -journal_low)
    body = body.union(hook_at(0.25 * journal_dia, NEAR + 0.4 * ribbon, EYE).intersect(disc(2.0 * (NEAR + 0.4 * ribbon), height)))
    return body.union(cq.Workplane("XY").rect(square, square).extrude(2.0 * square + 0.5).translate((0, 0, height + journal_high - 0.5)))


MAKERS = {"barrel": barrel, "cover": cover, "core": core, "spring_wound": spring_wound, "spring_down": spring_down}
result = MAKERS.get(target_part, barrel)()
