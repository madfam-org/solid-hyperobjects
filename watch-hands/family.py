"""
Watch and Clock Hands — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Hour, minute and seconds hands in six shapes with common names: baton, dauphine, leaf, pomme,
sword and spade. Each has the hub that fits its own arbor: a round pipe for the hours, a seat with
two flats for the minutes, a thin tube with a counterweight for the seconds.

Parts:
  - hour: short and wide, on the hour pipe
  - minute: long, on the cannon pinion
  - seconds: thin, with its counterweight

Model frame: millimetres, every hand on the dial's centre with its lower face at z = 0, pointing
to +y, which is twelve o'clock.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write watch-hands`.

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


target_part = str(PARAM(lambda: target_part, "hour"))
hand_shape = int(PARAM(lambda: hand_shape, 2))
hour_length = float(PARAM(lambda: hour_length, 36))
minute_length = float(PARAM(lambda: minute_length, 52))
seconds_length = float(PARAM(lambda: seconds_length, 54))
hand_width = float(PARAM(lambda: hand_width, 6))
thickness = float(PARAM(lambda: thickness, 1.2))
window = int(PARAM(lambda: window, 0))
hour_bore = float(PARAM(lambda: hour_bore, 9.2))
minute_bore = float(PARAM(lambda: minute_bore, 6.4))
minute_flats = float(PARAM(lambda: minute_flats, 5.4))
seconds_bore = float(PARAM(lambda: seconds_bore, 1.6))

# inline-parts: clock_wheels

def outline(length, width):
    """Half the blade, as (distance from the centre, half width) pairs from the hub to the tip."""
    h = width / 2.0
    if hand_shape == 1:
        return [(0.0, h), (length - 0.35 * h, h), (length, 0.65 * h)]
    if hand_shape == 2:
        return [(0.0, 0.5 * h), (0.2 * length, h), (length, 0.0)]
    if hand_shape == 3:
        return [(0.0, 0.35 * h)] + [(length * k / 12.0, max(0.35 * h * (1.0 - k / 12.0), h * math.sin(math.pi * k / 12.0) ** 0.9)) for k in range(1, 12)] + [(length, 0.0)]
    if hand_shape == 4:
        return [(0.0, 0.42 * h), (0.74 * length, 0.3 * h), (0.92 * length, 0.22 * h), (length, 0.0)]
    if hand_shape == 5:
        return [(0.0, 0.45 * h), (0.78 * length, h), (length, 0.0)]
    neck, head = 0.62 * length, 0.9 * h
    return [(0.0, 0.3 * h), (neck, 0.24 * h), (neck + 0.04 * length, 0.5 * head), (neck + 0.08 * length, head), (neck + 0.14 * length, 1.1 * head),
            (neck + 0.2 * length, 0.75 * head), (neck + 0.25 * length, 0.3 * head), (length, 0.0)]


def blade(length, width):
    """The flat hand itself, pointing to +y."""
    half = outline(length, width)
    points = [(w, y) for y, w in half if w > 0.0] + ([(0.0, half[-1][0])] if half[-1][1] == 0.0 else []) + [(-w, y) for y, w in reversed(half) if w > 0.0]
    body = flat(points, thickness)
    if hand_shape == 4:
        eye, ring = 0.74 * length, width
        body = body.union(disc(ring, thickness, 0.0, 0.0, eye)).cut(disc(0.55 * ring, thickness + 2.0, -1.0, 0.12 * ring, eye))
    elif window and hand_shape != 6:
        wall = max(0.8, 0.16 * width)
        low, high = 0.34 * length, 0.86 * length
        at = [low + (high - low) * k / 6.0 for k in range(7)]
        inside = [(y, reach(half, y) - wall) for y in at]
        inside = [(y, w) for y, w in inside if w > 0.35]
        if len(inside) > 2:
            body = body.cut(flat([(w, y) for y, w in inside] + [(-w, y) for y, w in reversed(inside)], thickness + 2.0, -1.0))
    return body


def reach(half, at):
    """Half width of the blade at a distance from the centre."""
    for (y0, w0), (y1, w1) in zip(half, half[1:]):
        if y0 <= at <= y1:
            return w0 + (w1 - w0) * (at - y0) / (y1 - y0)
    return 0.0


def hub(bore_, wall):
    return disc(bore_ + 2.0 * wall, 1.8 * thickness)


def hour():
    return drill(blade(hour_length, hand_width).union(hub(hour_bore, max(1.2, 0.18 * hour_bore))), hour_bore)


def minute():
    body = blade(minute_length, 0.8 * hand_width).union(hub(minute_bore, max(1.2, 0.2 * minute_bore)))
    hole = disc(minute_bore, 8.0 * thickness, -thickness)
    if minute_flats < minute_bore:
        hole = hole.intersect(cq.Workplane("XY").box(minute_flats, 3.0 * minute_bore, 40.0 * thickness))
    return body.cut(hole)


def seconds():
    width = max(0.8, 0.16 * hand_width)
    tail = 0.28 * seconds_length
    body = flat([(-width / 2.0, -tail), (width / 2.0, -tail), (0.6 * width / 2.0, seconds_length), (-0.6 * width / 2.0, seconds_length)], thickness)
    body = body.union(disc(3.2 * width, thickness, 0.0, 0.0, -tail)).union(hub(seconds_bore, max(1.0, 0.4 * seconds_bore)))
    return drill(body, seconds_bore)


MAKERS = {"hour": hour, "minute": minute, "seconds": seconds}
result = MAKERS.get(target_part, hour)()
