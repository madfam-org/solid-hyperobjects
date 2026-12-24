"""
Striking Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

How a clock knows how many times to strike. In one way, a snail with twelve steps on the hour
hand's axis tells a toothed rack how far to fall, and a pallet gathers it back one tooth for each
blow. In the older way, a wheel with notches further and further apart does the counting. Both
lift the same hammer, and a fly beats the air to keep the blows even.

Parts:
  - hour_snail: twelve steps, one for each hour
  - strike_rack: its tail falls on the snail and its teeth are gathered one by one
  - rack_hook: keeps the teeth that have been gathered
  - gathering_pallet: one turn for each blow; its tail stops on the rack's pin
  - count_wheel: the older way: a notch after each hour's blows
  - count_lever: its blade feels for the notches
  - pin_wheel: each pin lifts the hammer once
  - strike_hammer: lifted by its tail, it falls by its own weight
  - strike_bell: a bowl on a post
  - fly: two vanes that slow the train

Model frame: millimetres, +z toward the viewer, the hour hand's axis at the origin, every part
drawn at rest: rack gathered, pallet stopped on its pin, hammer down. The count wheel and its
lever take the place of snail and rack, on the same axis.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write striking-works`.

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


target_part = str(PARAM(lambda: target_part, "hour_snail"))
snail_dia = float(PARAM(lambda: snail_dia, 100))
halves = int(PARAM(lambda: halves, 0))
pins = int(PARAM(lambda: pins, 8))
bell_dia = float(PARAM(lambda: bell_dia, 80))
bell_wall = float(PARAM(lambda: bell_wall, 2))
thickness = float(PARAM(lambda: thickness, 3))
gap = float(PARAM(lambda: gap, 0.6))
post_dia = float(PARAM(lambda: post_dia, 3.6))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels clock_cams

R = snail_dia / 2.0
T, G = thickness, gap
LEVEL = T + G
HOLE = post_dia + play
ARM = 0.1 * R
FALL = 0.62 * R / 11.0                        # from one step of the snail to the next
TAIL = 1.35 * R                               # from the rack's post to the end of its tail
TOOTH = math.degrees(FALL / TAIL)             # one tooth, seen from that post
REACH = 2.2 * R                               # radius of the teeth
HIGH = 0.075 * R                              # their height
POST = (-TAIL, 0.72 * R)
FEELER = 0.06 * R                             # radius of the tail's end
HOME = 7.5 * TOOTH                            # the tail's angle at rest, over the level line
PALLET_AT = 70.0                              # the pallet and the hook, seen from the rack's post
HOOK_AT = 86.0
FINGER = 0.14 * R
PALLET = polar(REACH + FINGER - 0.62 * HIGH, PALLET_AT)
PALLET = (POST[0] + PALLET[0], POST[1] + PALLET[1])
LAND = 0.25                                   # the rack falls this much of a tooth too far
FIRST = HOOK_AT - TOOTH * 10.0                # a steep face of the teeth lies here, at rest


def there(point, radius, degrees):
    x, y = polar(radius, degrees)
    return (point[0] + x, point[1] + y)


def rod(points, z, width):
    out = None
    for a, b in zip(points, points[1:]):
        piece = capsule(a, b, width, T, z)
        out = piece if out is None else out.union(piece)
    return out


def feeler(hour):
    """Where the tail's end lies when the rack has fallen for `hour` blows."""
    return there(POST, TAIL, HOME - (hour + LAND) * TOOTH if hour else HOME)


def hour_snail():
    """The step of twelve o'clock looks up; the later the hour, the deeper the step. It turns clockwise."""
    radii = [math.hypot(*feeler(k)) - FEELER for k in range(12, 0, -1)]
    at = math.degrees(math.atan2(feeler(6)[1], feeler(6)[0]))
    body = flat(stepped(radii, at + 15.0), T).union(disc(4.0 * post_dia + 2.0, T + G, 0.0))
    return drill(body, HOLE)


PIN = (PALLET[0] + 0.36 * R, PALLET[1] - 0.05 * R)
RIGHT, LEFT = int(round((HOOK_AT - PALLET_AT) / TOOTH)) + 2, 14      # teeth on each side of the hook


def strike_rack():
    """The teeth lie on the snail's level. The tail passes one level higher, so that it can fall deep beside a high step."""
    first = HOOK_AT - RIGHT * TOOTH
    edge = []
    for k in range(RIGHT + LEFT):
        a = first + k * TOOTH
        edge += [there(POST, REACH - HIGH, a), there(POST, REACH, a - 0.03 * TOOTH), there(POST, REACH, a + 0.14 * TOOTH)]
    last = first + (RIGHT + LEFT) * TOOTH
    edge.append(there(POST, REACH - HIGH, last))
    inner = [there(POST, REACH - 0.28 * R, last - (last - first) * k / 12.0) for k in range(13)]
    body = flat(edge + inner, T).union(rod([there(POST, REACH - 0.2 * R, 0.5 * (first + last)), POST], 0.0, 1.2 * ARM)).union(disc(2.4 * ARM, LEVEL + T, 0.0, *POST))
    body = body.union(rod([POST, feeler(0)], LEVEL, 1.2 * ARM)).union(disc(2.0 * FEELER, LEVEL + T, 0.0, *feeler(0)))      # the tail passes over the snail, its pin reaches down
    body = body.union(rod([there(POST, REACH - 0.2 * R, first + 1.0), PIN], 0.0, 0.8 * ARM)).union(disc(0.8 * ARM, LEVEL + T, 0.0, *PIN))
    return drill(body, HOLE, *POST)


HOOK_POST = there(POST, REACH + 0.2 * R, HOOK_AT + 26.0)


def rack_hook():
    """Its nose lies behind a steep face; pressed at its far end it lets the rack fall."""
    at = HOOK_AT
    nose = [there(POST, r, at + a * TOOTH) for r, a in ((REACH - 0.8 * HIGH, -0.06), (REACH + 0.02 * R, -0.12), (REACH + 0.16 * R, -0.12), (REACH + 0.16 * R, -1.5), (REACH + 0.05 * R, -1.1), (REACH - 0.58 * HIGH, -0.3))]
    base = there(POST, REACH + 0.13 * R, at - 0.9 * TOOTH)
    body = flat(nose, T).union(rod([base, HOOK_POST, there(HOOK_POST, 0.45 * R, HOOK_AT + 100.0)], 0.0, 0.8 * ARM)).union(disc(2.2 * ARM, T, 0.0, *HOOK_POST))
    return drill(body, HOLE, *HOOK_POST)


STOPPED = 197.0                               # where the pallet's finger stands at rest


def gathering_pallet():
    """The finger works on the rack's level, the tail one level higher."""
    claw = [(FINGER, -0.003 * R), (FINGER, 0.005 * R), (FINGER - 0.075 * R, 0.047 * R), (0.0, 0.06 * R), (0.0, -0.05 * R), (FINGER - 0.075 * R, -0.016 * R)]
    body = disc(0.15 * R, LEVEL + T).union(flat(claw, T).rotate((0, 0, 0), (0, 0, 1), STOPPED))
    top = math.degrees(math.atan2(PIN[1] - PALLET[1], PIN[0] - PALLET[0])) + math.degrees(math.asin((0.04 + 0.03) * R / math.hypot(PIN[0] - PALLET[0], PIN[1] - PALLET[1]))) + 0.4
    x, y = polar(0.37 * R, top)
    body = body.union(capsule((0.0, 0.0), (x, y), 0.06 * R, T, LEVEL))
    return drill(body, HOLE).translate((PALLET[0], PALLET[1], 0))


BLOWS = 90 if halves else 78
NOTCH = 0.12 * R


def rests():
    """How many blows have sounded at each notch of the count wheel."""
    out, count = [0], 0
    for hour in range(1, 13):
        for blows in ([hour, 1] if halves else [hour]):
            count += blows
            out.append(count)
    return out[:-1]


def count_wheel():
    """Drawn after twelve o'clock's last blow, with that notch at the top."""
    wide = 0.62 * 360.0 / BLOWS
    body = disc(2.0 * R, T).cut(crossings(0.3 * R, 0.76 * R, 4, 0.14 * R, T + 2.0, -1.0))
    for count in rests():
        a = 90.0 + 360.0 * count / BLOWS
        body = body.cut(sector(R - NOTCH, R + 1.0, a - wide / 2.0, a + wide / 2.0, T + 2.0, -1.0))
    return drill(body, HOLE)


COUNT_POST = (-1.25 * R, R + 0.1 * R)


def count_lever():
    """The blade stands in a notch; the far end holds a pin of the train."""
    thin = 0.34 * 2.0 * math.pi * R / BLOWS
    low = R - 0.9 * NOTCH
    blade = flat([(-thin / 2.0, low), (thin / 2.0, low), (thin / 2.0, R + 0.02 * R), (thin / 2.0 + 0.03 * R, R + 0.07 * R), (thin / 2.0 + 0.03 * R, R + 0.2 * R), (-thin / 2.0 - 0.03 * R, R + 0.2 * R), (-thin / 2.0 - 0.03 * R, R + 0.07 * R), (-thin / 2.0, R + 0.02 * R)], T)
    body = rod([COUNT_POST, (-0.5 * R, 1.2 * R), (0.0, 1.2 * R), (0.7 * R, 1.3 * R), (0.74 * R, 1.13 * R)], 0.0, ARM).union(blade).union(disc(2.4 * ARM, T, 0.0, *COUNT_POST))
    return drill(body, HOLE, *COUNT_POST)


WHEEL = (1.0 * R, 3.4 * R)
CIRCLE = 0.36 * R                             # of the pins
PEG = 0.035 * R
HAMMER = (WHEEL[0] + 0.95 * R, WHEEL[1])
HIT = 0.07 * R                                # how deep the hammer's tail stands in the pins' way


def pin_wheel():
    """The pins stand up on the hammer's level. One has just let the hammer go."""
    body = disc(2.0 * (CIRCLE + 0.1 * R), T, -LEVEL).cut(crossings(0.12 * R, 0.27 * R, 4, 0.08 * R, T + 2.0, -LEVEL - 1.0))
    for k in range(pins):
        x, y = polar(CIRCLE, 14.0 + 360.0 * k / pins)
        body = body.union(disc(2.0 * PEG, LEVEL + T, -LEVEL, x, y))
    return drill(body, HOLE).translate((WHEEL[0], WHEEL[1], 0))


def strike_hammer():
    """The tail points at the pin wheel, the head stands over the post."""
    tail = (WHEEL[0] + CIRCLE + PEG - HIT + 0.05 * R, WHEEL[1])
    head = (HAMMER[0], HAMMER[1] + 1.05 * R)
    body = rod([tail, HAMMER, head], 0.0, ARM).union(disc(2.4 * ARM, T, 0.0, *HAMMER))
    body = body.union(cq.Workplane("XY").box(0.36 * R, 0.24 * R, 1.6 * T, centered=(True, True, False)).translate((head[0], head[1], -0.3 * T)))
    return drill(body, HOLE, *HAMMER)


def strike_bell():
    """A bowl whose lip stands just beside the hammer's head, its mouth down."""
    b, deep = bell_dia / 2.0, 0.42 * bell_dia
    n = 14
    outer = [(b * (1.0 - 0.02) * math.sin(math.radians(90.0 * (1.0 - k / n))) ** 0.8, deep * math.cos(math.radians(90.0 * (1.0 - k / n))) ** 1.0) for k in range(n)]
    crown = 2.0 * post_dia
    outer = [(b, 0.0)] + [p for p in outer[1:] if p[0] > crown + 0.5] + [(crown, deep)]
    thick = lambda k: bell_wall * (1.0 - 0.35 * k / len(outer))
    inner = []
    for k, (x, z) in enumerate(outer):
        ax, az = outer[max(0, k - 1)]
        bx, bz = outer[min(len(outer) - 1, k + 1)]
        far = math.hypot(bx - ax, bz - az)
        inner.append((x - thick(k) * (bz - az) / far, z + thick(k) * (bx - ax) / far))
    inner[0] = (b - bell_wall, 0.0)
    inner[-1] = (crown, deep - 0.65 * bell_wall)
    hole = HOLE / 2.0
    body = turned([(hole, deep)] + outer[::-1] + inner + [(hole, deep - 0.65 * bell_wall)])
    lip = HAMMER[0] + 0.18 * R + 0.02 * R
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0).translate((lip + b, HAMMER[1] + 1.0 * R, 0.5 * T))


def fly():
    """Two vanes and a slot in the hub for the spring that holds them."""
    wide, long = 0.5 * R, 1.1 * R
    body = cq.Workplane("XY").box(long, max(1.2, 0.03 * R), wide, centered=(True, True, False)).union(disc(3.0 * post_dia, wide))
    body = body.cut(disc(HOLE, wide + 2.0, -1.0)).cut(tube(3.0 * post_dia + 2.0, 2.2 * post_dia + play, 0.12 * wide, 0.44 * wide))
    return body.translate((-0.35 * R, 3.9 * R, 0))


MAKERS = {"hour_snail": hour_snail, "strike_rack": strike_rack, "rack_hook": rack_hook, "gathering_pallet": gathering_pallet, "count_wheel": count_wheel, "count_lever": count_lever, "pin_wheel": pin_wheel, "strike_hammer": strike_hammer, "strike_bell": strike_bell, "fly": fly}
result = MAKERS.get(target_part, hour_snail)()
