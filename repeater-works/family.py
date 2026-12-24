"""
Repeater Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

How a watch tells the time in the dark. Push a lever and three toothed racks fall, each until its
beak meets a snail: the hours, the quarters and the minutes. One ridge on the arbor then brings
them home one after another, and their teeth trip two hammers: low notes for the hours, two notes
for each quarter, high notes for the minutes. A governor inside a cup keeps the pace.

Parts:
  - quarter_snail: four steps, one turn in an hour
  - minute_snail: four arms of fifteen steps
  - hour_rack: twelve teeth for the low hammer
  - quarter_rack: two rows of three teeth, for both hammers
  - minute_rack: fourteen teeth for the high hammer
  - drive_arbor: its ridge picks up the racks in their order
  - push_lever: the thumb winds the spring with it
  - low_hammer: trips on the two lower rows of teeth
  - high_hammer: trips on the two upper rows
  - low_gong: a long bent wire on its foot
  - high_gong: a shorter wire
  - governor_rotor: two weights on thin arms that spread as it turns
  - governor_cup: the weights rub inside it

Model frame: millimetres, +z toward the viewer, the minute axis at the origin, every part drawn
silent: racks and arbor home, hammers just off the gongs. The racks turn round a post to the upper
left. The governor lies below by itself.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write repeater-works`.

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


target_part = str(PARAM(lambda: target_part, "quarter_snail"))
snail_dia = float(PARAM(lambda: snail_dia, 80))
wire = float(PARAM(lambda: wire, 2))
low_turn = float(PARAM(lambda: low_turn, 310))
high_turn = float(PARAM(lambda: high_turn, 250))
thickness = float(PARAM(lambda: thickness, 2.4))
gap = float(PARAM(lambda: gap, 0.6))
post_dia = float(PARAM(lambda: post_dia, 3.6))
play = float(PARAM(lambda: play, 0.15))

# inline-parts: clock_teeth clock_wheels clock_bars

R = snail_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
HOLE = post_dia + play
TAIL = 1.35 * R                               # from the racks' post to the ends of their beaks
POST = (-TAIL, 0.72 * R)
HOURS = math.degrees(0.62 * R / 11.0 / TAIL)  # one step, seen from that post: the same as in striking-works
QUARTERS = math.degrees(0.15 * R / TAIL)
MINUTES = math.degrees(0.042 * R / TAIL)
LAND = {"h": 0.25, "q": 0.1, "m": 0.2}        # each rack falls this part of a step too far
REACH = 2.2 * R                               # radius of the teeth
HIGH = 0.05 * R                               # their height
DIP = 0.034 * R                               # how deep the hammers' noses hang among them
PAUSE = 5.0
AFTER_Q = 3.0 * QUARTERS + PAUSE              # the arbor's turn after which the quarters have sounded
AFTER_M = AFTER_Q + 14.0 * MINUTES + PAUSE
HOME = AFTER_M + 4.0                          # and where it stops
BACK = -13.0 * HOURS - 1.0                    # how far the lever brings it back
AXLE = 0.18 * R                               # radius of the arbor, and of its ridge
RIDGE = 0.26 * R
HUB = 0.4 * R
KEY = 200.0                                   # where the ridge stands when the hours have sounded
HALF = 9.0                                    # half its width, in degrees
SPARE = 1.6 * play                            # room round the ridge
NOSE = 78.0                                   # the hammers' noses, seen from the racks' post
LEAN = 58.0                                   # how far the noses' arms lean from the radius
NOSE_ARM = 0.42 * R
OFF = NOSE + math.degrees(DIP / math.tan(math.radians(LEAN)) / REACH) + 0.12     # a tooth has let go here
FAR_HOUR = -170.0                             # the hour snail, turned round the racks' post


def there(radius, degrees):
    x, y = polar(radius, degrees)
    return (POST[0] + x, POST[1] + y)


def beak(k, step, land):
    """Where a beak's end lies after falling k steps."""
    first = math.degrees(math.asin(0.262 / 1.35)) + land * step
    return there(TAIL + 0.036 * R, first - (k + land) * step)


def snail(places, degrees):
    """A step for each place in turn; it turns clockwise by `degrees` from one to the next. Each begins half a minute early."""
    polars = [(math.hypot(x, y), math.degrees(math.atan2(y, x)) + degrees * k) for k, (x, y) in enumerate(places)]
    edges = [a - 3.0 for _, a in polars]
    edges.append(edges[0] + 360.0)
    out = []
    for (r, _), a, b in zip(polars, edges, edges[1:]):
        n = max(1, int((b - a) / 5.0))
        out += [polar(r, a + (b - a) * i / n) for i in range(n + 1)]
    return out


def quarter_snail():
    body = flat(snail([beak(k, QUARTERS, LAND["q"]) for k in range(4)], 90.0), T).union(disc(2.4 * post_dia, 2.0 * LEVEL, 0.0))
    return drill(body, HOLE)


def minute_snail():
    """Shown at the full hour, with the first step of the first arm at the top."""
    places = [beak(k % 15, MINUTES, LAND["m"]) for k in range(60)]
    return drill(flat(snail(places, 6.0), T, 2.0 * LEVEL), HOLE)


def teeth_row(step, count, z, sooner=0.0):
    """A spoke with teeth at its end. Their steep faces look to the left; as the rack comes home, moving left, each trips a nose once."""
    first = OFF + (0.5 + sooner) * step
    edge = [there(REACH - HIGH, first - step)]
    for k in range(count):
        edge += [there(REACH, first + k * step - 0.02 * step), there(REACH, first + k * step), there(REACH - HIGH, first + k * step + 0.04 * step)]
    last = first + (count - 1) * step + 2.0
    edge.append(there(REACH - HIGH, last))
    inner = [there(REACH - 0.2 * R, last - (last - first + step) * k / 10.0) for k in range(11)]
    return flat(edge + inner, T, z).union(capsule(there(0.3 * R, 0.5 * (first - step + last)), there(REACH - 0.14 * R, 0.5 * (first - step + last)), 0.13 * R, T, z))


def hub_slot(after, low, high):
    """The hub's bore, with the slot in which the arbor's ridge runs before it takes the rack along."""
    end = KEY + HALF + after + 0.3
    long = HOME - BACK + 2.0 * HALF + 4.0     # even for a rack that stays behind
    slot = sector(0.5 * AXLE, RIDGE + SPARE, end - long, end, high - low + 2.0, low - 1.0)
    return slot.union(disc(2.0 * AXLE + play, high - low + 2.0, low - 1.0)).translate((POST[0], POST[1], 0))


def rack(rows, tail, tip, drawn, low, after):
    """Rows of teeth, a hub, and a tail with its beak one level lower."""
    body = disc(2.0 * HUB, low[1] - low[0], low[0], *POST)
    for row in rows:
        body = body.union(row)
    a = math.degrees(math.atan2(tip[1] - POST[1], tip[0] - POST[0]))
    ox, oy = polar(1.0, a + 90.0)
    ax, ay = polar(1.0, a)
    point = lambda along, up: (tip[0] + ax * along * R + ox * up * R, tip[1] + ay * along * R + oy * up * R)
    blade = [point(-0.008, 0.0), point(0.008, 0.0), point(0.014, 0.17), point(0.045, 0.21), point(0.045, 0.3), point(-0.045, 0.3), point(-0.045, 0.21), point(-0.014, 0.17)]
    body = body.union(flat(blade, LEVEL + T, tail - LEVEL)).union(capsule(there(0.3 * R, a + 5.0), point(0.0, 0.25), 0.1 * R, T, tail))
    body = body.cut(hub_slot(after, *low))
    return body.rotate((POST[0], POST[1], 0), (POST[0], POST[1], 1), drawn)


def hour_rack():
    a = 7.5 * HOURS + FAR_HOUR
    first = there(TAIL, a)
    ox, oy = polar(0.06 * R, a - 90.0)          # striking-works feels with a round pin of this radius
    return rack([teeth_row(HOURS, 12, 0.0)], 0.0, (first[0] + ox, first[1] + oy), HOME, (0.0, T), 0.0)


def quarter_rack():
    rows = [teeth_row(QUARTERS, 3, LEVEL), teeth_row(QUARTERS, 3, 2.0 * LEVEL, 0.4)]
    return rack(rows, LEVEL, beak(-LAND["q"], QUARTERS, LAND["q"]), HOME - AFTER_Q, (LEVEL, 2.0 * LEVEL + T), AFTER_Q)


def minute_rack():
    return rack([teeth_row(MINUTES, 14, 3.0 * LEVEL)], 3.0 * LEVEL, beak(-LAND["m"], MINUTES, LAND["m"]), HOME - AFTER_M, (3.0 * LEVEL, 3.0 * LEVEL + T), AFTER_M)


SQUARE = 1.32 * AXLE


def drive_arbor():
    high = 3.0 * LEVEL + T + 0.5 * G
    body = disc(2.0 * AXLE, high + 0.4 * G).union(sector(0.5 * AXLE, RIDGE, KEY + HOME - HALF, KEY + HOME + HALF, high, 0.0))
    body = body.union(cq.Workplane("XY").box(SQUARE, SQUARE, T + 0.7 * G, centered=(True, True, False)).translate((0, 0, 4.0 * LEVEL - 0.2 * G)))
    return drill(body, HOLE).translate((POST[0], POST[1], 0))


def push_lever():
    """At the front; the thumb brings it clockwise."""
    long, z = 2.7 * R, 4.0 * LEVEL + 0.3 * G
    side = SQUARE + play
    body = disc(2.0 * HUB, T, z).union(capsule((0, 0), (long, 0), 0.24 * R, T, z)).union(cq.Workplane("XY").box(0.3 * R, 0.6 * R, 3.0 * T, centered=(True, True, False)).translate((long, 0, z)))
    body = body.cut(cq.Workplane("XY").box(side, side, T + 2.0, centered=(True, True, False)).translate((0, 0, z - 1.0)))
    return body.rotate((0, 0, 0), (0, 0, 1), 270.0).translate((POST[0], POST[1], 0))


U, V = polar(1.0, NOSE), polar(1.0, NOSE + 90.0)          # outward and to the left, at the noses
TIP = there(REACH - DIP, NOSE)
HAMMERS = tuple(TIP[i] + NOSE_ARM * (math.cos(math.radians(LEAN)) * U[i] - math.sin(math.radians(LEAN)) * V[i]) for i in (0, 1))
HEAD = 0.11 * R


def hammer(long, degrees, z):
    """A nose among the teeth, a hub on the hammers' post and a head just inside its gong."""
    at = lambda left, up: (TIP[0] + left * R * V[0] + up * R * U[0], TIP[1] + left * R * V[1] + up * R * U[1])
    nose = flat([at(0.0, 0.0), at(0.008, 0.0), at(0.05, 0.075), at(0.05, 0.16), at(-0.05, 0.16), at(0.0, 0.075)], LEVEL + T, z)
    x, y = HAMMERS
    end = head_place(long, degrees)
    body = nose.union(capsule(at(0.0, 0.14), (x, y), 0.08 * R, LEVEL + T, z)).union(disc(0.34 * R if 0.34 * R > HOLE + 2.0 else HOLE + 2.0, LEVEL + T, z, x, y))
    body = body.union(capsule((x, y), end, 0.1 * R, T, z)).union(disc(2.0 * HEAD, LEVEL + T, z, *end))
    return drill(body, HOLE, x, y)


def head_place(long, degrees):
    x, y = polar(long, NOSE - 90.0 + degrees)
    return (HAMMERS[0] + x, HAMMERS[1] + y)


LOW, HIGHER = (1.15 * R, 8.0), (0.8 * R, 14.0)            # the hammers' arms: length and outward lean


def low_hammer():
    return hammer(*LOW, 0.0)


def high_hammer():
    return hammer(*HIGHER, 2.0 * LEVEL)


def gong(arm, z, turn):
    """A wire bent round the racks' post, starting at its foot, beside the hammer's head."""
    x, y = head_place(*arm)
    radius = math.hypot(x - POST[0], y - POST[1]) + HEAD + 0.015 * R + wire / 2.0
    start = math.degrees(math.atan2(y - POST[1], x - POST[0])) - 24.0
    n = int(turn / 7.5)
    bar = bent_bar([bar_corners(radius, start - 3.0 + turn * k / n, z + (LEVEL + T) / 2.0, wire, wire) for k in range(n + 1)])
    foot = cq.Workplane("XY").box(0.42 * R, 0.3 * R, LEVEL + T, centered=(True, True, False)).cut(disc(HOLE, 3.0 * LEVEL, -1.0, 0.1 * R, 0.0))
    fx, fy = polar(radius + 0.13 * R, start - 5.0)
    body = bar.union(foot.rotate((0, 0, 0), (0, 0, 1), start - 5.0).translate((fx, fy, z)))
    return body.translate((POST[0], POST[1], 0))


def low_gong():
    return gong(LOW, 0.0, low_turn)


def high_gong():
    return gong(HIGHER, 2.0 * LEVEL, high_turn)


GOVERNOR = (0.0, -3.6 * R)
CUP = 0.62 * R


def governor_rotor():
    """Each arm runs round a third of a turn, so that it can bend."""
    thin = max(0.6, 0.022 * R)
    body = disc(0.32 * R if 0.32 * R > HOLE + 2.0 else HOLE + 2.0, T)
    for s in (0.0, 180.0):
        path = [polar(0.12 * R + (0.46 * R - 0.12 * R) * k / 12.0, s + 150.0 * k / 12.0) for k in range(13)]
        for a, b in zip(path, path[1:]):
            body = body.union(capsule(a, b, thin, T))
        body = body.union(sector(0.38 * R, CUP - 0.05 * R, s + 140.0, s + 195.0, T, 0.0))
    return drill(body, HOLE).translate((GOVERNOR[0], GOVERNOR[1], 0))


def governor_cup():
    wall = max(1.0, 0.05 * R)
    body = turned([(HOLE / 2.0, -G - wall), (CUP + wall, -G - wall), (CUP + wall, T), (CUP, T), (CUP, -G), (HOLE / 2.0, -G)])
    return body.translate((GOVERNOR[0], GOVERNOR[1], 0))


MAKERS = {"quarter_snail": quarter_snail, "minute_snail": minute_snail, "hour_rack": hour_rack, "quarter_rack": quarter_rack, "minute_rack": minute_rack, "drive_arbor": drive_arbor, "push_lever": push_lever, "low_hammer": low_hammer, "high_hammer": high_hammer, "low_gong": low_gong, "high_gong": high_gong, "governor_rotor": governor_rotor, "governor_cup": governor_cup}
result = MAKERS.get(target_part, quarter_snail)()
