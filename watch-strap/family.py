"""
Watch strap — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What holds a watch on the wrist: the two halves of a strap with their loop, the buckle with its
tongue, and the link and pin of a metal bracelet. Both kinds hang on the spring bars of the case.

Parts:
  - strap_long: with the holes and the tip
  - strap_short: carries the buckle
  - strap_loop: keeps the tip down
  - tang_buckle: a frame that turns on its bar
  - buckle_tongue: goes through a hole and rests on the frame
  - buckle_bar: through frame, tongue and strap
  - bracelet_link: each takes the next one's cheeks beside its middle
  - link_pin: joins two links

Model frame: millimetres, +z away from the wrist, each strap half and link with the bar at the
case along x through the origin, running toward +y. Buckle, tongue and bar have the buckle's own
bar on the x axis, the frame toward +y.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write watch-strap`.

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


target_part = str(PARAM(lambda: target_part, "strap_long"))
strap_width = float(PARAM(lambda: strap_width, 86))
tail_width = float(PARAM(lambda: tail_width, 72))
thickness = float(PARAM(lambda: thickness, 5))
long_half = float(PARAM(lambda: long_half, 300))
short_half = float(PARAM(lambda: short_half, 170))
holes = int(PARAM(lambda: holes, 7))
hole_step = float(PARAM(lambda: hole_step, 18))
bar_dia = float(PARAM(lambda: bar_dia, 6))
frame = float(PARAM(lambda: frame, 7))
link_long = float(PARAM(lambda: link_long, 34))
link_thick = float(PARAM(lambda: link_thick, 11))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_wheels clock_bars clock_cases

HOLE = bar_dia + 2.0 * play
EYE = max(HOLE + 3.2, thickness)              # thickness of the loops round the bars
W, N = strap_width / 2.0, tail_width / 2.0
NOTCH = 1.1 * bar_dia + 2.0 * play            # width of the slot for the tongue


def rod(diameter, half, y=0.0, z=0.0):
    """A bar along x, from -half to half."""
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(2.0 * half).translate((-half, y, z))


def ribbon(length, tip):
    """The strap's flat part: it narrows until 0.6 of its length and may end in a point."""
    knee = 0.6 * length
    end = [(N, length - 0.7 * N), (0.72 * N, length - 0.28 * N), (0.36 * N, length - 0.06 * N), (0.12 * N, length)] if tip else [(N, length)]
    right = [(W, 0.0), (W, 0.8 * EYE), (N, knee)] + end
    return flat(right + [(-x, y) for x, y in reversed(right)], thickness, -thickness / 2.0)


def strap_long():
    body = ribbon(long_half, True).union(rod(EYE, W)).cut(rod(HOLE, W + 1.0))
    last = long_half - 0.7 * N - 0.6 * hole_step
    for k in range(holes):
        body = body.cut(disc(bar_dia, thickness + 2.0, -thickness / 2.0 - 1.0, 0.0, last - k * hole_step))
    return body


def strap_short():
    body = ribbon(short_half, False).union(rod(EYE, W)).union(rod(EYE, N, short_half))
    body = body.cut(rod(HOLE, W + 1.0)).cut(rod(HOLE, W + 1.0, short_half))
    return body.cut(slab((-NOTCH / 2.0, NOTCH / 2.0), (short_half - 1.6 * EYE, short_half + EYE), (-EYE, EYE)))


def strap_loop():
    """A flat tube; the strap and its tip pass through it one on the other."""
    room, high = N + 1.5, 2.0 * thickness + 1.6
    skin = max(1.6, 0.4 * thickness)
    return slab((-room - skin, room + skin), (-0.16 * tail_width, 0.0), (-skin, high + skin)).cut(slab((-room, room), (-tail_width, 1.0), (0.0, high)))


CHEEK = N + play + 0.4                        # inner face of the frame's sides
FAR = 0.62 * tail_width                       # how far the frame reaches


def tang_buckle():
    z = 0.5 * frame
    body = slab((-CHEEK - frame, CHEEK + frame), (0.0, FAR + frame), (-z, z)).cut(slab((-CHEEK, CHEEK), (-1.0, FAR), (-z - 1.0, z + 1.0)))
    for s in (-1.0, 1.0):
        x = CHEEK if s > 0 else -CHEEK - frame
        body = body.union(cq.Workplane("YZ").circle(z).extrude(frame).translate((x, 0, 0)))
    return body.cut(rod(0.5 * bar_dia + 2.0 * play, CHEEK + 0.6 * frame))


def buckle_bar():
    """Thinner at its ends, which snap into the frame's cheeks."""
    return rod(bar_dia, CHEEK - 0.3).union(rod(0.5 * bar_dia, CHEEK + 0.5 * frame))


def buckle_tongue():
    """It lies on the far side of the frame, bent up by the frame's half thickness."""
    wide, thick = 0.55 * bar_dia, 0.4 * bar_dia
    rest = 0.5 * frame + 0.1
    side = [(0.0, 0.5 * HOLE + 0.2), (FAR - 2.0, rest), (FAR + 0.9 * frame, rest), (FAR + 0.9 * frame, rest + 0.6 * thick), (FAR - 2.0, rest + thick), (0.0, 0.5 * EYE)]
    blade = cq.Workplane("YZ").polyline(side).close().extrude(2.0 * wide * 0.9).translate((-0.9 * wide, 0, 0))
    return blade.union(rod(EYE, 0.5 * NOTCH - play)).cut(rod(HOLE, NOTCH))


TURN = link_thick / 2.0
GAP = 1.6 * play
TAB = strap_width / 6.0                       # half the width of a link's middle


def bar_side(first, last, half_from, half_to):
    """A flat bar with round ends seen from the side, lying between two distances from the middle."""
    body = cq.Workplane("YZ").circle(TURN).extrude(half_to - half_from).translate((half_from, first, 0))
    body = body.union(cq.Workplane("YZ").circle(TURN).extrude(half_to - half_from).translate((half_from, last, 0)))
    return body.union(slab((half_from, half_to), (first, last), (-TURN, TURN)))


def bracelet_link():
    low, high = 2.0 * TURN + GAP, link_long - 2.0 * TURN - GAP      # here all three bars are one
    body = bar_side(low + 0.8 * TURN, link_long, -TAB, TAB)
    for side in ((TAB + GAP / 2.0, W), (-W, -TAB - GAP / 2.0)):
        body = body.union(bar_side(0.0, high - 0.8 * TURN, *side))
    wide = TAB + 0.4 * (W - TAB)
    middle = slab((-wide, wide), (TURN + GAP + 0.1 * TURN, link_long - TURN - GAP - 0.1 * TURN), (-0.8 * TURN, 0.8 * TURN))
    body = body.union(middle)
    return body.cut(rod(HOLE, W + 1.0)).cut(rod(HOLE, W + 1.0, link_long))


def link_pin():
    return rod(bar_dia, W - 0.5)


MAKERS = {"strap_long": strap_long, "strap_short": strap_short, "strap_loop": strap_loop, "tang_buckle": tang_buckle, "buckle_tongue": buckle_tongue, "buckle_bar": buckle_bar, "bracelet_link": bracelet_link, "link_pin": link_pin}
result = MAKERS.get(target_part, strap_long)()
