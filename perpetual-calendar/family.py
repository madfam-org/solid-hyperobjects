"""
Perpetual Calendar — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A calendar that knows how long each month is, and which February has twenty-nine days. A wheel
that turns once in four years has an edge cut in forty-eight steps, one for each month. A lever
feels that edge every day; the deeper it falls, the farther its pawl reaches back, and on the last
evening of a short month it carries the date wheel over the missing days.

Parts:
  - date_star: thirty-one points, the snail the pawl works on, and the finger that moves the months
  - month_wheel: forty-eight months: the depth of each step is the days it lacks
  - annual_wheel: the simpler sort: every February counts as thirty days, to be corrected once a year
  - grand_lever: its peg feels the month, its tail is driven at night
  - month_pawl: slips over the snail going back and pushes its step going forward
  - night_wheel: one turn a day: a cam for the lever, then a finger for the date
  - date_jumper: holds the date wheel
  - month_jumper: holds the four-year wheel

Model frame: millimetres, +z toward the viewer, every part where it works at noon on the first of
a month: the date wheel's axis at the origin and its points on z = 0, the four-year wheel to its
right, the night wheel above it. The lever is drawn at the end of its stroke, with the pawl behind
the snail's step where it leaves it on the thirty-first.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write perpetual-calendar`.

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


target_part = str(PARAM(lambda: target_part, "date_star"))
star_dia = float(PARAM(lambda: star_dia, 64))
thickness = float(PARAM(lambda: thickness, 2))
gap = float(PARAM(lambda: gap, 0.4))
bore = float(PARAM(lambda: bore, 4))
play = float(PARAM(lambda: play, 0.2))
blade = float(PARAM(lambda: blade, 1.1))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_wheels clock_jumps clock_cams

U = star_dia / 64.0                           # the drawing was made for a date wheel of 64
PITCH = 360.0 / 31.0
LEVEL = thickness + gap
Z = [0.0, LEVEL, 2.0 * LEVEL, 3.0 * LEVEL]    # date points; months' points; snail and cams; the lever


def spot(radius, degrees, centre=(0.0, 0.0)):
    a = math.radians(degrees)
    return (centre[0] + radius * math.cos(a), centre[1] + radius * math.sin(a))


def swung(point, degrees):
    """A point of the lever when it has turned about its pivot."""
    a = math.radians(degrees)
    x, y = point[0] - PIVOT[0], point[1] - PIVOT[1]
    return (PIVOT[0] + x * math.cos(a) - y * math.sin(a), PIVOT[1] + x * math.sin(a) + y * math.cos(a))


# The date wheel and what turns it.
TIP = 32.0 * U
STEP = 2.0 * math.pi * TIP / 31.0
ROOT = TIP - 0.5 * STEP
NIGHT_REACH = 18.0 * U
NIGHT_ANGLE = 100.0
NIGHT = spot(finger_axis(31, TIP, NIGHT_REACH, 0.7), NIGHT_ANGLE)

# The four-year wheel.
MONTH_TIP = 36.0 * U
MONTH_ROOT = MONTH_TIP - 0.5 * 2.0 * math.pi * MONTH_TIP / 48.0
MONTH_REACH = 40.0 * U
MONTH = (finger_axis(48, MONTH_TIP, MONTH_REACH, 0.7), 0.0)
FULL = 32.0 * U

# The snail, the pawl and the lever.
LOW, HIGH = 13.0 * U, 18.5 * U
NOSE = 2.4 * U
END_ANGLE = 47.5                              # where the snail's step stands on the thirty-first
LAG = math.degrees(math.asin(0.5 * NOSE / (LOW + 0.5 * NOSE)))
PIVOT = (56.0 * U, 72.0 * U)
PAWL = 28.0 * U
PEG = 2.2 * U


def nose_at(steps):
    """The pawl's nose, resting on the snail's low side, `steps` days behind its last place."""
    return spot(LOW + 0.5 * NOSE, END_ANGLE + LAG + steps * PITCH)


def over_step(steps):
    """The nose where it has just cleared the top of the step, `steps` days back, and can fall behind it."""
    return spot(HIGH, END_ANGLE + math.degrees(math.asin(0.5 * NOSE / HIGH)) + (steps + 0.12) * PITCH)


def hinge_start():
    x, y = nose_at(0.0)
    a = math.radians(END_ANGLE + LAG)
    along, out = (math.sin(a), -math.cos(a)), (math.cos(a), math.sin(a))
    return (x + PAWL * (-0.2 * out[0] - 0.98 * along[0]), y + PAWL * (-0.2 * out[1] - 0.98 * along[1]))


HINGE = hinge_start()


def back_for(steps):
    """How far the lever must turn back (degrees, negative) for the nose to pass a step `steps` days behind."""
    goal, low, high = over_step(steps), -30.0, 0.0
    for _ in range(50):
        middle = (low + high) / 2.0
        hx, hy = swung(HINGE, middle)
        if math.hypot(hx - goal[0], hy - goal[1]) > PAWL:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


BACK = [min(-0.5, back_for(k)) for k in range(4)]          # for months that lack 0, 1, 2 and 3 days


def peg_place():
    """The peg at the end of the stroke, so that it falls square into the wheel, half way down its deepest step."""
    mx, my = MONTH
    far = math.hypot(PIVOT[0] - mx, PIVOT[1] - my)
    toward = math.degrees(math.atan2(PIVOT[1] - my, PIVOT[0] - mx))
    middle = 0.84 * FULL
    deep = spot(middle, toward - math.degrees(math.acos(middle / far)), MONTH)
    low, high = 0.0, 30.0
    for _ in range(50):
        turn_ = (low + high) / 2.0
        x, y = swung(deep, turn_)
        if math.hypot(x - mx, y - my) < FULL + 0.5 * PEG:
            low = turn_
        else:
            high = turn_
    return swung(deep, low - BACK[0])


BEAK = peg_place()
DEPTHS = [math.hypot(swung(BEAK, b)[0] - MONTH[0], swung(BEAK, b)[1] - MONTH[1]) - 0.5 * PEG for b in BACK]


def beak_angle(k):
    x, y = swung(BEAK, BACK[k])
    return math.degrees(math.atan2(y - MONTH[1], x - MONTH[0]))


LOBE = 16.0 * U


def tail_place():
    """The tail's peg against the night wheel's lobe, where the lobe pushes it the way it moves."""
    x, y = NIGHT[0], NIGHT[1] - LOBE
    for _ in range(12):
        dx, dy = x - PIVOT[0], y - PIVOT[1]
        far = math.hypot(dx, dy)
        x, y = NIGHT[0] - dy / far * (LOBE + 0.5 * PEG), NIGHT[1] + dx / far * (LOBE + 0.5 * PEG)
    return (x, y)


TAIL = tail_place()


def lever_at(t):
    """The lever's turn during the day, `t` from noon to noon: forward by eleven at night, back after one."""
    rest = BACK[3] - 0.7
    rise = (t - 5.5 / 24.0) / (5.5 / 24.0)
    fall = (t - 13.2 / 24.0) / (1.6 / 24.0)
    if rise <= 0.0 or fall >= 1.0:
        return rest
    if fall > 0.0:
        return rest * (0.5 - 0.5 * math.cos(math.pi * fall))
    if rise < 1.0:
        return rest * (0.5 + 0.5 * math.cos(math.pi * rise))
    return 0.0


def date_star():
    """Drawn on the first of a month."""
    body = flat(star_points(31, TIP, ROOT), thickness, Z[0]).rotate((0, 0, 0), (0, 0, 1), NIGHT_ANGLE + PITCH / 2.0)
    first = END_ANGLE - PITCH
    snail_ = [spot(HIGH - (HIGH - LOW) * min(1.0, i / 72.0), first - 4.0 * i) for i in range(90)] + [spot(LOW, first)]
    body = body.union(flat(snail_, thickness, Z[2])).union(disc(1.6 * LOW, Z[2] + 0.5 * thickness))
    arm = capsule((0, 0), (MONTH_REACH - 0.6 * U, 0), 1.2 * U, thickness, Z[1]).rotate((0, 0, 0), (0, 0, 1), -PITCH / 2.0)
    return drill(body.union(arm), bore)


def lacking(year, month, leap):
    """How many days a month falls short of thirty-one."""
    if month == 1:
        return (2 if year == 3 else 3) if leap else 1
    return 1 if month in (3, 5, 8, 10) else 0


def edge_of(leap):
    """The four-year wheel: forty-eight steps, January of the first year under the lever's peg."""
    radii = [DEPTHS[lacking(k // 12, k % 12, leap)] for k in range(48)]
    out = []
    for k, radius in enumerate(radii):
        middle = beak_angle(0) + 7.5 * k
        ends = (-3.75, -1.25, 1.25) if radius == radii[(k + 1) % 48] else (-3.75, -1.25, 1.25, 3.75)      # two equal months share a corner
        out += [spot(radius, middle + d) for d in ends]
    body = flat(out, thickness, Z[2]).union(flat(star_points(48, MONTH_TIP, MONTH_ROOT), thickness, Z[1]).rotate((0, 0, 0), (0, 0, 1), 180.0 + 3.75))
    body = body.union(disc(3.0 * bore, Z[2] - Z[1], Z[1]))
    return drill(body, bore).translate((MONTH[0], MONTH[1], 0))


def month_wheel():
    return edge_of(True)


def annual_wheel():
    return edge_of(False)


def grand_lever():
    wide = 4.0 * U
    body = disc(2.2 * wide, thickness, Z[3], *PIVOT)
    for place in (HINGE, BEAK, TAIL):
        body = body.union(capsule(PIVOT, place, wide, thickness, Z[3]))
    body = body.union(disc(1.25 * wide, thickness, Z[3], *HINGE)).union(disc(0.6 * wide, thickness + gap + 0.2, Z[2], *HINGE))
    for place in (BEAK, TAIL):
        body = body.union(disc(PEG, thickness + gap + 0.2, Z[2], *place))
    return drill(body, bore, *PIVOT)


def month_pawl():
    pin = 2.4 * U
    body = disc(2.0 * pin + 0.6 * U, thickness, Z[2], *HINGE).union(capsule(HINGE, nose_at(0.0), 1.7 * U, thickness, Z[2]))
    body = body.union(disc(NOSE, thickness, Z[2], *nose_at(0.0)))
    return drill(body, pin + 2.0 * play, *HINGE)


def night_wheel():
    """Drawn at noon: the finger points away from the date wheel."""
    tail = (TAIL[0] - PIVOT[0], TAIL[1] - PIVOT[1])
    far, start = math.hypot(*tail), math.degrees(math.atan2(tail[1], tail[0]))
    pivot = (PIVOT[0] - NIGHT[0], PIVOT[1] - NIGHT[1])
    edge = cam_edge(cam_track(pivot, far, lambda t: start + lever_at(t), 144, -1), PEG)
    body = flat(edge, thickness, Z[2]).union(disc(bore + 2.4 * U, Z[2] + 0.5 * thickness))
    body = body.union(finger(bore, bore + 2.4 * U, NIGHT_REACH, 1.6 * U, thickness).rotate((0, 0, 0), (0, 0, 1), NIGHT_ANGLE))
    return drill(body, bore).translate((NIGHT[0], NIGHT[1], 0))


def held(points, tip, root, degrees, away, centre, z):
    nose = nose_for(points, tip, root)
    out = tip + 0.7 * nose + blade
    return jumper(spot(nose_place(points, tip, root, nose), degrees, centre), spot(out, degrees, centre), spot(out + 0.6 * screw_dia, degrees + away, centre), nose, blade, thickness, screw_dia, z)


def date_jumper():
    return held(31, TIP, ROOT, NIGHT_ANGLE + 10.0 * PITCH, 40.0, (0.0, 0.0), Z[0])


def month_jumper():
    return held(48, MONTH_TIP, MONTH_ROOT, -90.0 + 45.0, 34.0, MONTH, Z[1])


MAKERS = {"date_star": date_star, "month_wheel": month_wheel, "annual_wheel": annual_wheel, "grand_lever": grand_lever, "month_pawl": month_pawl, "night_wheel": night_wheel, "date_jumper": date_jumper, "month_jumper": month_jumper}
result = MAKERS.get(target_part, date_star)()
