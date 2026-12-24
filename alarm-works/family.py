"""
Alarm Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What wakes you. A nose on the hour wheel slides under a disc that you set by hand; when it finds
the disc's window the wheel rises, a lever lets the hammer go, and a small escapement with nothing
to slow it shakes the hammer to and fro until its spring runs down. With a buzzer disc and its cup
for clocks that have no hammer.

Parts:
  - set_disc: turned by hand; its window marks the hour
  - hour_ring: its nose slides under the disc until it finds the window
  - release_lever: rocks on its axis and takes its stop out of the hammer's way
  - alarm_wheel: pointed teeth that push two pins by turns
  - alarm_hammer: two pins, an arm and a head
  - buzzer_disc: a thin plate with a crystal that bends it
  - buzzer_cup: the room of air that makes it loud

Model frame: millimetres, +z toward the viewer, the hour axis at the origin, every part drawn
waiting: the nose against the disc, the stop beside the hammer. The hammer's post and the alarm
wheel lie to the left. The buzzer stands on the origin by itself.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write alarm-works`.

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


target_part = str(PARAM(lambda: target_part, "set_disc"))
disc_dia = float(PARAM(lambda: disc_dia, 40))
drop = float(PARAM(lambda: drop, 1.8))
teeth = int(PARAM(lambda: teeth, 15))
hammer_len = float(PARAM(lambda: hammer_len, 44))
buzzer_dia = float(PARAM(lambda: buzzer_dia, 20))
thickness = float(PARAM(lambda: thickness, 2))
gap = float(PARAM(lambda: gap, 0.5))
post_dia = float(PARAM(lambda: post_dia, 3))
play = float(PARAM(lambda: play, 0.15))

# inline-parts: clock_teeth clock_wheels

R = disc_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
HOLE = post_dia + play
NEAR, FAR = 0.58 * R, 0.8 * R                 # the nose's track
WIDE = 16.0                                   # degrees the nose covers, slope and all
FLAT = 4.0                                    # degrees of its top
RISE = drop - 0.5 * G                         # the ring stops a little short of the disc
PAD = 0.6 * T                                 # the lever's rounded end, and how high it stands
UNDER = -0.7 * R                              # where the lever presses the ring
ROCK = (-1.6 * R, -1.6 * PAD - T / 2.0)       # the lever's axis: x and z
HX = 3.0 * R                                  # the hammer's arm stands this far to the left
HAMMER = (-HX, -1.35 * R)
W = 0.8 * R                                   # radius of the alarm wheel
PITCH = 360.0 / teeth
SPAN = PITCH * (round(60.0 / PITCH - 0.5) + 0.5)     # between the two pins, seen from the wheel
DEEP = 0.2 * W                                # height of its teeth
PEG = 0.045 * W
SIDE = math.atan2(math.pi * W / teeth, DEEP)  # how a tooth's side leans from the radius
OUT = W - 0.42 * DEEP + PEG / math.sin(SIDE)  # the pins' circle, with the hammer upright
FARTHER = OUT / math.cos(math.radians(SPAN / 2.0))
WHEEL = (HAMMER[0], HAMMER[1] - FARTHER)
ARM = 0.11 * R
STOP = 0.07 * R                               # radius of the stop
STOP_AT = -HX + ARM / 2.0 + STOP + 0.02 * R


def set_disc():
    """The window begins at the top and lies on its anticlockwise side."""
    body = disc(2.0 * R, T, T + drop).union(disc(2.0 * post_dia + 2.0, 3.0 * T, T + drop))
    return drill(body.cut(sector(NEAR - 0.03 * R, FAR + 0.03 * R, 90.0, 90.0 + WIDE + 2.0, T + 2.0, T + drop - 1.0)), HOLE + 0.4)


def hour_ring():
    """Its nose has a steep side and a slope; the wheel turns clockwise, so the slope goes ahead."""
    body = disc(1.9 * R, T)
    top = drop * 1.0
    nose = None
    for k in range(5):
        step = sector(NEAR, FAR, 90.0 - k * (WIDE - FLAT) / 5.0, 90.0 + FLAT, T + top * (1.0 - k / 5.0), 0.0)
        nose = step if nose is None else nose.union(step)
    return drill(body.union(nose.rotate((0, 0, 0), (0, 0, 1), 60.0)), HOLE)


def release_lever():
    """One end rounded under the ring, the axis in the middle, the stop at the other end."""
    x, z = ROCK
    wide = 0.3 * R
    low = z - T / 2.0
    bar = cq.Workplane("XY").box(UNDER - STOP_AT + STOP, wide, T, centered=(False, True, False)).translate((STOP_AT - STOP, 0, low))
    across = lambda radius, long, x0, z0: cq.Workplane("XZ").circle(radius).extrude(long).translate((x0, long / 2.0, z0))
    body = bar.union(across(PAD, wide, UNDER, -PAD)).union(cq.Workplane("XY").box(PAD, wide, 1.6 * PAD, centered=(True, True, False)).translate((UNDER, 0, low + 0.5 * T)))
    hub = max(T / 2.0 + 0.2, HOLE / 2.0 + max(0.8, 0.3 * post_dia))
    body = body.union(across(hub, 1.5 * wide, x, z)).union(cq.Workplane("XY").circle(STOP).extrude(0.55 * RISE - low).translate((STOP_AT, 0, low)))
    return body.cut(across(HOLE / 2.0, 2.0 * wide, x, z))


def alarm_wheel():
    half = 0.5 * PITCH
    outline = repeat([polar(W, -0.03 * half), polar(W, 0.03 * half), polar(W - DEEP, 0.93 * half), polar(W - DEEP, 1.07 * half)], teeth)
    body = flat(outline, T).cut(crossings(0.26 * W, 0.62 * W, 4, 0.14 * W, T + 2.0, -1.0))
    return drill(body, HOLE).rotate((0, 0, 0), (0, 0, 1), 90.0 + SPAN / 2.0 + 0.25 * PITCH).translate((WHEEL[0], WHEEL[1], -LEVEL))


def alarm_hammer():
    x, y = HAMMER
    head = (x, y + hammer_len)
    body = capsule((x, y), head, ARM, T).union(disc(2.4 * ARM if 2.4 * ARM > 2.0 * HOLE else 2.0 * HOLE, T, 0.0, x, y))
    for s in (-1.0, 1.0):
        px, py = polar(OUT, 90.0 + s * SPAN / 2.0)
        px, py = WHEEL[0] + px, WHEEL[1] + py
        body = body.union(capsule((x, y), (px, py), ARM, T)).union(disc(2.0 * PEG, LEVEL + T, -LEVEL, px, py))
    body = body.union(cq.Workplane("XY").box(0.42 * R, 0.24 * R, 1.6 * T, centered=(True, True, False)).translate((head[0], head[1], 0)))
    return drill(body, HOLE, x, y)


SHEET = max(0.3, 0.012 * buzzer_dia)


def buzzer_disc():
    return disc(buzzer_dia, SHEET, 0.22 * buzzer_dia).union(disc(0.68 * buzzer_dia, 0.8 * SHEET + 0.1, 0.22 * buzzer_dia - 0.8 * SHEET))


def buzzer_cup():
    b, tall = buzzer_dia / 2.0, 0.22 * buzzer_dia
    wall = max(0.8, 0.05 * buzzer_dia)
    body = turned([(0.0, -wall), (b + play + wall, -wall), (b + play + wall, tall + 2.0 * SHEET), (b + play, tall + 2.0 * SHEET), (b + play, tall), (b - wall, tall), (b - wall, 0.0), (0.0, 0.0)])
    body = body.cut(disc(0.16 * buzzer_dia, wall + 2.0, -wall - 1.0))
    for s in (-1.0, 1.0):
        body = body.cut(disc(max(0.8, 0.06 * buzzer_dia), wall + 2.0, -wall - 1.0, s * 0.3 * buzzer_dia, 0.0))
    return body


MAKERS = {"set_disc": set_disc, "hour_ring": hour_ring, "release_lever": release_lever, "alarm_wheel": alarm_wheel, "alarm_hammer": alarm_hammer, "buzzer_disc": buzzer_disc, "buzzer_cup": buzzer_cup}
result = MAKERS.get(target_part, set_disc)()
