"""
Fusee and Chain — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The oldest way to even out a spring. A wound spring pulls hard and a spent one pulls weakly, so
the chain pulls first on the thin end of a cone and last on its wide end: what the spring loses,
the longer arm gives back. The groove follows the curve that keeps the turning force the same for
a spring whose pull grows evenly with each turn. The chain is made of three small plates, like a
bicycle chain with no rollers.

Parts:
  - fusee: the cone with its groove, its arbor and the winding square
  - chain_barrel: a plain drum: the chain winds on it as the clock runs, and the mainspring lives inside
  - chain_pins: an outside plate with its two rivets
  - chain_middle: it joins one pair of plates to the next
  - chain_cap: the other outside plate: it goes on the rivets

Model frame: millimetres. The fusee stands on the origin with its wide end down, and the barrel
stands to its left at the same height, so the chain runs level from one to the other. The three
plates of the chain are drawn round the origin, between two rivets on the x axis, each at its
height in the chain.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write fusee-and-chain`.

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


target_part = str(PARAM(lambda: target_part, "fusee"))
large_dia = float(PARAM(lambda: large_dia, 48))
small_dia = float(PARAM(lambda: small_dia, 28))
turns = int(PARAM(lambda: turns, 5))
land = float(PARAM(lambda: land, 1.2))
plate = float(PARAM(lambda: plate, 1))
plate_wide = float(PARAM(lambda: plate_wide, 3.6))
link_pitch = float(PARAM(lambda: link_pitch, 6))
play = float(PARAM(lambda: play, 0.15))
barrel_dia = float(PARAM(lambda: barrel_dia, 50))
wall = float(PARAM(lambda: wall, 2))
journal_dia = float(PARAM(lambda: journal_dia, 7))
square = float(PARAM(lambda: square, 4.5))

# inline-parts: clock_bars clock_wheels

TALL = 3.0 * plate + 2.0 * play                        # height of the chain
GROOVE = TALL + 2.0 * play
RISE = GROOVE + land                                   # from one turn of the groove to the next
TIMES = large_dia / small_dia                          # how many times harder the spring pulls when it is wound
BASE = max(2.0, 2.0 * plate)                           # flange under the cone
FIRST = BASE + land + GROOVE / 2.0                     # height of the chain where it starts
TOP = FIRST + turns * RISE + GROOVE / 2.0 + land       # top of the cone
DEEP = plate_wide / 2.0 + 0.1                          # from the rivets to the bottom of the groove
LIP = 0.2 * plate_wide                                 # from the rivets to the outside of the cone
RIVET = 0.4 * plate_wide
SEAT = 1.4 * journal_dia + 2.0                         # the arbor under the cone: the great wheel and the plate
ROUND = barrel_dia / 2.0 + DEEP                        # the rivets, on the barrel
APART = large_dia / 2.0 + barrel_dia / 2.0 + 4.0 * plate_wide + 6.0
LINKS = int(2.0 * math.pi * turns * large_dia / (TIMES + 1.0) / link_pitch)      # in the groove


def reach(t):
    """Radius of the rivets after `t` turns: what the spring loses, the arm gains."""
    return large_dia / 2.0 / math.sqrt(1.0 + (TIMES ** 2 - 1.0) * max(0.0, min(1.0, t / turns)))


def level(t):
    return FIRST + RISE * t


def groove():
    """A bar bent along the chain's way, to cut from the cone."""
    count = 16 * turns
    out = []
    for k in range(count + 1):
        t = turns * k / float(count)
        out.append(bar_corners(reach(t) + (plate_wide - DEEP) / 2.0, 360.0 * t, level(t), plate_wide + DEEP, GROOVE))
    return bent_bar(out)


def fusee():
    skin = [(reach(turns * k / 12.0) + LIP, level(turns * k / 12.0)) for k in range(13)]
    cone = (cq.Workplane("XZ").moveTo(0, BASE - 0.5).lineTo(skin[0][0], BASE - 0.5).lineTo(*skin[0]).spline(skin[1:], includeCurrent=True)
            .lineTo(skin[-1][0], TOP).lineTo(0, TOP).close().revolve(360.0, (0, 0, 0), (0, 1, 0)))
    body = cone.union(disc(large_dia + 1.6 * plate_wide, BASE)).cut(groove())
    a = 0.55 * plate_wide / (large_dia / 2.0)          # the first link hangs on a pin that comes up through the base
    t = a / (2.0 * math.pi)
    body = body.cut(disc(RIVET, level(t) + GROOVE / 2.0 + 0.5 * land + 1.0, -1.0, reach(t) * math.cos(a), reach(t) * math.sin(a)))
    body = body.union(arbor([(journal_dia, SEAT + 1.0)], -SEAT)).union(arbor([(journal_dia, SEAT + 1.0)], TOP - 1.0))
    return body.union(cq.Workplane("XY").rect(square, square).extrude(2.0 * square + 0.5).translate((0, 0, TOP + SEAT - 0.5)))


def chain_barrel():
    r, rim = barrel_dia / 2.0, barrel_dia / 2.0 + 1.2 * plate_wide
    low, high = BASE, level(turns) + GROOVE / 2.0
    body = turned([(0.0, 0.0), (rim, 0.0), (rim, low), (r, low), (r, high), (rim, high), (rim, high + BASE), (0.0, high + BASE)])
    body = body.cut(disc(barrel_dia - 2.0 * wall, high + BASE, wall))
    hook = cq.Workplane("XY").box(2.0 + wall / 2.0, 1.6, 0.6 * high, centered=(False, False, False)).translate((r - wall - 2.0, 0.3, 0.2 * high))
    body = drill(body.union(hook), journal_dia + 0.3).cut(disc(RIVET, BASE + 2.0, high - 0.5 * land, 0.0, r + DEEP))
    return body.translate((-APART, 0, 0))


def chain_plate(z, hole):
    """Two round ends and a waist, so that it lies round the cone without touching the bottom of the groove."""
    x = link_pitch / 2.0
    body = disc(plate_wide, plate, z, -x, 0.0).union(disc(plate_wide, plate, z, x, 0.0)).union(capsule((-x, 0), (x, 0), 0.62 * plate_wide, plate, z))
    return drill(drill(body, hole, -x, 0.0), hole, x, 0.0) if hole else body


def chain_pins():
    x = link_pitch / 2.0
    body = chain_plate(-TALL / 2.0, 0.0)
    return body.union(disc(RIVET, TALL - 0.5 * plate, 0.5 * plate - TALL / 2.0, -x, 0.0)).union(disc(RIVET, TALL - 0.5 * plate, 0.5 * plate - TALL / 2.0, x, 0.0))


def chain_middle():
    return chain_plate(-plate / 2.0, RIVET + play)


def chain_cap():
    return chain_plate(TALL / 2.0 - plate, RIVET + 0.1)


MAKERS = {"fusee": fusee, "chain_barrel": chain_barrel, "chain_pins": chain_pins, "chain_middle": chain_middle, "chain_cap": chain_cap}
result = MAKERS.get(target_part, fusee)()
