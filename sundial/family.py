"""
Sundial — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Two sundials for your own latitude: one that lies flat in a garden and one that hangs on a wall.
Each is a plate with its hour lines cut in, and a style that points at the pole of the sky, so
that its shadow falls on the same line at the same hour all year.

Parts:
  - flat_dial: lies level, its noon line toward the pole
  - flat_style: rises at the angle of the latitude
  - wall_dial: hangs plumb, facing the noon sun
  - wall_style: leans out from the wall

Model frame: millimetres, the plate's face at z = 0 and its middle at the origin. On the flat dial
noon lies toward +y, which must point to the pole in your half of the world; on the wall dial noon
lies toward -y, straight down, and +z leaves the wall

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write sundial`.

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


target_part = str(PARAM(lambda: target_part, "flat_dial"))
latitude = float(PARAM(lambda: latitude, 19.5))
southern = int(PARAM(lambda: southern, 0))
east = float(PARAM(lambda: east, 0))
plate_dia = float(PARAM(lambda: plate_dia, 160))
plate = float(PARAM(lambda: plate, 6))
depth = float(PARAM(lambda: depth, 1))
halves = int(PARAM(lambda: halves, 1))
style_thick = float(PARAM(lambda: style_thick, 4))
screw_dia = float(PARAM(lambda: screw_dia, 4))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels clock_marks clock_cases

R = plate_dia / 2.0
SIDE = -1.0 if southern else 1.0              # morning falls to the left, or to the right south of the equator
HALF = style_thick / 2.0
RING = 0.76 * R                               # the lines end here, the figures stand outside
WIDTH = max(0.6, 0.008 * plate_dia)           # of a line
STYLE = 0.92 * R                              # length of the slanted edge
FLAT_ROOT, WALL_ROOT = -0.46 * R, 0.46 * R    # where the style leaves the plate, on the noon line
FLAT, WALL = math.radians(latitude), math.radians(90.0 - latitude)     # its angle with the plate


def shadow(hour, slope):
    """Angle from noon of the shadow at an hour of the clock, or None while the sun is behind the style's root."""
    sun = 15.0 * (hour - 12.0) + east
    if abs(sun) > 90.001:
        return None
    s = math.radians(sun)
    return math.degrees(math.atan2(math.sin(slope) * math.sin(s), max(0.0, math.cos(s))))


def lines(slope, root, noon):
    """[(hour, starting point, direction)]: `noon` is 1 where noon lies toward +y, -1 toward -y."""
    out = []
    for k in range(4 * 2, 20 * 2 + 1):
        if k % 2 and not halves:
            continue
        a = shadow(k / 2.0, slope)
        if a is None:
            continue
        for s in ((-1.0, 1.0) if abs(a) < 1e-6 else (math.copysign(1.0, a),)):      # noon is read from both edges
            out.append((k / 2.0, (SIDE * s * HALF, root), (SIDE * math.sin(math.radians(a)), noon * math.cos(math.radians(a)))))
    return out


def reach(start, way, radius):
    """How far along a line it is to the circle of this radius."""
    b = start[0] * way[0] + start[1] * way[1]
    return -b + math.sqrt(b * b - start[0] ** 2 - start[1] ** 2 + radius * radius)


def dial(slope, root, noon):
    rows = lines(slope, root, noon)
    marks, spots = None, {}
    for hour, start, way in rows:
        far, full = reach(start, way, RING), hour == int(hour)
        near = 0.16 * R if full else far - 0.12 * R
        x, y = (start[0] + way[0] * (near + far) / 2.0, start[1] + way[1] * (near + far) / 2.0)
        bar = cq.Workplane("XY").rect(far - near, WIDTH).extrude(depth + 1.0).rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(way[1], way[0]))).translate((x, y, -depth))
        marks = bar if marks is None else marks.add(bar)
        if full:
            d = reach(start, way, 0.88 * R)
            spots.setdefault(hour, []).append((start[0] + way[0] * d, start[1] + way[1] * d))
    spots = {h: (sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)) for h, q in spots.items()}
    row = [spots[h] for h in sorted(spots)]
    size = min(0.15 * R, 0.72 * min(math.dist(p, q) for p, q in zip(row, row[1:])))
    for h, (x, y) in spots.items():
        marks = marks.add(cq.Workplane("XY").text(str(int(h - 1) % 12 + 1), size, depth + 1.0, font=DIAL_FONT, kind="bold", combine=False).translate((x, y, -depth)))
    ring = tube(2.0 * RING + 2.0 * WIDTH, 2.0 * RING, depth + 1.0, -depth)
    body = disc(plate_dia, plate, -plate).cut(marks).cut(ring)
    for low, high in tabs(slope, root, noon):
        body = body.cut(slab((-HALF - play, HALF + play), (low - play, high + play), (-plate - 1.0, 1.0)))
    for a in (238.0, 302.0):                            # beyond the style's root no hour line runs
        x, y = polar(0.66 * R, a)
        body = drill(body, screw_dia, x, noon * y)
    return body


def foot_end(slope):
    """Length of the style's base."""
    return STYLE * max(0.4, math.cos(slope))


def tabs(slope, root, noon):
    b = foot_end(slope)
    return [tuple(sorted((root + noon * p * b, root + noon * q * b))) for p, q in ((0.18, 0.4), (0.62, 0.84))]


def style(slope, root, noon):
    """The slanted edge starts at the root; behind it the sheet comes back down to the plate."""
    b = foot_end(slope)
    tip = (STYLE * math.cos(slope), STYLE * math.sin(slope))
    side = [(0.0, 0.0), tip]
    if b - tip[0] < 0.02 * STYLE:
        side += [(b, 0.0)]                              # low latitudes: a plain triangle
    else:
        side += [(b, 0.12 * STYLE), (b, 0.0)]
    body = cq.Workplane("YZ").polyline([(root + noon * y, z) for y, z in side]).close().extrude(style_thick).translate((-HALF, 0, 0))
    for low, high in tabs(slope, root, noon):
        body = body.union(slab((-HALF, HALF), (low, high), (-plate, 0.5)))
    return body


def flat_dial():
    return dial(FLAT, FLAT_ROOT, 1.0)


def flat_style():
    return style(FLAT, FLAT_ROOT, 1.0)


def wall_dial():
    return dial(WALL, WALL_ROOT, -1.0)


def wall_style():
    return style(WALL, WALL_ROOT, -1.0)


MAKERS = {"flat_dial": flat_dial, "flat_style": flat_style, "wall_dial": wall_dial, "wall_style": wall_style}
result = MAKERS.get(target_part, flat_dial)()
