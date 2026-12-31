"""
Round clock case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A round case for the clocks everyone knows: on two legs with a pair of bells it is an alarm clock,
on a wall it is the kitchen or the school clock, and two back to back on a bracket make the clock
over a station platform.

Parts:
  - drum: open in front, with holes behind for the keys
  - bezel: snaps on over the glass
  - glass: flat, held by the bezel
  - leg: two, screwed in below
  - bell: two, each on its post
  - bell_post: screwed into the drum
  - carry_handle: joins the tops of the two posts
  - wall_arm: takes two drums back to back

Model frame: millimetres, +y up and +z toward the viewer, the middle of the dial at the origin
with its back on the plane z = 0

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write drum-clock-case`.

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


target_part = str(PARAM(lambda: target_part, "drum"))
dial_dia = float(PARAM(lambda: dial_dia, 120))
front = float(PARAM(lambda: front, 14))
deep = float(PARAM(lambda: deep, 46))
wall = float(PARAM(lambda: wall, 2.4))
glass_thick = float(PARAM(lambda: glass_thick, 2))
keys = int(PARAM(lambda: keys, 4))
key_dia = float(PARAM(lambda: key_dia, 9))
leg_long = float(PARAM(lambda: leg_long, 26))
bell_dia = float(PARAM(lambda: bell_dia, 52))
stud_dia = float(PARAM(lambda: stud_dia, 6))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_teeth clock_wheels clock_bars clock_cases

IN = dial_dia / 2.0 + play                    # inside the drum, round the dial
LEDGE = 0.95 * dial_dia / 2.0                 # the dial rests on a ring of this bore
OUT = IN + wall                               # outside of the drum
RIM = front                                   # its front edge, where the glass lies
BACK = -deep
SNAP = 0.35 * wall
SCREW = 0.8 * stud_dia                        # of legs and posts, inside the drum
SLOPE = 32.0                                  # legs and bells stand this far from the upright
SEAT = -0.5 * deep                            # their plane


def toward(body, degrees):
    """From an axis along z, standing on z = 0, to one pointing outward from the drum's edge at `degrees` from +y, clockwise."""
    return body.translate((0, 0, OUT)).rotate((0, 0, 0), (1, 0, 0), -90.0).rotate((0, 0, 0), (0, 0, 1), -degrees).translate((0, 0, SEAT))


def drum():
    body = turned([(0.0, BACK - wall), (OUT - 0.6 * wall, BACK - wall), (OUT, BACK - 0.4 * wall), (OUT, RIM - 3.4 * SNAP), (OUT + SNAP, RIM - 2.4 * SNAP), (OUT + SNAP, RIM - 2.0 * SNAP), (OUT, RIM - SNAP), (OUT, RIM), (IN, RIM), (IN, 0.0),
                   (LEDGE, 0.0), (LEDGE, -wall), (IN, -2.0 * wall), (IN, BACK), (0.0, BACK)])
    for k in range(keys):
        body = drill(body, key_dia, *polar(0.24 * dial_dia, 45.0 + 360.0 * k / keys))
    hang = capsule((0.0, 0.37 * dial_dia), (0.0, 0.43 * dial_dia), 0.03 * dial_dia, wall + 2.0, BACK - wall - 1.0).union(disc(0.06 * dial_dia, wall + 2.0, BACK - wall - 1.0, 0.0, 0.37 * dial_dia))
    body = body.cut(hang)
    for at in (-SLOPE, SLOPE, 180.0 - SLOPE, 180.0 + SLOPE):
        body = body.cut(toward(disc(SCREW + play, 4.0 * wall, -3.0 * wall), at))
    slot = capsule((-0.12 * dial_dia, 0.0), (0.12 * dial_dia, 0.0), 0.1 * dial_dia if 0.1 * dial_dia < 0.4 * deep else 0.4 * deep, 4.0 * wall, -3.0 * wall)
    return body.cut(toward(slot, 0.0))


def glass():
    return disc(2.0 * OUT - 0.2, glass_thick, RIM)


def bezel():
    """Its lip goes over the ridge; the glass is held between its front and the drum's edge."""
    top, a = RIM + glass_thick + 0.1, OUT + play
    skin = max(1.2, 0.7 * wall)
    low = RIM - 4.4 * SNAP
    return turned([(a + 0.4 * SNAP, low), (a + SNAP + skin, low), (a + SNAP + skin, top), (a + skin - 0.6 * wall, top + skin), (IN - 0.4 * wall, top + 0.6 * skin), (IN - 0.4 * wall, top), (a, top), (a, RIM - 0.9 * SNAP),
                   (a + SNAP, RIM - 1.9 * SNAP), (a + SNAP, RIM - 2.6 * SNAP), (a + 0.4 * SNAP, RIM - 3.6 * SNAP)])


def leg():
    """Drawn below on the right, tapering to a round foot."""
    s, n = stud_dia, leg_long
    shape = [(0.0, -2.4 * wall), (SCREW / 2.0, -2.4 * wall), (SCREW / 2.0, 0.3), (0.9 * s, 0.3), (0.9 * s, 0.3 + 0.12 * n), (0.45 * s, 0.45 * n), (0.4 * s, 0.8 * n), (0.7 * s, 0.88 * n), (0.7 * s, 0.96 * n), (0.5 * s, n), (0.0, n)]
    return toward(turned(shape), 180.0 - SLOPE)


UNDER = 0.36 * bell_dia                       # how far the bell's edge hangs below its crown
CROWN = UNDER + 0.05 * dial_dia + 2.0         # the bell's crown stands this far from the drum


def bell_post():
    """Drawn above on the right, under its bell."""
    s = stud_dia
    shape = [(0.0, -2.4 * wall), (SCREW / 2.0, -2.4 * wall), (SCREW / 2.0, 0.3), (0.8 * s, 0.3), (0.8 * s, 0.3 + 0.4 * s), (0.5 * s, 0.3 + 0.6 * s), (0.5 * s, CROWN - 0.1), (0.3 * s, CROWN - 0.1), (0.3 * s, CROWN + 2.2 * s), (0.0, CROWN + 2.2 * s)]
    return toward(turned(shape), SLOPE)


def bell():
    r, thick = bell_dia / 2.0, max(1.2, 0.03 * bell_dia)
    arc = [(r * math.sin(math.radians(a)), UNDER * math.cos(math.radians(a))) for a in range(0, 91, 9)]
    deep_ = [((r - thick) * math.sin(math.radians(a)), (UNDER - thick) * math.cos(math.radians(a))) for a in range(0, 91, 9)]
    hole = 0.3 * stud_dia + play
    shape = [(hole, UNDER)] + [p for p in arc if p[0] > hole + 0.5] + [p for p in reversed(deep_) if p[0] > hole + 0.5] + [(hole, UNDER - thick)]
    return toward(turned(shape).translate((0, 0, CROWN - UNDER + thick)), SLOPE)


def carry_handle():
    """A bow between the two posts, with an eye at each end over the bell."""
    reach = OUT + CROWN + thick_of_bell() + 0.2
    a = math.radians(SLOPE)
    end = (reach * math.sin(a), reach * math.cos(a))
    way = [end, (0.88 * end[0], end[1] + 0.2 * bell_dia), (0.55 * end[0], end[1] + 0.34 * bell_dia)]
    way = way + [(-x, y) for x, y in reversed(way)]
    bar, high = 0.9 * stud_dia, stud_dia
    body = None
    for p, q in zip(way[1:], way[2:-1]):
        piece = capsule(p, q, bar, high, SEAT - high / 2.0)
        body = piece if body is None else body.union(piece)
    for s in (-1.0, 1.0):
        eye = disc(1.8 * stud_dia, stud_dia).cut(disc(0.6 * stud_dia + 2.0 * play, 4.0 * stud_dia, -stud_dia)).translate((0, 0, reach - OUT))
        post = capsule((s * 0.88 * end[0], end[1] + 0.2 * bell_dia), (s * (end[0] + 0.9 * stud_dia * math.cos(a) + 0.35 * stud_dia * math.sin(a)), end[1] - 0.9 * stud_dia * math.sin(a) + 0.35 * stud_dia * math.cos(a)), 0.6 * bar, high, SEAT - high / 2.0)
        keep = disc(0.6 * stud_dia + 2.0 * play, 4.0 * stud_dia, reach - OUT - stud_dia)
        body = body.union(post.cut(toward(keep, s * SLOPE))).union(toward(eye, s * SLOPE))
    return body


def thick_of_bell():
    return max(1.2, 0.03 * bell_dia)


def wall_arm():
    """Two rings side by side behind the drums, joined by a block, and an arm to the wall on the left."""
    r, ring = 0.45 * dial_dia, max(4.0, 0.05 * dial_dia)
    gap_, thick = 0.12 * dial_dia, max(3.0, wall)
    z = BACK - wall - 0.1
    body = tube(2.0 * r, 2.0 * r - 2.0 * ring, thick, z - thick).union(tube(2.0 * r, 2.0 * r - 2.0 * ring, thick, z - 2.0 * thick - gap_))
    long = OUT + 0.4 * dial_dia
    mid = z - thick - gap_ / 2.0
    beam = slab((-long, -r + ring), (-0.08 * dial_dia, 0.08 * dial_dia), (mid - gap_ / 2.0 - thick, mid + gap_ / 2.0 + thick))
    hollow = slab((-long + 2.0 * thick, -r - 1.0), (-0.08 * dial_dia + thick, 0.08 * dial_dia - thick), (mid - gap_, mid + gap_))
    plate = slab((-long - thick, -long + 0.5), (-0.2 * dial_dia, 0.2 * dial_dia), (mid - 0.14 * dial_dia, mid + 0.14 * dial_dia))
    for y in (-0.14 * dial_dia, 0.14 * dial_dia):
        plate = plate.cut(cq.Workplane("YZ").circle(0.5 * stud_dia).extrude(thick + 2.0).translate((-long - thick - 1.0, y, mid)))
    return body.union(beam.cut(hollow)).union(plate)


MAKERS = {"drum": drum, "bezel": bezel, "glass": glass, "leg": leg, "bell": bell, "bell_post": bell_post, "carry_handle": carry_handle, "wall_arm": wall_arm}
result = MAKERS.get(target_part, drum)()
