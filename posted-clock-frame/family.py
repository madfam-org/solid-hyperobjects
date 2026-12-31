"""
Posted clock frame — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The open frame of the oldest clocks: four corner posts between two plates, with upright bars in
the middle that carry the wheels. With turned posts, a bell on top and pierced frets it is a
lantern clock; with plain posts, a church clock.

Parts:
  - corner_post: turned or plain, with a pin at each end
  - end_plate: two alike, above and below, slotted for the bars
  - upright_bar: three alike: front, middle and back, with the wheels' holes
  - bar_wedge: holds a bar's upper end
  - foot: four, under the lower plate
  - finial: four, over the upper plate
  - bell_arch: two crossed, from finial to finial
  - fret: pierced, between two finials
  - side_door: turns on two pins between the plates

Model frame: millimetres, +y up and +z toward the viewer, the middle of the frame at the origin,
the wheels' arbors along z

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write posted-clock-frame`.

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


target_part = str(PARAM(lambda: target_part, "corner_post"))
wide = float(PARAM(lambda: wide, 110))
deep = float(PARAM(lambda: deep, 110))
high = float(PARAM(lambda: high, 130))
turned_posts = int(PARAM(lambda: turned_posts, 1))
post_dia = float(PARAM(lambda: post_dia, 14))
foot_high = float(PARAM(lambda: foot_high, 18))
finial_high = float(PARAM(lambda: finial_high, 34))
plate = float(PARAM(lambda: plate, 5))
bar = float(PARAM(lambda: bar, 14))
pivots = int(PARAM(lambda: pivots, 3))
pivot_dia = float(PARAM(lambda: pivot_dia, 3))
spread = float(PARAM(lambda: spread, 40))
bell_high = float(PARAM(lambda: bell_high, 62))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_teeth clock_wheels clock_bars clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
X, Y, H = wide / 2.0, deep / 2.0, high / 2.0
R = post_dia / 2.0
PIN = 0.5 * R                                 # radius of the posts' pins
TOP = H + plate                               # upper face of the upper plate
THICK = 0.8 * plate                           # of the bars
BARS = (-0.36 * deep, 0.0, 0.36 * deep)       # where they stand, front to back
NECK = 0.6 * bar                              # width of a bar's upper tenon
LENGTH = 0.5 * finial_high                    # how far the posts' pins stand out on top
DROP = 0.6 * foot_high                        # and below


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def corner_post():
    """Drawn at the front on the left."""
    if turned_posts:
        half = [(R, H), (R, H - 0.35 * R), (0.75 * R, H - 0.5 * R), (0.75 * R, H - 0.9 * R), (R, H - 1.1 * R), (R, H - 1.4 * R), (0.7 * R, H - 1.9 * R), (0.62 * R, 0.5 * H)]
        shape = half + [(0.7 * R, 0.08 * H), (0.7 * R, -0.08 * H)] + [(r, -z) for r, z in reversed(half)]
    else:
        shape = [(R, H), (R, -H)]
    body = turned([(0.0, TOP + LENGTH), (PIN, TOP + LENGTH), (PIN, H)] + shape + [(PIN, -H), (PIN, -TOP - DROP), (0.0, -TOP - DROP)])
    return stand(body.translate((-X, -Y, 0)))


def end_plate():
    """Drawn above; the lower one is the same, moved down."""
    body = slab((-X - 0.9 * R, X + 0.9 * R), (-Y - 0.9 * R, Y + 0.9 * R), (H, TOP))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            body = drill(body.union(disc(3.0 * R, plate, H, sx * X, sy * Y)), 2.0 * PIN + play, sx * X, sy * Y)
        body = drill(body, 0.5 * plate + play, sx * (X - 0.2 * plate), Y - 1.9 * R)
    for y in BARS:
        body = body.cut(slab((-NECK / 2.0 - play, NECK / 2.0 + play), (y - THICK / 2.0 - play, y + THICK / 2.0 + play), (H - 1.0, TOP + 1.0)))
    for y in (BARS[0] / 2.0, BARS[2] / 2.0):           # openings for ropes and hammer
        for x in (-0.5 * X, 0.5 * X):
            body = body.cut(slab((x - 0.2 * X, x + 0.2 * X), (y - 0.1 * deep, y + 0.1 * deep), (H - 1.0, TOP + 1.0)))
    return stand(body)


WEDGE = 0.35 * bar                            # height of a wedge at its thick end


def upright_bar():
    """The middle one. Its shoulders stand on the lower plate; the upper tenon takes the wedge."""
    a, b = bar / 2.0, NECK / 2.0
    body = slab((-a, a), (-THICK / 2.0, THICK / 2.0), (-H, H - play)).union(slab((-b, b), (-THICK / 2.0, THICK / 2.0), (-TOP, TOP + 1.8 * WEDGE)))
    for k in range(pivots):
        z = (k - (pivots - 1) / 2.0) * spread
        body = body.cut(cq.Workplane("XZ").circle(pivot_dia / 2.0).extrude(THICK + 2.0).translate((0, THICK / 2.0 + 1.0, z)))
    return stand(body.cut(slab((-0.25 * NECK, 0.25 * NECK), (-THICK, THICK), (TOP - play, TOP + WEDGE))))


def bar_wedge():
    """Drawn in the middle bar, driven in from the front."""
    a, long = 0.25 * NECK - play, 1.6 * THICK
    side = [(-long, TOP + 0.05), (long, TOP + 0.05), (long, TOP + 0.7 * WEDGE), (-long, TOP + 0.94 * WEDGE)]
    return stand(cq.Workplane("YZ").polyline(side).close().extrude(2.0 * a).translate((-a, 0, 0)))


def foot():
    """Drawn at the front on the left."""
    f, bore = foot_high, PIN + 0.5 * play
    shape = [(0.0, 0.0), (0.7 * R, 0.0), (1.2 * R, 0.2 * f), (1.25 * R, 0.45 * f), (0.95 * R, 0.72 * f), (0.8 * R, 0.8 * f), (1.1 * R, 0.88 * f), (1.1 * R, f), (bore, f), (bore, f - DROP - 1.0), (0.0, f - DROP - 1.0)]
    return stand(turned(shape).translate((-X, -Y, -TOP - f)))


def finial():
    """Drawn at the front on the left. The arch rests on its tip."""
    f, bore = finial_high, PIN + 0.5 * play
    shape = [(bore, 0.0), (1.1 * R, 0.0), (1.1 * R, 0.1 * f), (0.8 * R, 0.16 * f), (1.2 * R, 0.36 * f), (1.2 * R, 0.5 * f), (0.6 * R, 0.68 * f), (0.6 * R, 0.76 * f), (0.7 * R, 0.8 * f), (0.7 * R, 0.86 * f), (0.3 * R, 0.9 * f), (0.3 * R, f),
             (0.0, f), (0.0, LENGTH + 0.6), (bore, LENGTH + 0.6)]
    return stand(turned(shape).translate((-X, -Y, TOP)))


TIP = TOP + 0.9 * finial_high                 # where the arches rest
WASHER = 0.35 * plate + 0.6 * R * bell_high / math.hypot(X, Y) * 0.14 + 0.1      # under the feet of the upper one


def bell_arch():
    """From the front left finial to the back right one. The second one crosses it on washers."""
    span, thick, wide_ = math.hypot(X, Y), 0.35 * plate, 0.9 * R
    way = [polar(1.0, 180.0 - 15.0 * k) for k in range(13)]
    outer = [(span * x, bell_high * y) for x, y in way]
    inner = [((span - thick) * x, (bell_high - thick) * y) for x, y in way]
    body = cq.Workplane("XZ").polyline(outer + inner[::-1]).close().extrude(wide_).translate((0, wide_ / 2.0, 0))
    for s in (-1.0, 1.0):
        body = body.union(disc(1.5 * R, thick, 0.0, s * span, 0.0))
        body = body.cut(disc(0.6 * R + 2.0 * play, thick + 40.0, -20.0, s * span, 0.0).intersect(slab((-2.0 * span, 2.0 * span), (-R, R), (-1.0, thick + 0.5 * R))))
    body = body.cut(disc(max(1.5, 0.35 * R), 4.0 * thick, bell_high - 3.0 * thick))
    return stand(body.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(Y, X))).translate((0, 0, TIP)))


def fret():
    """Drawn at the front: a crest that rises in the middle, with a leaf cut through on each side."""
    a, low, tall = X - 1.5 * R, TOP + 0.1, 0.8 * finial_high + 0.35 * bell_high
    edge = [(-a, low), (a, low), (a, low + 0.3 * tall), (0.8 * a, low + 0.42 * tall), (0.55 * a, low + 0.4 * tall), (0.4 * a, low + 0.62 * tall), (0.18 * a, low + 0.78 * tall), (0.0, low + tall)]
    edge = edge + [(-x, z) for x, z in reversed(edge[2:-1])]
    thick = 0.5 * plate
    y = -Y - 0.2 * R
    body = cq.Workplane("XZ").polyline(edge).close().extrude(thick).translate((0, y, 0))
    def leaf(points):
        return cq.Workplane("XZ").polyline(points).close().extrude(thick + 2.0).translate((0, y + 1.0, 0))
    for s in (-1.0, 1.0):
        body = body.cut(leaf([(s * 0.12 * a, low + 0.16 * tall), (s * 0.42 * a, low + 0.13 * tall), (s * 0.72 * a, low + 0.24 * tall), (s * 0.42 * a, low + 0.3 * tall)]))
    return stand(body.cut(leaf([(0.0, low + 0.34 * tall), (0.12 * a, low + 0.5 * tall), (0.0, low + 0.72 * tall), (-0.12 * a, low + 0.5 * tall)])))


def side_door():
    """Drawn on the left: a sheet with a pin above and below at its back edge."""
    thick, pin = 0.4 * plate, 0.25 * plate
    x, back = -X + 0.2 * plate, Y - 1.9 * R
    body = slab((x - thick / 2.0, x + thick / 2.0), (-Y + 1.3 * R, back), (-H + 2.0 * play, H - 2.0 * play)).union(disc(max(thick, 3.0 * pin), 2.0 * H - 4.0 * play, -H + 2.0 * play, x, back))
    body = body.union(disc(2.0 * pin, 2.0 * TOP - 0.6 * plate, -TOP + 0.3 * plate, x, back))
    return stand(body.union(cq.Workplane("YZ").circle(0.35 * R).extrude(0.7 * R).translate((x - thick / 2.0 - 0.6 * R, -Y + 2.0 * R, 0))))


MAKERS = {"corner_post": corner_post, "end_plate": end_plate, "upright_bar": upright_bar, "bar_wedge": bar_wedge, "foot": foot, "finial": finial, "bell_arch": bell_arch, "fret": fret, "side_door": side_door}
result = MAKERS.get(target_part, corner_post)()
