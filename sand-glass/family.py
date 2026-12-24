"""
Sand glass — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Two glass bulbs neck to neck with a pierced plate between them, held in a frame of two boards and
turned posts. The hole is worked out from the minutes, the size of the grains and the size of the
bulbs, and the sand is drawn at any moment of its fall.

Parts:
  - bulb: two alike, open at the neck
  - neck_plate: pierced; the sand falls through it
  - neck_ring: two halves that clamp the necks
  - end_board: two alike, with a seat for the bulb and holes for the posts
  - post: turned, with a pin at each end
  - sand_above: what is left
  - sand_below: what has fallen

Model frame: millimetres, +y up and +z toward the viewer, the neck plate at the origin. The upper
bulb, the upper board and one post are drawn; the lower ones are the same turned upside down

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write sand-glass`.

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


target_part = str(PARAM(lambda: target_part, "bulb"))
minutes = float(PARAM(lambda: minutes, 3))
hole = float(PARAM(lambda: hole, 1.7))
grain = float(PARAM(lambda: grain, 0.35))
passed = float(PARAM(lambda: passed, 0.4))
bulb_dia = float(PARAM(lambda: bulb_dia, 44))
glass = float(PARAM(lambda: glass, 1.6))
posts = int(PARAM(lambda: posts, 4))
post_dia = float(PARAM(lambda: post_dia, 9))
board = float(PARAM(lambda: board, 9))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels

# Everything is built standing, with z up and the front toward -y, and turned at the end.
B = bulb_dia
R = B / 2.0
NECK = 0.12 * B                               # inner radius of the neck
SHEET = 0.8                                   # half the neck plate's thickness
FLANGE = NECK + 3.2 * glass                   # radius of the bulb's flange
RIM = 1.2 * glass                             # its thickness
START = SHEET + max(0.07 * B, 2.6 * glass + 2.0 * play)     # above here the bulb widens, clear of the ring
WIDEST = SHEET + 0.55 * B
CLOSE = SHEET + 0.86 * B
END = SHEET + B                               # inner face of the flat end
FACE = END + glass                            # outer face, on the board
FLOW = 0.58 * math.sqrt(9810.0) * (hole - 1.4 * grain) ** 2.5     # mm3 of sand in a second
SAND = FLOW * 60.0 * minutes                  # and in all
HEAP = 0.6                                    # slope at which sand comes to rest
CIRCLE = R + glass + 0.75 * post_dia          # where the posts stand


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def inner(z):
    """Inner radius of a bulb at a height over the neck plate."""
    if z <= START:
        return NECK
    if z <= WIDEST:
        return NECK + (R - NECK) * math.sin(math.radians(90.0 * (z - START) / (WIDEST - START)))
    if z <= CLOSE:
        return R - 0.03 * B * ((z - WIDEST) / (CLOSE - WIDEST)) ** 2
    u = min(1.0, (z - CLOSE) / (END - CLOSE))
    return 0.47 * B - 0.14 * B * (1.0 - math.sqrt(max(0.0, 1.0 - u * u)))


LEVELS = [SHEET, START] + [START + (WIDEST - START) * k / 12.0 for k in range(1, 13)] + [WIDEST + (CLOSE - WIDEST) * k / 6.0 for k in range(1, 7)] + [CLOSE + (END - CLOSE) * math.sin(math.radians(15.0 * k)) for k in range(1, 7)]


def volume(outline):
    """Of a solid of revolution, from its outline [(r, z)]."""
    total = 0.0
    for (r0, z0), (r1, z1) in zip(outline, outline[1:] + outline[:1]):
        total += (z1 - z0) * (r0 * r0 + r0 * r1 + r1 * r1)
    return abs(total) * math.pi / 3.0


def lying(height, below):
    """Outline of the sand whose surface meets the axis at `height` over its lowest point.

    Below, the sand lies on the flat end in a heap; above, it fills the neck and its surface dips.
    A height under 0 leaves a ring of sand round the hole."""
    slope = HEAP if below else -HEAP
    line = [(inner(END - z) if below else inner(z), z) for z in ([0.0] + [END - z for z in reversed(LEVELS[:-1])] if below else LEVELS)]
    low = line[0][1]
    top = low + height
    out = [(0.0, low)] if height > 0.0 else [(height / slope, low)]
    if top - slope * line[0][0] <= low:                   # a heap that does not reach the wall
        return out + [(height / slope, low), (0.4, top - 0.4 * slope), (0.0, top - 0.4 * slope)]
    for (r0, z0), (r1, z1) in zip(line, line[1:]):
        out.append((r0, z0))
        a, b = top - slope * r0 - z0, top - slope * r1 - z1
        if b <= 0.0:
            t = a / (a - b)
            if t > 0.001:
                out.append((r0 + t * (r1 - r0), z0 + t * (z1 - z0)))
            break
    return out + [(0.4, top - 0.4 * slope), (0.0, top - 0.4 * slope)] if height > 0.0 else out


def pile(amount, below):
    low, high = 0.05 if below else -0.95 * HEAP * NECK, END
    for _ in range(40):
        middle = (low + high) / 2.0
        if volume(lying(middle, below)) < amount:
            low = middle
        else:
            high = middle
    return lying(low, below)


def bulb():
    """The upper one."""
    g = glass
    inside = [(inner(z), z) for z in LEVELS]
    outside = [(NECK + g, SHEET + RIM), (NECK + g, START)]
    for z in LEVELS[2:-6]:
        outside.append((inner(z) + g, z))
    out = 0.47 * B + g
    outside += [(out - (0.14 * B) * (1.0 - math.cos(math.radians(15.0 * k))), CLOSE + (FACE - CLOSE) * math.sin(math.radians(15.0 * k))) for k in range(1, 7)]
    return stand(turned([(NECK, SHEET), (FLANGE, SHEET), (FLANGE, SHEET + RIM)] + outside + [(0.0, FACE), (0.0, END)] + inside[::-1][:-1]))


def neck_plate():
    """Countersunk from both sides, so that no grain rests on it."""
    a = hole / 2.0
    return stand(turned([(a, -0.15), (a + 1.6 * (SHEET - 0.15), -SHEET), (FLANGE, -SHEET), (FLANGE, SHEET), (a + 1.6 * (SHEET - 0.15), SHEET), (a, 0.15)]))


def neck_ring():
    """The half that is in front."""
    r, h, w = FLANGE + play, SHEET + RIM + play, 1.2 * glass
    out = r + 1.6 * glass
    body = turned([(r, -h), (NECK + glass + play, -h), (NECK + glass + play, -h - w), (out - 0.5 * w, -h - w), (out, -h), (out, h), (out - 0.5 * w, h + w), (NECK + glass + play, h + w), (NECK + glass + play, h), (r, h)])
    return stand(body.cut(cq.Workplane("XY").box(4.0 * B, 4.0 * B, 4.0 * B, centered=(True, False, True)).translate((0, -play / 2.0, 0))))


SEAT = 0.35 * board                           # how deep a bulb sits in its board


def end_board():
    """The upper one."""
    low, r = FACE - SEAT, CIRCLE + 0.9 * post_dia
    body = turned([(0.0, low), (r - 0.12 * board, low), (r, low + 0.2 * board), (r, low + 0.62 * board), (r - 0.3 * board, low + board), (0.0, low + board)])
    body = body.cut(disc(2.0 * (0.47 * B + glass + 2.0 * play), SEAT + 1.0, FACE - SEAT - 1.0))
    for k in range(posts):
        x, y = polar(CIRCLE, 90.0 + 180.0 / posts + 360.0 * k / posts)
        body = body.cut(disc(0.5 * post_dia + play, 0.6 * board + 1.0, low - 1.0, x, y))
    return stand(body)


def post():
    """The first one, counted from the back."""
    a, h, pin = post_dia / 2.0, FACE - SEAT, 0.55 * board
    half = [(a, h), (a, h - 0.6 * a), (0.7 * a, h - 1.0 * a), (0.7 * a, h - 1.4 * a), (a, h - 1.9 * a), (0.75 * a, h - 2.8 * a), (0.6 * a, 0.45 * h), (0.75 * a, 0.12 * h), (a, 0.05 * h)]
    shape = [(0.0, h + pin), (0.25 * post_dia, h + pin), (0.25 * post_dia, h)] + half
    x, y = polar(CIRCLE, 90.0 + 180.0 / posts)
    return stand(turned(shape + [(r, -z) for r, z in reversed(shape)]).translate((x, y, 0)))


def sand_above():
    return stand(turned(pile((1.0 - passed) * SAND, False)))


def sand_below():
    """Its lowest point lies on the lower bulb's end."""
    return stand(turned([(r, z - END) for r, z in pile(passed * SAND, True)]))


MAKERS = {"bulb": bulb, "neck_plate": neck_plate, "neck_ring": neck_ring, "end_board": end_board, "post": post, "sand_above": sand_above, "sand_below": sand_below}
result = MAKERS.get(target_part, bulb)()
