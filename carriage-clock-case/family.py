"""
Carriage clock case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A small brass case with glass on every side, made to travel: a moulded base, four posts with
grooves for the panes, a top with a window over the escapement, a door behind for the key, and a
handle that folds down.

Parts:
  - base: moulded, with four sockets and a groove along three sides
  - top_frame: the same sockets upside down, and a window
  - corner_post: four alike, with two grooves each
  - front_glass: before the dial
  - side_glass: two alike
  - top_glass: over the escapement
  - rear_door: turns on two pins held by base and top
  - handle: folds down behind
  - handle_screw: one at each side

Model frame: millimetres, +y up and +z toward the viewer, the middle of the case's height and
width at the origin, the dial's front in the plane z = 0

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write carriage-clock-case`.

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


target_part = str(PARAM(lambda: target_part, "base"))
wide = float(PARAM(lambda: wide, 96))
high = float(PARAM(lambda: high, 124))
deep = float(PARAM(lambda: deep, 84))
front = float(PARAM(lambda: front, 16))
post = float(PARAM(lambda: post, 9))
base_high = float(PARAM(lambda: base_high, 15))
top_high = float(PARAM(lambda: top_high, 11))
bar = float(PARAM(lambda: bar, 5))
glass = float(PARAM(lambda: glass, 2))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_wheels clock_bars clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
X, H = wide / 2.0, high / 2.0
NEAR, REAR = -front, deep - front             # front and back of the posts
MIDDLE = (NEAR + REAR) / 2.0
Y = deep / 2.0
DEEP = 0.28 * post                            # of the grooves
SLOT = glass + 2.0 * play
SOCKET = 0.7 * post                           # how deep the posts stand in base and top
SINK = 0.35 * post                            # and the panes


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def centres():
    return [(sx * (X - post / 2.0), MIDDLE + sy * (Y - post / 2.0)) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]


def seats(body, z):
    """Sockets for the posts, and grooves for the panes at the front and at both sides."""
    a = post / 2.0 + play
    half = SLOT / 2.0
    for x, y in centres():
        body = body.cut(slab((x - a, x + a), (y - a, y + a), (z - SOCKET, z + SOCKET)))
    body = body.cut(slab((-X + 0.5 * post, X - 0.5 * post), (NEAR + 0.5 * post - half, NEAR + 0.5 * post + half), (z - SINK, z + SINK)))
    for s in (-1.0, 1.0):
        x = s * (X - 0.5 * post)
        body = body.cut(slab((x - half, x + half), (NEAR + 0.5 * post, REAR - 0.5 * post), (z - SINK, z + SINK)))
    return body


HINGE = (X - post - 0.7 * post, REAR - 0.5 * post)        # the rear door turns about this line
PIVOT = 0.22 * post


def base():
    b = base_high
    body = moulding(X, Y, [(0.35 * post, -H - b), (0.35 * post, -H - 0.72 * b), (0.12 * post, -H - 0.6 * b), (0.04 * post, -H - 0.38 * b), (0.14 * post, -H - 0.24 * b), (0.14 * post, -H)]).translate((0, MIDDLE, 0))
    body = body.cut(slab((-X + 2.0 * post, X - 2.0 * post), (NEAR + 2.0 * post, REAR - 2.0 * post), (-H - b - 1.0, -H - 0.35 * b)))
    return stand(drill(seats(body, -H), 2.0 * PIVOT + play, *HINGE).union(slab((HINGE[0] - post / 2.0, HINGE[0] + post / 2.0), (HINGE[1] - post / 2.0, HINGE[1] + post / 2.0), (-H - b, -H - SOCKET))))


def top_frame():
    t = top_high
    body = moulding(X, Y, [(0.14 * post, H), (0.14 * post, H + 0.3 * t), (0.04 * post, H + 0.42 * t), (0.1 * post, H + 0.7 * t), (-0.1 * post, H + t)]).translate((0, MIDDLE, 0))
    a, b = X - 1.7 * post, Y - 1.7 * post
    lip = 0.35 * post
    body = body.cut(slab((-a, a), (MIDDLE - b, MIDDLE + b), (H - 1.0, H + t + 1.0))).cut(slab((-a - lip, a + lip), (MIDDLE - b - lip, MIDDLE + b + lip), (H + t - glass - play, H + t + 1.0)))
    body = seats(body, H)
    body = body.cut(disc(2.0 * PIVOT + play, SOCKET, H - 0.5, *HINGE))
    for s in (-1.0, 1.0):
        body = body.cut(cq.Workplane("YZ").circle(0.25 * bar).extrude(1.2 * post).translate((s * X - (0.6 * post if s > 0 else 0.6 * post), MIDDLE, H + 0.56 * t)))
    return stand(body)


def corner_post():
    """Drawn at the front on the left. Turned by quarter turns about its own axis it fits every corner."""
    x, y = centres()[0]
    a, half = post / 2.0, SLOT / 2.0
    low = H + SOCKET - play
    body = slab((-a, a), (-a, a), (-low, low))
    body = body.cut(slab((a - DEEP, a + 1.0), (-half, half), (-low - 1.0, low + 1.0))).cut(slab((-half, half), (a - DEEP, a + 1.0), (-low - 1.0, low + 1.0)))
    return stand(body.translate((x, y, 0)))


PANE = H + SINK - play


def front_glass():
    a = X - post + DEEP - play
    y = NEAR + 0.5 * post
    return stand(slab((-a, a), (y - glass / 2.0, y + glass / 2.0), (-PANE, PANE)))


def side_glass():
    """Drawn on the left."""
    b, x = Y - post + DEEP - play, -X + 0.5 * post
    return stand(slab((x - glass / 2.0, x + glass / 2.0), (MIDDLE - b, MIDDLE + b), (-PANE, PANE)))


def top_glass():
    a, b = X - 1.7 * post + 0.35 * post - play, Y - 1.7 * post + 0.35 * post - play
    return stand(slab((-a, a), (MIDDLE - b, MIDDLE + b), (H + top_high - glass, H + top_high)))


def rear_door():
    """A frame with its pane in one piece; the pins stand on the line of its left post, seen from behind."""
    a, rail, h = X - post - 2.0 * play, 0.8 * post, H - 2.0 * play
    y = HINGE[1]
    half = 0.32 * post
    body = slab((-a, a), (y - half, y + half), (-h, h)).cut(slab((-a + rail, a - rail), (y - half - 1.0, y - glass / 2.0), (-h + rail, h - rail))).cut(slab((-a + rail, a - rail), (y + glass / 2.0, y + half + 1.0), (-h + rail, h - rail)))
    body = body.cut(slab((HINGE[0], a + 1.0), (y - post, y + post), (-h - 1.0, h + 1.0))).union(disc(2.0 * half, 2.0 * h, -h, *HINGE))
    body = body.union(disc(2.0 * PIVOT, 2.0 * H + 2.0 * SOCKET - 4.0 * play - 2.0, -H - SOCKET + 2.0 * play + 1.0, *HINGE))
    return stand(body.union(disc(0.4 * post, 0.8 * post, 0.0, -a + 0.5 * rail, y + half + 0.1 * post)))


REACH = X + 0.14 * post + play                # inner face of the handle's ends
PIN_Z = H + 0.56 * top_high


SPAN = REACH + bar / 2.0                      # half the handle's width
TALL = 0.44 * top_high + 0.3 * wide           # its height over the screws
ARM = TALL * (0.62 + 0.3 * min(1.0, (SPAN - bar / 2.0 - X + 0.1 * post) / (0.2 * SPAN))) - 0.7 * bar     # the part that comes down on the top first
FOLD = math.degrees(math.acos((0.44 * top_high + 0.5) / math.hypot(ARM, bar / 2.0)) - math.atan2(bar / 2.0, ARM))     # and how far it folds


def handle():
    """Upright. It folds back on its two screws until it lies on the top."""
    a, tall = SPAN, TALL
    line = [(a, 0.0), (a, 0.62 * tall), (0.8 * a, 0.92 * tall), (0.5 * a, tall)]
    line = line + [(-x, y) for x, y in reversed(line)]
    body = None
    for p, q in zip(line, line[1:]):
        piece = capsule(p, q, bar, bar, -bar / 2.0)
        body = piece if body is None else body.union(piece)
    body = body.rotate((0, 0, 0), (1, 0, 0), 90.0)
    for s in (-1.0, 1.0):
        body = body.union(cq.Workplane("YZ").circle(0.8 * bar).extrude(bar).translate((REACH if s > 0 else -REACH - bar, 0, 0)))
    body = body.cut(cq.Workplane("YZ").circle(0.25 * bar + play).extrude(2.0 * REACH + 4.0 * bar).translate((-REACH - 2.0 * bar, 0, 0)))
    return stand(body.translate((0, MIDDLE, PIN_Z)))


def handle_screw():
    """Drawn on the right."""
    body = cq.Workplane("YZ").circle(0.25 * bar).extrude(REACH + bar + play - (X - 0.5 * post)).translate((X - 0.5 * post, 0, 0))
    head = cq.Workplane("YZ").circle(0.7 * bar).extrude(0.4 * bar).translate((REACH + bar + play, 0, 0))
    slot = slab((REACH + bar + play + 0.2 * bar, REACH + 2.0 * bar), (-0.1 * bar, 0.1 * bar), (-bar, bar))
    return stand(body.union(head).cut(slot).translate((0, MIDDLE, PIN_Z)))


MAKERS = {"base": base, "top_frame": top_frame, "corner_post": corner_post, "front_glass": front_glass, "side_glass": side_glass, "top_glass": top_glass, "rear_door": rear_door, "handle": handle, "handle_screw": handle_screw}
result = MAKERS.get(target_part, base)()
