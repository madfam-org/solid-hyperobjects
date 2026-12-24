"""
Projection Clock — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A small lamp throws the time on the wall or the ceiling. The light passes through a dial cut in a
disc, past two clear discs that carry the hands, and out through a lens that screws in and out
until the picture is sharp.

Parts:
  - lamp_house: holds the lamp at one end and the dial at the other
  - dial_slide: its marks and figures are holes
  - hour_slide: clear, with a short dark hand
  - minute_slide: clear, with a long dark hand
  - focus_tube: screws into the lamp house and holds the lens
  - lens: flat on one side, round on the other
  - swivel_foot: lets the light point at the wall or the ceiling

Model frame: millimetres, +z along the light, from the lamp toward the wall; the dial's face is z
= 0 and twelve o'clock is drawn toward +y. The focus tube is drawn where it throws a sharp picture
two metres away. The foot stands under the house, with its axle along x.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write projection-clock`.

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


target_part = str(PARAM(lambda: target_part, "lamp_house"))
slide_dia = float(PARAM(lambda: slide_dia, 40))
slide_thick = float(PARAM(lambda: slide_thick, 1.2))
pinion_dia = float(PARAM(lambda: pinion_dia, 3))
focal = float(PARAM(lambda: focal, 45))
lens_dia = float(PARAM(lambda: lens_dia, 26))
glass = float(PARAM(lambda: glass, 1.49))
lamp_dia = float(PARAM(lambda: lamp_dia, 12))
pitch = float(PARAM(lambda: pitch, 3))
wall = float(PARAM(lambda: wall, 2))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_wheels clock_marks clock_bars

R = slide_dia / 2.0
SPACE = 0.6                                   # between one disc and the next
STEP = slide_thick + 1.0 + SPACE              # a disc, its hand, and a little air
SHARP = focal * 2000.0 / (2000.0 - focal)     # from the dial to the lens, for a wall two metres away
INSIDE = R + play                             # of the house, round the discs
THREAD = 0.35 * pitch                         # depth of the thread
TUBE = R + THREAD + 0.3                       # outside of the focus tube, over its thread; the discs pass through the house's nut
NUT_IN = TUBE + play                          # bore of the house's nut
RIDGE = 0.5 * pitch - 0.5 * play              # height of each thread; the two lie half a turn's advance apart
OUT = NUT_IN + wall                            # outside of the house
RIB = 1.2                                     # the ledge that the dial leans on
LENS_AT = SHARP
CURVE = (glass - 1.0) * focal                 # radius of the lens's round face
RISE = CURVE - math.sqrt(CURVE * CURVE - lens_dia * lens_dia / 4.0)
EDGE = 1.6                                    # the lens's edge
GRIP = 7.0
NUT = 4.0 * pitch                             # length of the house's thread
FRONT = 2.0 * STEP + slide_thick + 2.0        # where that thread begins
DEEP = 1.1 * slide_dia                        # from the lamp to the dial


def screw(radius, high, z, turns, wide):
    """A thread as one bent bar, half sunk in the wall it stands on."""
    count = int(16 * turns)
    return bent_bar([bar_corners(radius, 360.0 * turns * k / count, z + pitch * turns * k / count, wide, high) for k in range(count + 1)])


def lamp_house():
    body = turned([(lamp_dia / 2.0 + play, -DEEP - wall), (OUT, -DEEP - wall), (OUT, FRONT + NUT + pitch), (NUT_IN, FRONT + NUT + pitch), (NUT_IN, FRONT),
                   (INSIDE, FRONT - 1.0), (INSIDE, -slide_thick), (INSIDE - RIB, -slide_thick), (INSIDE - RIB, -DEEP), (lamp_dia / 2.0 + play, -DEEP)])
    body = body.union(screw(NUT_IN - 0.25 * THREAD, RIDGE, FRONT + 0.7 * pitch, NUT / pitch - 0.2, 1.5 * THREAD))
    for a in range(0, 360, 60):                        # to let the heat out
        body = body.cut(capsule((NUT_IN - 2.0, 0.0), (OUT + 2.0, 0.0), 0.2 * R, 0.4 * DEEP, -0.75 * DEEP).rotate((0, 0, 0), (0, 0, 1), a + 30.0))
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("YZ").circle(0.16 * R).extrude(wall + 3.0).translate((0 if s > 0 else -wall - 3.0, 0, -0.5 * DEEP)).translate((s * (OUT - 0.4 * wall), 0, 0)))
    return body


def dial_slide():
    body = drill(disc(slide_dia, slide_thick, -slide_thick), pinion_dia)
    marks = dial_marks(12, 0.84 * R, 0.94 * R, 0.05 * R, slide_thick + 2.0, -slide_thick - 1.0, skip=3)
    words = dial_figures(["12", "3", "6", "9"], 0.72 * R, 0.3 * R, slide_thick + 2.0, -slide_thick - 1.0)
    body = body.cut(marks.add(words))
    for clock in (180.0, 270.0):                       # the middles of the 6 and the 9 would fall out without a bridge
        x, y = dial_point(0.72 * R, clock)
        body = body.union(capsule((x, y - 0.2 * R), (x, y + 0.2 * R), 0.045 * R, slide_thick, -slide_thick))
    return body


def hand_disc(z, reach, width):
    body = disc(slide_dia, slide_thick, z).union(capsule((0.0, 0.0), (0.0, reach), width, 0.8, z + slide_thick - 0.2))
    return drill(body, pinion_dia)


def hour_slide():
    return hand_disc(SPACE, 0.44 * R, 0.13 * R)


def minute_slide():
    return hand_disc(SPACE + STEP, 0.66 * R, 0.08 * R)


def focus_tube():
    """Its thread stands in the house's; the lens lies on a ledge at the far end."""
    low, high = FRONT + 0.6, max(LENS_AT + EDGE + RISE + 2.0, FRONT + NUT + pitch + GRIP + 1.0)
    bore, ledge = lens_dia / 2.0 + 0.15, lens_dia / 2.0 - 1.2
    outside = TUBE - THREAD
    body = turned([(ledge, low), (outside, low), (outside, high - GRIP), (outside + THREAD + wall, high - GRIP), (outside + THREAD + wall, high), (bore, high), (bore, LENS_AT), (ledge, LENS_AT)])
    turns = (min(high - GRIP, FRONT + NUT) - low - 0.8 * pitch) / pitch
    skip = 0.2 * pitch + pitch                         # so that it lies between the turns of the house's
    return body.union(screw(outside + 0.25 * THREAD, RIDGE, FRONT + skip, max(0.6, turns - 1.2), 1.5 * THREAD))


def lens():
    r = lens_dia / 2.0
    top = LENS_AT + EDGE
    edge = [(0.0, LENS_AT + 0.02), (r, LENS_AT + 0.02), (r, top)]
    for k in range(1, 24):                             # the last step to the axis is flat
        x = r * (1.0 - k / 24.0)
        edge.append((x, top + math.sqrt(CURVE * CURVE - x * x) - CURVE + RISE))
    edge.append((0.0, edge[-1][1]))
    return turned(edge)


def swivel_foot():
    middle, down = -0.5 * DEEP, 1.3 * OUT + 6.0
    arm = max(3.0, 1.2 * wall)
    at = OUT + 1.0
    base = cq.Workplane("XZ").rect(2.0 * (at + arm), 1.5 * OUT).extrude(arm).translate((0, -down + arm, middle))
    for s in (-1.0, 1.0):
        x = s * (at + arm / 2.0)
        cheek = cq.Workplane("XY").box(arm, down, 0.6 * R, centered=(True, False, True)).translate((x, -down, middle)).union(cq.Workplane("YZ").circle(0.3 * R).extrude(arm).translate((x - arm / 2.0, 0, middle)))
        base = base.union(cheek.cut(cq.Workplane("YZ").circle(0.16 * R + play).extrude(arm + 2.0).translate((x - arm / 2.0 - 1.0, 0, middle))))
    return base


MAKERS = {"lamp_house": lamp_house, "dial_slide": dial_slide, "hour_slide": hour_slide, "minute_slide": minute_slide, "focus_tube": focus_tube, "lens": lens, "swivel_foot": swivel_foot}
result = MAKERS.get(target_part, lamp_house)()
