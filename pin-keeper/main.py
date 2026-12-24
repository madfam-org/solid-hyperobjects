"""
Pin Keeper — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What stands behind a hole that a spring pin drops into: on folding furniture, a
ladder, a jig, a hatch or an adjustable stand. Empty, such a hole takes grit,
paint and fingers. Here a blind cup, bolted to the far face of the plate, holds
a spring-loaded button that fills the hole flush. The pin pushes the button
back and takes its place, and the button can press a switch behind the cup. The
Common Denominator Geometry is the hole both parts are drawn round: its
diameter, the thickness of the plate and how far the pin travels.

Parts (dispatched via `target_part`), drawn assembled with the hole empty:
  * "cup"    — a pocket for the button and its spring, a flange with two bolt
               holes, and optionally a port in the middle of its end.
  * "button" — a shank that fills the hole, a head that stops it against the
               plate and carries the spring, and optionally a stem that runs
               out through the port. The spring is bought.

Frame, both parts: the axis of the pin is Z. Z = 0 is the far face of the plate,
which the cup is bolted to; the hole runs from there down to Z = -plate_t, the
face the pin comes in by. The two bolts stand 60 degrees to either side of +X.

Construction: the button is ONE profile revolved about the axis. The cup is its
flange, one convex outline round three circles, joined to a barrel that starts
inside the flange and is 1 mm narrower than the outline there, so no two rounds
share a surface. The pocket is open to the plate, so nothing holds a sealed void.
Each bolt has a spot face 0.5 mm deep, wide enough for the head of its screw,
which also cuts into the barrel where that stands in the way.

Sandbox contract (apps/api/services/engine/cq_runner.py):
  - `cq` and `math` are pre-injected globals.
  - Manifest parameters are injected as BARE globals; read them through PARAM()
    so the script also runs standalone with any subset of them.
  - Assign the final solid to a top-level name `result`.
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


HOLE_D = float(PARAM(lambda: hole_d, 16.0))
FIT = float(PARAM(lambda: fit, 0.4))
PLATE_T = float(PARAM(lambda: plate_t, 8.0))
FLUSH = float(PARAM(lambda: flush, 0.2))
TRAVEL = float(PARAM(lambda: travel, 12.0))
HEAD_T = float(PARAM(lambda: head_t, 2.5))
HEAD_OVER = float(PARAM(lambda: head_over, 3.0))
SPRING_SOLID = float(PARAM(lambda: spring_solid, 5.0))
WALL = float(PARAM(lambda: wall, 2.5))
END_T = float(PARAM(lambda: end_t, 3.0))
FLANGE_T = float(PARAM(lambda: flange_t, 4.0))
BOLT_R = float(PARAM(lambda: bolt_r, 17.0))
BOLT_D = float(PARAM(lambda: bolt_d, 4.5))
PORT_D = float(PARAM(lambda: port_d, 6.0))
STEM_D = float(PARAM(lambda: stem_d, 0.0))
PART = str(PARAM(lambda: target_part, "cup"))

EPS = 1.0                                   # through-cut overshoot
HEAD_CLR = 0.5                              # round the head in the pocket; the button's chamfer is as large, so it always finds the hole again
CHAMFER = 0.5
RIM = 1.0                                   # the flange stands this far past the barrel
RH = HOLE_D / 2.0 + HEAD_OVER               # the button's head
RP = RH + HEAD_CLR                          # the pocket
RO = RP + WALL                              # the barrel
DEPTH = TRAVEL + HEAD_T + SPRING_SOLID      # pushed back by `travel`, the button has the pressed spring behind it
HEIGHT = DEPTH + END_T
BOLTS = [(BOLT_R * math.cos(math.radians(a)), BOLT_R * math.sin(math.radians(a))) for a in (-60.0, 60.0)]


def outline(circles):
    """The convex outline round circles (x, y, r) as pieces (start, mid or None, end).

    The outline touches circle i in every direction u where c_i.u + r_i is the largest;
    it changes circle where two of those are equal, along their common tangent."""
    turn = 2.0 * math.pi
    stops = []
    for i, (xi, yi, ri) in enumerate(circles):
        for xj, yj, rj in circles[i + 1:]:
            d = math.hypot(xj - xi, yj - yi)
            if d > abs(ri - rj) + 1e-9:
                base, half = math.atan2(yj - yi, xj - xi), math.acos((ri - rj) / d)
                stops += [(base + half) % turn, (base - half) % turn]
    stops.sort()
    spans = []                              # (circle, from, to), one per stretch of directions
    for k, a in enumerate(stops):
        b = stops[k + 1] if k + 1 < len(stops) else stops[0] + turn
        if b - a < 1e-9:
            continue
        m = (a + b) / 2.0
        top = max(range(len(circles)), key=lambda i: circles[i][0] * math.cos(m) + circles[i][1] * math.sin(m) + circles[i][2])
        if spans and spans[-1][0] == top:
            spans[-1] = (top, spans[-1][1], b)
        else:
            spans.append((top, a, b))
    if len(spans) > 1 and spans[0][0] == spans[-1][0]:
        spans[0] = (spans[0][0], spans.pop()[1] - turn, spans[0][2])

    def at(i, a):
        x, y, r = circles[i]
        return (x + r * math.cos(a), y + r * math.sin(a))

    pieces = []
    for k, (i, a, b) in enumerate(spans):
        pieces.append((at(i, a), at(i, (a + b) / 2.0), at(i, b)))
        j, c = spans[(k + 1) % len(spans)][:2]
        pieces.append((at(i, b), None, at(j, c)))
    return [p for p in pieces if math.dist(p[0], p[2]) > 1e-6]


def slab(circles, z0, z1):
    """The outline round `circles` extruded from z0 to z1."""
    pieces = outline(circles)
    wp = cq.Workplane("XY").moveTo(*pieces[0][0])
    for _, mid, end in pieces[:-1]:
        wp = wp.threePointArc(mid, end) if mid else wp.lineTo(*end)
    _, mid, _ = pieces[-1]
    if mid:
        wp = wp.threePointArc(mid, pieces[0][0])
    return wp.close().extrude(z1 - z0).translate((0, 0, z0))


def rod(r, z0, z1, points=((0.0, 0.0),)):
    """Vertical cylinders of radius r at (x, y) points, from z0 to z1."""
    return (cq.Workplane("XY").pushPoints(list(points)).circle(r).extrude(z1 - z0).translate((0, 0, z0)))


def build_cup():
    ear = BOLT_D / 2.0 + 3.0
    cup = slab([(0.0, 0.0, RO + RIM)] + [(x, y, ear) for x, y in BOLTS], 0.0, FLANGE_T)
    cup = cup.union(rod(RO, FLANGE_T / 2.0, HEIGHT))
    cup = cup.cut(rod(RP, -EPS, DEPTH))
    if PORT_D > 0.0:
        cup = cup.cut(rod(PORT_D / 2.0, DEPTH - EPS, HEIGHT + EPS))
    seat = 0.875 * BOLT_D                    # the head of a socket cap screw, M3 to M6, and a little
    if abs(BOLT_R - seat - RO) < 0.05:       # never tangent to the barrel
        seat -= 0.1
    cup = cup.cut(rod(seat, FLANGE_T - 0.5, HEIGHT + EPS, BOLTS))
    return cup.cut(rod(BOLT_D / 2.0, -EPS, FLANGE_T, BOLTS))


def build_button():
    rs, face = (HOLE_D - FIT) / 2.0, -PLATE_T + FLUSH
    pts = [(0.0, face), (rs - CHAMFER, face), (rs, face + CHAMFER), (rs, 0.0), (RH, 0.0), (RH, HEAD_T)]
    if STEM_D > 0.0:                         # at rest its end is level with the outside of the cup
        pts += [(STEM_D / 2.0, HEAD_T), (STEM_D / 2.0, HEIGHT), (0.0, HEIGHT)]
    else:
        pts.append((0.0, HEAD_T))
    body = cq.Workplane("XY").polyline(pts).close().revolve(360.0, (0, 0, 0), (0, 1, 0))
    return body.rotate((0, 0, 0), (1, 0, 0), 90)     # the profile's Y becomes Z


BUILDERS = {"cup": build_cup, "button": build_button}
result = BUILDERS.get(PART, build_cup)()
