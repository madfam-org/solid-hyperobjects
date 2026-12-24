"""
Candle and incense clock — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Two clocks that burn. A candle ringed at every hour, with small weights pinned into the wax that
drop and ring in the dish as their hour melts away. And a tray whose winding groove is filled with
powdered incense, a trail that smoulders from hour peg to hour peg.

Parts:
  - candle: ringed at every hour; its wick stands on top
  - holder: a dish that rings, with a socket and a loop
  - hour_weight: its pin goes into the wax at a ring
  - incense_tray: one groove from end to end
  - incense_lid: lets the smoke out and the air in
  - hour_peg: stands beside the groove at every hour

Model frame: millimetres, +y up and +z toward the viewer. The candle clock stands on y = 0 with
its axis at the origin; the hour weight is pinned at the first ring. The tray has its own origin
in the middle of its underside, with the lid on top and the peg in the first hour's hole

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write candle-clock`.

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


target_part = str(PARAM(lambda: target_part, "candle"))
candle_dia = float(PARAM(lambda: candle_dia, 22))
burn = float(PARAM(lambda: burn, 22))
hours = int(PARAM(lambda: hours, 6))
burnt = float(PARAM(lambda: burnt, 0))
ball_dia = float(PARAM(lambda: ball_dia, 8))
dish_dia = float(PARAM(lambda: dish_dia, 110))
tray = float(PARAM(lambda: tray, 130))
groove = float(PARAM(lambda: groove, 6))
trail = float(PARAM(lambda: trail, 120))
wall = float(PARAM(lambda: wall, 3))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_teeth clock_wheels clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
C = candle_dia / 2.0
DEEP = 0.9 * candle_dia                       # of the holder's socket
SEAT = 1.5 * wall                             # the candle's foot stands at this height
LEFT = hours - burnt                          # hours of candle still standing
TIP = SEAT + DEEP + wall + LEFT * burn        # its top

HALF = tray / 2.0
EDGE = 1.5 * wall                             # the tray's outer wall
ROOM = tray - 2.0 * EDGE                      # inside it
TURNS = int((ROOM + wall) / (groove + wall))  # straight runs of the groove
PITCH = (ROOM - groove) / (TURNS - 1.0)       # from one run to the next
RUN = ROOM - groove                           # length of a run between the bends' axes
TRAIL = TURNS * RUN + (TURNS - 1) * PITCH     # length of the whole groove
FULL = int(TRAIL / trail)                     # whole hours in it
LOW = 1.6 * wall                              # floor of the groove
HIGH = LOW + 1.1 * groove                     # upper face of the tray
PEG = 0.5 * (PITCH - groove)                  # diameter of a peg's foot


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def candle():
    foot = SEAT + play
    body = disc(candle_dia, TIP - foot, foot)
    cut = 0.03 * candle_dia
    for k in range(1, int(LEFT - 0.25) + 1):
        body = body.cut(tube(candle_dia + 2.0, candle_dia - 2.0 * cut, 2.0 * cut, SEAT + DEEP + wall + k * burn - cut))
    return stand(body.union(disc(0.1 * candle_dia, 0.5 * candle_dia, TIP - 0.1 * candle_dia)))


def holder():
    r, c = dish_dia / 2.0, C + play
    lip = 1.6 * ball_dia + wall
    body = turned([(0.0, 0.0), (0.72 * r, 0.0), (0.8 * r, 0.12 * lip), (r - 0.4 * wall, lip), (r, lip + 0.5 * wall), (r - wall, lip + wall), (r - 1.4 * wall, lip), (0.8 * r - 0.9 * wall, 0.12 * lip + wall), (0.72 * r - 0.5 * wall, wall), (c + wall, wall), (c + wall, SEAT + DEEP), (c, SEAT + DEEP), (c, SEAT), (0.0, SEAT)])
    ring = min(0.75 * candle_dia, 1.2 * lip)
    loop = cq.Workplane("XZ").circle(ring / 2.0 + wall).circle(ring / 2.0).extrude(1.6 * wall).translate((r + ring / 2.0 + 0.4 * wall, 0.8 * wall, lip + 0.3 * wall))
    return stand(body.union(loop.cut(turned([(0.0, -4.0 * r), (0.0, 4.0 * r), (r - 0.8 * wall, 4.0 * r), (r - 0.8 * wall, lip), (0.8 * r - 0.4 * wall, 0.12 * lip + 0.5 * wall), (0.8 * r - 0.4 * wall, -4.0 * r)]))))


def hour_weight():
    """Pinned at the front, at the highest ring."""
    z = SEAT + DEEP + wall + int(LEFT - 0.25) * burn
    b, pin = ball_dia / 2.0, 0.16 * ball_dia
    a = math.degrees(math.asin(0.3))
    ball = [(b * math.cos(math.radians(t)), b * math.sin(math.radians(t))) for t in [-90.0 + a + (180.0 - 2.0 * a) * k / 14.0 for k in range(15)]]
    body = turned([(0.0, ball[0][1])] + ball + [(pin, ball[-1][1]), (pin, b + 0.25 * C), (0.35 * pin, b + 0.45 * C), (0.0, b + 0.45 * C)])      # the pin points up here
    return stand(body.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((0, -C - b - 0.1, z)))


def along(way):
    """The point of the groove at a distance from its start, and which side of it is free for a peg."""
    lap = RUN + PITCH
    k = min(int(way / lap), TURNS - 1)
    rest = way - k * lap
    right = 1.0 if k % 2 == 0 else -1.0
    y = -RUN / 2.0 + k * PITCH
    if rest <= RUN:
        return (right * (rest - RUN / 2.0), y)
    return (right * RUN / 2.0, y + rest - RUN)


def pegs():
    """Holes in the walls between two runs, or at the outer wall after the last."""
    out = []
    for k in range(1, FULL + 1):
        x, y = along(k * trail)
        row = min(TURNS - 2, int((y + RUN / 2.0) / PITCH + 0.001))
        x = max(-RUN / 2.0 + 0.5 * groove + PEG, min(RUN / 2.0 - 0.5 * groove - PEG, x))
        out.append((x, -RUN / 2.0 + (row + 0.5) * PITCH))
    return out


def incense_tray():
    body = slab((-HALF, HALF), (-HALF, HALF), (0.0, HIGH))
    a = RUN / 2.0 + groove / 2.0
    cut = None
    for k in range(TURNS):
        y = -RUN / 2.0 + k * PITCH
        run = slab((-a, a), (y - groove / 2.0, y + groove / 2.0), (LOW, HIGH + 1.0))
        cut = run if cut is None else cut.union(run)
        if k < TURNS - 1:
            x = RUN / 2.0 if k % 2 == 0 else -RUN / 2.0
            cut = cut.union(slab((x - groove / 2.0, x + groove / 2.0), (y - 0.1, y + PITCH + 0.1), (LOW, HIGH + 1.0)))
    body = body.cut(cut)
    for x, y in pegs():
        body = body.cut(disc(PEG + play, HIGH - LOW + 1.0, LOW, x, y))
    out = HALF + wall + play                            # a step for the lid
    body = body.union(slab((-out, out), (-out, out), (0.0, 1.2 * wall)))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            body = body.union(disc(4.0 * wall, 1.5 * wall + 0.2, -1.5 * wall, sx * (HALF - 2.0 * wall), sy * (HALF - 2.0 * wall)))
    return stand(body)


TALL = 2.2 * groove + 2.0 * wall              # room for the pegs under the lid


def incense_lid():
    out, inner, low = HALF + wall + play, HALF + play, 1.2 * wall + 0.1
    body = slab((-out, out), (-out, out), (low, HIGH + TALL + wall)).cut(slab((-inner, inner), (-inner, inner), (low - 1.0, HIGH + TALL)))
    cut = None
    for ring, count in ((0.3, 8), (0.62, 16)):          # slots like petals
        for k in range(count):
            piece = capsule((ring * HALF, 0.0), ((ring + 0.2) * HALF, 0.0), 0.075 * HALF, wall + 2.0, HIGH + TALL - 1.0).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / count)
            cut = piece if cut is None else cut.add(piece)
    return stand(body.cut(cut).union(turned([(0.0, HIGH + TALL + 0.5 * wall), (0.1 * HALF, HIGH + TALL + 0.5 * wall), (0.07 * HALF, HIGH + TALL + 2.0 * wall), (0.13 * HALF, HIGH + TALL + 3.5 * wall), (0.1 * HALF, HIGH + TALL + 5.0 * wall), (0.0, HIGH + TALL + 5.0 * wall)])))


def hour_peg():
    x, y = pegs()[0]
    foot = PEG
    body = disc(foot, HIGH - LOW, LOW + 0.1, x, y).union(turned([(0.0, HIGH + 0.1), (0.75 * foot, HIGH + 0.1), (0.75 * foot, HIGH + 0.1 + 0.3 * foot), (0.35 * foot, HIGH + 0.7 * foot), (0.35 * foot, HIGH + 1.2 * groove), (0.6 * foot, HIGH + 1.5 * groove), (0.35 * foot, HIGH + 1.9 * groove), (0.0, HIGH + 1.9 * groove)]).translate((x, y, 0)))
    return stand(body)


MAKERS = {"candle": candle, "holder": holder, "hour_weight": hour_weight, "incense_tray": incense_tray, "incense_lid": incense_lid, "hour_peg": hour_peg}
result = MAKERS.get(target_part, candle)()
