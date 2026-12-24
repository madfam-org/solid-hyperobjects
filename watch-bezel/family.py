"""
Watch Bezel — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The ring round the glass that the wearer turns. It snaps over the case and clicks from place to
place on a spring, one way only or both ways. Four scales go with it: minutes already spent under
water, speed over a measured distance, and the two halves of a slide rule that multiplies and
divides.

Parts:
  - bezel_ring: turns on the case; a ring of teeth inside its foot
  - click_spring: two long blades with a nose at each end
  - case_seat: what the bezel snaps on to
  - dive_insert: a mark to set, and the minutes since
  - speed_insert: seconds for one kilometre read as kilometres an hour
  - rule_insert: goes in the bezel
  - rule_scale: goes on the case, inside the other

Model frame: millimetres, +z toward the viewer, twelve o'clock toward +y. Every part lies where it
works, on one axis: the case's face is z = 0, the spring lies on it, the bezel turns over both and
carries its scale level with its top.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write watch-bezel`.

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


target_part = str(PARAM(lambda: target_part, "bezel_ring"))
bezel_dia = float(PARAM(lambda: bezel_dia, 160))
height = float(PARAM(lambda: height, 14))
grips = int(PARAM(lambda: grips, 40))
clicks = int(PARAM(lambda: clicks, 120))
one_way = int(PARAM(lambda: one_way, 1))
insert_width = float(PARAM(lambda: insert_width, 18))
insert_thick = float(PARAM(lambda: insert_thick, 2.4))
figure_size = float(PARAM(lambda: figure_size, 7))
engraving = float(PARAM(lambda: engraving, 0.6))
blade = float(PARAM(lambda: blade, 1.6))
spring_high = float(PARAM(lambda: spring_high, 3))
play = float(PARAM(lambda: play, 0.25))

# inline-parts: clock_teeth clock_wheels clock_marks

R = bezel_dia / 2.0
NOTCH = 0.03 * R
SEAT = R - 0.045 * R - 1.2                    # where the scale's seat ends, radius
BORE = SEAT - insert_width                    # the bezel's bore; the scale is as wide as the ledge
POST = BORE - play                            # the seat's wall
STEP = 360.0 / clicks
DEPTH = 0.4 * 2.0 * math.pi * BORE / clicks   # of a tooth
BLADE_IN = POST + DEPTH + 2.0 * play          # room for the nose to give way
TIP = BLADE_IN + blade + play
ROOT = TIP + DEPTH
SNAP = 2.0 * play + 0.3
RIB = spring_high + play + 1.0                # where the seat's rib begins
LEDGE = height - insert_thick
OPEN = POST - 0.8 * insert_width              # the opening for the glass
KEY = 0.24 * insert_width
NOSES = (-60.0, 240.0)


def bezel_ring():
    c = min(0.6, 0.2 * insert_thick)
    body = turned([(BORE, play), (R, play), (R, height - c), (R - c, height), (SEAT, height), (SEAT, LEDGE), (BORE, LEDGE),
                   (BORE, RIB + 2.0 * SNAP + 0.4), (BORE + SNAP, RIB + SNAP + 0.4), (BORE + SNAP, RIB + SNAP), (BORE, RIB)])
    teeth = saw_outline(clicks, ROOT, TIP) if one_way else star_outline(clicks, ROOT, TIP)
    body = body.cut(flat(teeth, spring_high + 2.0 * play, 0.0))
    size = min(0.62 * 2.0 * math.pi * R / grips, 0.3 * R)
    for k in range(grips):
        a, r = 2.0 * math.pi * (k + 0.5) / grips, R + size / 2.0 - NOTCH
        body = body.cut(disc(size, height + 2.0, -1.0, r * math.cos(a), r * math.sin(a)))
    return body


def nose(at):
    """A tooth of the spring, drawn in the gap that begins (or, both ways, lies) at angle `at`."""
    mid = BLADE_IN + blade / 2.0
    if one_way:
        way = [(ROOT - play, 0.95), (ROOT - 1.2 * play, 0.84), (TIP - 1.2 * play, 0.0), (mid, -1.4), (mid, -0.6), (mid, 0.2), (mid, 0.95)]
    else:
        way = [(ROOT - 1.4 * play, 0.0), (TIP - play, -0.42), (mid, -0.85), (mid, 0.0), (mid, 0.85), (TIP - play, 0.42)]
    return flat([polar(r, at + u * STEP) for r, u in way], spring_high)


def click_spring():
    body = sector(BLADE_IN, BLADE_IN + blade, NOSES[0] - 1.5 * STEP, NOSES[1] + 1.2 * STEP, spring_high)
    for at in NOSES:
        body = body.union(nose(at))
    foot = cq.Workplane("XY").box(4.0 * blade, BLADE_IN + 0.5 * blade - POST + KEY - play, spring_high, centered=(True, False, False))
    return body.union(foot.translate((0, POST - KEY + play, 0)))


def case_seat():
    low = -max(2.0, 0.03 * R)
    body = turned([(OPEN, low), (0.96 * R, low), (0.96 * R, 0.0), (POST, 0.0), (POST, RIB), (POST + SNAP, RIB + SNAP), (POST + SNAP, RIB + SNAP + 0.4),
                   (POST, RIB + 2.0 * SNAP + 0.4), (POST, LEDGE), (OPEN, LEDGE)])
    slot = cq.Workplane("XY").box(4.0 * blade + 2.0 * play, KEY + 1.0, spring_high + play, centered=(True, False, False))
    return body.cut(slot.translate((0, POST - KEY, 0)))


def scale_ring(inner, outer):
    return tube(2.0 * outer, 2.0 * inner, insert_thick, LEDGE)


def engrave(body, marks, words, edge, sense, size):
    """Cut marks (clock angle, length) from `edge` toward `sense`, and words (clock angle, text) behind them."""
    z, deep, wide = height - engraving, engraving + 1.0, max(0.5, 0.012 * R)
    long = 0.26 * insert_width
    tools = None
    for clock, part in marks:
        mark = capsule(dial_point(edge + sense * 0.8 * wide, clock), dial_point(edge + sense * part * long, clock), wide, deep, z)
        tools = mark if tools is None else tools.add(mark)
    for clock, text in words:
        x, y = dial_point(edge + sense * (long + 0.75 * size + 0.4), clock)
        tools.add(cq.Workplane("XY").text(text, size, deep, font=DIAL_FONT, kind="bold", combine=False).rotate((0, 0, 0), (0, 0, 1), -clock).translate((x, y, z)))
    return body.cut(tools)


RING = (BORE + 0.2, SEAT - 0.5 * play)


def dive_insert():
    """A triangle to set at the minute hand, every minute of the first quarter, then every five."""
    body = scale_ring(*RING)
    marks = [(6.0 * m, 1.0 if m % 5 == 0 else 0.6) for m in range(1, 60) if m % 10 and (m < 15 or m % 5 == 0)]
    marks += [(60.0 * k, 0.75) for k in range(1, 6)]
    body = engrave(body, marks, [(60.0 * k, str(10 * k)) for k in range(1, 6)], RING[0], 1.0, figure_size)
    low, high, wide = RING[0] + 0.12 * insert_width, RING[1] - 0.12 * insert_width, 0.36 * insert_width
    return body.cut(flat([(0.0, low), (wide, high), (-wide, high)], engraving + 1.0, height - engraving))


SPEEDS = (60, 65, 70, 75, 80, 90, 100, 110, 120, 140, 160, 180, 200, 250, 300, 400)


def speed_insert():
    """The seconds hand stands at 6 degrees a second, so a speed stands at 21600 over itself."""
    places = [(21600.0 / v % 360.0, str(v)) for v in SPEEDS]
    return engrave(scale_ring(*RING), [(a, 1.0) for a, _ in places], places, RING[0], 1.0, figure_size)


def rule_places():
    numbers = [10 + k for k in range(10)] + [20 + 2 * k for k in range(10)] + [40 + 5 * k for k in range(12)]
    words = (10, 12, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90)
    marks = [(360.0 * math.log10(n / 10.0), 1.0 if n in words else 0.6) for n in numbers] + [(360.0 * math.log10(2.5), 1.0)]
    return marks, [(360.0 * math.log10(n / 10.0), str(n)) for n in words]


def rule_insert():
    marks, words = rule_places()
    return engrave(scale_ring(*RING), marks, words, RING[0], 1.0, figure_size)


def rule_scale():
    marks, words = rule_places()
    return engrave(scale_ring(OPEN + 0.2, POST), marks, words, POST, -1.0, min(figure_size, 0.3 * insert_width))


MAKERS = {"bezel_ring": bezel_ring, "click_spring": click_spring, "case_seat": case_seat, "dive_insert": dive_insert, "speed_insert": speed_insert, "rule_insert": rule_insert, "rule_scale": rule_scale}
result = MAKERS.get(target_part, bezel_ring)()
