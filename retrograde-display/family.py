"""
Retrograde Hand — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A hand that sweeps along an arc, reaches the last mark, and flies back to the first. A snail turns
once while the hand crosses its scale. A lever rides on the snail's edge, and its toothed arc
turns the hand's pinion. At the end of the edge the lever falls and the hand goes home.

Parts:
  - retro_snail: its edge rises for the whole turn, then drops
  - retro_lever: a round finger below, a toothed arc above
  - retro_pinion: carries the hand
  - retro_spring: presses the finger on the snail
  - retro_scale: an arc of marks round the hand's axis

Model frame: millimetres, +z toward the viewer, every part where it works, with the hand at the
first mark: the snail's axis at the origin, the lever's pivot to the left of it, the hand's axis
straight above that pivot. All the moving parts lie on z = 0.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write retrograde-display`.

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


target_part = str(PARAM(lambda: target_part, "retro_snail"))
span = float(PARAM(lambda: span, 120))
divisions = int(PARAM(lambda: divisions, 30))
long_every = int(PARAM(lambda: long_every, 5))
scale_dia = float(PARAM(lambda: scale_dia, 130))
relief = float(PARAM(lambda: relief, 0.8))
module = float(PARAM(lambda: module, 1.5))
pinion_teeth = int(PARAM(lambda: pinion_teeth, 12))
rack_teeth = int(PARAM(lambda: rack_teeth, 72))
arm = float(PARAM(lambda: arm, 40))
low_dia = float(PARAM(lambda: low_dia, 26))
nose = float(PARAM(lambda: nose, 3))
thickness = float(PARAM(lambda: thickness, 2.5))
bore = float(PARAM(lambda: bore, 5))
blade = float(PARAM(lambda: blade, 1.2))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_teeth clock_wheels clock_cams clock_marks

SWING = span * pinion_teeth / rack_teeth               # what the lever turns while the hand crosses its scale
LOW = low_dia / 2.0 + nose / 2.0                       # the finger's middle at the first mark, straight above the snail's axis
PIVOT = (-arm, LOW)                                    # level with the finger at the first mark, so that it falls along the drop
WAIT = math.degrees(math.asin(min(0.9, (nose / 2.0 + 0.3) / LOW))) / 360.0 * 1.1 + 0.004    # the part of a turn the drop takes
FAR = module * (rack_teeth + pinion_teeth) / 2.0       # from the lever's pivot to the hand's axis
HAND = (PIVOT[0], PIVOT[1] + FAR)
STEP = 360.0 / rack_teeth
HUB = max(1.8 * bore, bore + 4.0)
BEAM = max(1.3 * nose, 0.6 * HUB)                      # width of the lever's arms
BOW = 0.3 * (LOW + arm * math.sin(math.radians(SWING))) * (math.tan(math.radians(SWING)) + math.radians(SWING) * arm / (2.0 * math.pi * LOW)) ** 2 + 0.5
FACE = thickness + 0.5                                 # lower face of the scale


def spot(radius, degrees, about=(0.0, 0.0)):
    a = math.radians(degrees)
    return (about[0] + radius * math.cos(a), about[1] + radius * math.sin(a))


def retro_snail():
    """Drawn with the hand at the first mark. The drop follows the arc on which the finger falls."""
    count = 150
    track = [turn([lever_tip(PIVOT, arm, SWING * max(0.0, i / count - WAIT))], 360.0 * (i / count - WAIT))[0] for i in range(count + 1)]
    edge = cam_edge(track, nose + 0.06, False)
    fall = [turn([lever_tip(PIVOT, arm, SWING * (1.0 - i / 9.0))], -360.0 * WAIT)[0] for i in range(10)]
    for i in range(1, 9):
        part = i / 9.0
        edge.append(tuple(fall[i][k] + (edge[count][k] - fall[0][k]) * (1.0 - part) + (edge[0][k] - fall[9][k]) * part for k in (0, 1)))
    return drill(flat(edge, thickness), bore)


def retro_lever():
    """The finger's arm to the right, the toothed arc on top, a tail for the spring to the left."""
    tip = (arm, 0.0)
    knee = (tip[0] - (BEAM - nose) / 2.0, BEAM / 2.0 + max(BEAM / 2.0 + 0.8 * nose, BOW))      # the finger hangs from the beam, clear of the rising edge and of the drop
    body = disc(HUB, thickness).union(capsule((-0.45 * arm, 0.0), (0, 0), BEAM, thickness))
    body = body.union(capsule((0, 0), knee, BEAM, thickness)).union(capsule(knee, tip, nose, thickness))
    half = SWING / 2.0 + 2.5 * STEP
    middle = 90.0 - SWING / 2.0                        # it stands so far to the right at the first mark
    root = module * (rack_teeth / 2.0 - 1.9)
    teeth = turn(clock_wheel_outline(rack_teeth, module, pinion_teeth), 90.0 + STEP / 2.0)
    strut = max(1.6 * module, 0.35 * HUB)
    arc = flat(teeth, thickness).intersect(sector(root - max(2.5 * module, 1.1 * strut), module * rack_teeth, middle - half, middle + half, thickness + 2.0, -1.0))
    body = body.union(arc)
    for side in (-0.6, 0.6):
        body = body.union(capsule((0, 0), spot(root - 0.55 * strut, middle + side * half), strut, thickness))
    return drill(body, bore).translate((*PIVOT, 0))


def retro_pinion():
    body = flat(turn(clock_pinion_outline(pinion_teeth, module, rack_teeth), -90.0), thickness)
    seat = module * (pinion_teeth - 3.0) * 0.9
    body = body.union(disc(seat, 2.0 * thickness + 1.5, thickness - 0.2))
    return drill(body, 0.6 * bore).translate((*HAND, 0))


def retro_spring():
    """A thin blade under the lever's tail: it lifts the tail, and so presses the finger down."""
    tail = (PIVOT[0] - 0.42 * arm, PIVOT[1])
    end = (tail[0], tail[1] - (BEAM + blade) / 2.0 - 0.02)
    foot = (end[0] - 0.75 * arm, end[1] - 0.12 * arm)
    body = capsule(end, foot, blade, thickness).union(disc(2.4 * screw_dia, thickness, 0.0, *foot))
    return drill(body, screw_dia, *foot)


def retro_scale():
    """The first mark is to the left."""
    outer = scale_dia / 2.0
    wide = min(0.35 * 0.01745 * span * outer / divisions, 1.6)
    start, stop = 90.0 + span / 2.0, 90.0 - span / 2.0
    more = 57.3 * 2.2 * screw_dia / outer              # degrees beyond the last mark, for a screw
    body = sector(outer - 9.0, outer + 2.0, stop - more, start + more, thickness, FACE)
    for degrees in (stop - more, start + more):
        body = body.union(disc(3.2 * screw_dia, thickness, FACE, *spot(outer - 3.5, degrees)))
    for degrees in (stop - more, start + more):
        body = drill(body, screw_dia, *spot(outer - 3.5, degrees))
    for k in range(divisions + 1):
        a = start - span * k / divisions
        far = k % long_every == 0
        body = body.union(capsule(spot(outer - (6.5 if far else 3.5), a), spot(outer, a), wide * (1.5 if far else 1.0), relief + 0.2, FACE + thickness - 0.2))
    return body.translate((*HAND, 0))


MAKERS = {"retro_snail": retro_snail, "retro_lever": retro_lever, "retro_pinion": retro_pinion, "retro_spring": retro_spring, "retro_scale": retro_scale}
result = MAKERS.get(target_part, retro_snail)()
