"""
Keyless Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What the crown of a watch does. Pushed in, it winds: a pinion on the stem turns the crown wheel
over the barrel. Pulled out, a lever and a yoke slide a second pinion along the square of the
stem, away from the winding teeth and into a small wheel that turns the hands, and a third lever
may stop the balance so that the seconds can be set too. Before it, every watch needed a separate
key.

Parts:
  - crown: the button outside the case
  - stem: square where the sliding pinion rides, with a groove for the setting lever
  - winding_pinion: turns the crown wheel; slanted teeth on its inner face
  - sliding_pinion: turns with the stem and slides along it
  - crown_wheel: passes the winding on to the barrel
  - setting_wheel: passes the setting on to the hands
  - setting_lever: its pin follows the stem's groove
  - yoke: slides the pinion when the lever pushes it
  - lever_spring: two notches: the clicks of the crown
  - hack_lever: the yoke swings it against the rim of the balance

Model frame: millimetres, +z toward the viewer (the back of the watch), every part where it works
with the crown pushed in: the stem's axis along x, the crown on +x, the inner face of the winding
pinion at x = 0. The levers lie under the stem, toward -z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write keyless-works`.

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


target_part = str(PARAM(lambda: target_part, "crown"))
stem_dia = float(PARAM(lambda: stem_dia, 7))
crown_dia = float(PARAM(lambda: crown_dia, 34))
stem_reach = float(PARAM(lambda: stem_reach, 44))
pull = float(PARAM(lambda: pull, 5))
slide = float(PARAM(lambda: slide, 5))
module = float(PARAM(lambda: module, 1.4))
winding_teeth = int(PARAM(lambda: winding_teeth, 16))
crown_wheel_teeth = int(PARAM(lambda: crown_wheel_teeth, 32))
sliding_teeth = int(PARAM(lambda: sliding_teeth, 11))
setting_wheel_teeth = int(PARAM(lambda: setting_wheel_teeth, 18))
lever_arm = float(PARAM(lambda: lever_arm, 16))
yoke_arm = float(PARAM(lambda: yoke_arm, 46))
lever_width = float(PARAM(lambda: lever_width, 6))
plate = float(PARAM(lambda: plate, 2.5))
screw_dia = float(PARAM(lambda: screw_dia, 3))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_teeth clock_wheels clock_drives

SQUARE = 0.68 * stem_dia                      # side of the stem's square
STEP = module * 1.1                           # height of the slanted teeth
SLANTS = 12
WIND_R, SLIDE_R = module * winding_teeth / 2.0, module * sliding_teeth / 2.0
WIND_LONG = 6.0 * module
END = 2.25 * module                           # the sliding pinion's inner teeth
WAIST = max(SQUARE * 0.7072 + 0.9, 0.56 * SLIDE_R)   # radius of its groove
GROOVE = 0.55 * lever_width + 2.0 * play
BODY = GROOVE + 5.0 * module
RIGHT = -STEP - play                          # the sliding pinion's right face
LEFT = RIGHT - BODY
YOKE_X = RIGHT - 2.5 * module - GROOVE / 2.0
SLOT = stem_dia * 0.55                        # width of the stem's groove
SLOT_X = WIND_LONG + pull + SLOT / 2.0 + 2.0
SLOT_R = 0.3 * stem_dia
TIP = LEFT - END - slide - 4.0
FLOOR = -SLIDE_R - 0.75 * module - 2.0 * plate - 1.4      # lower face of the levers
CROWN_LONG = 0.45 * crown_dia


def along_x(solid, x=0.0):
    """Turn a part drawn round z so that its axis lies along x and its +z face looks toward +x."""
    return solid.rotate((0, 0, 0), (0, 1, 0), 90).translate((x, 0, 0))


def crown():
    x = stem_reach
    body = knurled(crown_dia, CROWN_LONG, 30, 0.035 * crown_dia)
    rim = 0.1 * crown_dia
    body = body.cut(disc(crown_dia - 2.0 * rim, 0.4 * CROWN_LONG, -0.01)).union(disc(1.9 * stem_dia, 0.5 * CROWN_LONG, 0.02))
    return along_x(body.cut(disc(0.8 * stem_dia, 0.75 * CROWN_LONG, -1.0)), x)


def stem():
    square_from = TIP + 0.8 * stem_dia
    body = arbor([(0.5 * stem_dia, 0.8 * stem_dia), (0.45 * stem_dia, -square_from), (stem_dia, SLOT_X - SLOT / 2.0), (2.0 * SLOT_R, SLOT), (stem_dia, 1.2 * stem_dia + 2.0),
                  (0.8 * stem_dia - 0.2, stem_reach + 0.6 * CROWN_LONG - SLOT_X - SLOT / 2.0 - 1.2 * stem_dia - 2.0)], TIP)
    prism = cq.Workplane("XY").rect(SQUARE, SQUARE).extrude(0.4 - square_from).translate((0, 0, square_from))
    return along_x(body.union(prism))


def winding_pinion():
    body = flat(clock_pinion_outline(winding_teeth, module, crown_wheel_teeth), WIND_LONG)
    outer = min(SLIDE_R, 0.92 * pinion_root(winding_teeth, module, crown_wheel_teeth))
    teeth = face_saw(SLANTS, stem_dia / 2.0 + play / 2.0, outer, STEP * outer / SLIDE_R, 0.0, 0.0, 1, 0.4)
    # Drawn with the slanted teeth up, then turned over so that they look toward the sliding pinion.
    body = body.translate((0, 0, -WIND_LONG)).union(teeth)
    return along_x(drill(body, stem_dia + play).rotate((0, 0, 0), (1, 0, 0), 180))


def sliding_pinion():
    body = turned([(0.0, 0.0), (0.92 * SLIDE_R, 0.0), (SLIDE_R, 0.08 * SLIDE_R), (SLIDE_R, 2.5 * module), (WAIST, 2.5 * module), (WAIST, 2.5 * module + GROOVE), (SLIDE_R, 2.5 * module + GROOVE), (SLIDE_R, BODY), (0.0, BODY)])
    body = body.union(face_saw(SLANTS, 0.45 * SLIDE_R, SLIDE_R, STEP, BODY, 0.1 * module, 1, 0.4))
    inner = crown_teeth(sliding_teeth, 0.62 * SLIDE_R, SLIDE_R + 0.7 * module, END, module, 0.0, 0.4)
    collar = disc(2.0 * SLIDE_R + 1.4 * module, 1.2 * module, 0.0)
    body = body.union(collar).union(inner.rotate((0, 0, 0), (1, 0, 0), 180))
    side = SQUARE + play
    body = body.cut(cq.Workplane("XY").rect(side, side).extrude(4.0 * BODY).translate((0, 0, -2.0 * BODY)))
    return along_x(body, LEFT)


def blunt_outline(count):
    """A wheel that meets a pinion at a right angle: straight, slim teeth, as crown wheels have."""
    pitch, out = module * count / 2.0, []
    for k in range(count):
        for along, beyond in ((-0.6, -1.3), (-0.6, 0.0), (-0.2, 0.85), (0.2, 0.85), (0.6, 0.0), (0.6, -1.3)):
            out += turn([(pitch + beyond * module, along * module)], 360.0 * k / count)
    return out


CROWN_X = 1.2 * module - module * crown_wheel_teeth / 2.0           # the wheel's rim ends where the winding pinion begins
SETTING_X = LEFT - END - slide + 1.2 * module - module * setting_wheel_teeth / 2.0    # room for the teeth when they are in


def plate_wheel(count, x, z, first):
    body = drill(flat(blunt_outline(count), plate), 0.24 * module * count)
    return body.rotate((0, 0, 0), (0, 0, 1), first).translate((x, 0, z))


def crown_wheel():
    """Over the winding pinion, its axis toward the middle of the watch."""
    return plate_wheel(crown_wheel_teeth, CROWN_X, WIND_R - 0.1 * plate, 180.0 / crown_wheel_teeth if winding_teeth % 2 == 0 else 0.0)


def setting_wheel():
    """Under the inner end of the sliding pinion, out of its reach until the crown is pulled."""
    return plate_wheel(setting_wheel_teeth, SETTING_X, -SLIDE_R - 0.1 * module - plate / 2.0, 180.0 / setting_wheel_teeth)


# The levers, in the plane under the stem.
SWING = math.degrees(math.asin(pull / 2.0 / lever_arm)) * 2.0       # the setting lever's turn
LEVER_AT = (SLOT_X + pull / 2.0, -lever_arm * math.cos(math.radians(SWING / 2.0)))
LEAN = math.degrees(math.asin(slide / yoke_arm))                    # the yoke's turn
YOKE_AT = (YOKE_X, -yoke_arm)
NOSE = 0.32 * lever_width


def rolled(point, centre, degrees):
    x, y = turn([(point[0] - centre[0], point[1] - centre[1])], degrees)[0]
    return (x + centre[0], y + centre[1])


def off_line(point, start, end):
    """Distance from a point to a line, positive on its right as one looks from start to end."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    return ((point[0] - start[0]) * dy - (point[1] - start[1]) * dx) / math.hypot(dx, dy)


def nose_place():
    """The nose, with the crown in, so that with the crown out it holds the yoke at its full slide.

    It works as high as it can: the first depth that leaves it clear of the yoke with the crown in."""
    out_top, spot = rolled((YOKE_X, 0.0), YOKE_AT, LEAN), None
    for i in range(40):
        y = LEVER_AT[1] - (0.5 + 0.05 * i) * lever_arm
        low, high = YOKE_X - 2.0 * lever_width, LEVER_AT[0]
        for _ in range(40):
            x = (low + high) / 2.0
            if off_line(rolled((x, y), LEVER_AT, -SWING), YOKE_AT, out_top) < NOSE + lever_width / 2.0:
                low = x
            else:
                high = x
        spot = (x, y)
        if x - YOKE_X >= NOSE + lever_width / 2.0 + 0.5 * play or y < YOKE_AT[1] + 1.6 * lever_width:
            break
    return spot


NOSE_AT = nose_place()
CLICK = (LEVER_AT[0] + 0.75 * lever_arm, LEVER_AT[1] - 0.25 * lever_arm)    # the setting lever's second pin
PEG = 0.42 * lever_width


def setting_lever():
    pin = (SLOT_X, 0.0)
    corner = (LEVER_AT[0], NOSE_AT[1])
    body = capsule(LEVER_AT, pin, lever_width, plate, FLOOR).union(capsule(LEVER_AT, corner, lever_width, plate, FLOOR))
    body = body.union(capsule(corner, NOSE_AT, 2.0 * NOSE, plate, FLOOR)).union(capsule(LEVER_AT, CLICK, 0.8 * lever_width, plate, FLOOR))
    body = body.union(disc(1.2 * lever_width + 0.6, plate, FLOOR, *LEVER_AT))
    body = body.union(disc(SLOT - 2.0 * play, -SLOT_R - play - FLOOR, FLOOR, *pin))
    body = body.union(disc(PEG, plate + 0.6 * plate, FLOOR - 0.6 * plate, *CLICK))
    return drill(body, screw_dia, *LEVER_AT)


def yoke():
    top = (YOKE_X, 0.0)
    body = capsule(YOKE_AT, top, lever_width, plate, FLOOR).union(disc(1.3 * lever_width + 0.6, plate, FLOOR, *YOKE_AT))
    finger = cq.Workplane("XY").box(GROOVE - 2.0 * play, 0.9 * lever_width, -WAIST - play - FLOOR, centered=(True, True, False)).translate((top[0], top[1], FLOOR))
    return drill(body.union(finger), screw_dia, *YOKE_AT)


def lever_spring():
    """A strip whose end has two notches where the setting lever's pin rests."""
    low = FLOOR - 0.6 * plate - 0.01
    first, second = CLICK, rolled(CLICK, LEVER_AT, -SWING)
    screw_ = (first[0] - 0.2 * lever_arm, first[1] - 1.9 * lever_arm)
    ux, uy = first[0] - LEVER_AT[0], first[1] - LEVER_AT[1]
    far = math.hypot(ux, uy)
    ux, uy = ux / far, uy / far
    pad = (0.5 * lever_width + 0.5 * PEG)
    head = [(p[0] + pad * ux, p[1] + pad * uy) for p in (rolled(CLICK, LEVER_AT, 6.0), first, second)]
    body = capsule(head[0], head[1], lever_width, 0.6 * plate, low).union(capsule(head[1], head[2], lever_width, 0.6 * plate, low))
    side = (max(head[0][0], first[0]) + 0.7 * lever_width, first[1] - 0.8 * lever_arm)
    body = body.union(capsule(head[2], side, 0.3 * lever_width, 0.6 * plate, low)).union(capsule(side, screw_, 0.3 * lever_width, 0.6 * plate, low))
    body = body.union(disc(1.3 * lever_width, 0.6 * plate, low, *screw_))
    for p in (first, second):
        body = body.cut(disc(PEG + 2.0 * play, plate, low - 0.2 * plate, *p))
    return drill(body, screw_dia, *screw_)


STOP_AT = (YOKE_X - lever_width - 0.35 * yoke_arm, -0.72 * yoke_arm)


def stop_nose():
    """Where the stop lever leans on the yoke with the crown in."""
    y = -0.42 * yoke_arm
    return (YOKE_X - lever_width / 2.0 - NOSE - 0.02, y)


def hack_lever():
    nose = stop_nose()
    tip = (STOP_AT[0] - 0.8 * yoke_arm, STOP_AT[1] + 0.25 * yoke_arm)
    body = capsule(STOP_AT, nose, 2.0 * NOSE, plate, FLOOR).union(capsule(STOP_AT, tip, 0.3 * lever_width, plate, FLOOR))
    body = body.union(disc(1.3 * lever_width, plate, FLOOR, *STOP_AT)).union(disc(0.6 * lever_width, plate, FLOOR, *tip))
    return drill(body, screw_dia, *STOP_AT)


MAKERS = {"crown": crown, "stem": stem, "winding_pinion": winding_pinion, "sliding_pinion": sliding_pinion, "crown_wheel": crown_wheel, "setting_wheel": setting_wheel, "setting_lever": setting_lever, "yoke": yoke, "lever_spring": lever_spring, "hack_lever": hack_lever}
result = MAKERS.get(target_part, crown)()
