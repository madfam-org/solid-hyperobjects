"""
Balance and Hairspring — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What keeps the beat in a watch: a wheel that swings back and forth, and the flat spiral spring
that always brings it back to the middle. The family holds the plain balance, the cut balance of
two metals that corrects for heat, the staff they turn on, the flat spring with its collet and
stud, the tall spring of a marine chronometer, and the index whose two pins shorten the spring to
make the watch go faster.

Parts:
  - balance: a closed rim with its timing screws
  - cut_balance: a rim of two metals, cut in two places, that curls inward in the heat
  - staff: the arbor of the balance, with a seat for every part on it
  - hairspring: the flat spring, with its collet and its stud
  - tall_spring: the cylindrical spring of a marine chronometer
  - index: the lever with two pins that sets how much of the spring works

Model frame: millimetres, every part on the balance's axis: z = 0 is the lower face of the
balance, which is the top of the staff's flange. The spring's stud lies on +x. The flat spring
stands on its own lower face.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write balance-and-spring`.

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


target_part = str(PARAM(lambda: target_part, "balance"))
rim_dia = float(PARAM(lambda: rim_dia, 70))
rim_width = float(PARAM(lambda: rim_width, 4))
rim_height = float(PARAM(lambda: rim_height, 4))
arms = int(PARAM(lambda: arms, 2))
screws = int(PARAM(lambda: screws, 12))
screw_dia = float(PARAM(lambda: screw_dia, 3))
hub_dia = float(PARAM(lambda: hub_dia, 12))
staff_dia = float(PARAM(lambda: staff_dia, 5))
pivot_dia = float(PARAM(lambda: pivot_dia, 1.2))
staff_length = float(PARAM(lambda: staff_length, 44))
collet_dia = float(PARAM(lambda: collet_dia, 9))
coils = int(PARAM(lambda: coils, 8))
coil_pitch = float(PARAM(lambda: coil_pitch, 2.4))
strip = float(PARAM(lambda: strip, 0.6))
strip_height = float(PARAM(lambda: strip_height, 2))
tall_dia = float(PARAM(lambda: tall_dia, 22))

# inline-parts: clock_wheels clock_springs

SEAT = 0.5 * rim_height                       # thickness of the arms, and height of the collet's seat
GRIP = 0.8 * staff_dia                        # where the collet sits
RIM = rim_dia / 2.0
CROSSINGS = spiral_distances(collet_dia / 2.0 + 1.0, coil_pitch, 2 * coils)
HOLD = 0.55 * (coil_pitch - strip)            # the index's pins


def screw(angle):
    """A timing screw standing out from the rim, its shank inside it."""
    head = cq.Workplane("YZ").circle(screw_dia / 2.0).extrude(0.9 * screw_dia + 0.5).translate((RIM - 0.5, 0, rim_height / 2.0))
    slot = cq.Workplane("XY").box(0.6, 2.0 * screw_dia, 0.22 * screw_dia).translate((RIM + 0.9 * screw_dia, 0, rim_height / 2.0))
    return head.cut(slot).rotate((0, 0, 0), (0, 0, 1), angle)


def balance():
    body = disc(hub_dia, SEAT)
    for k in range(arms):
        body = body.union(capsule((0, 0), (RIM - 0.6 * rim_width, 0), 0.4 * hub_dia, SEAT).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / arms))
    body = body.intersect(disc(rim_dia - rim_width, SEAT + 1.0)).union(tube(rim_dia, rim_dia - 2.0 * rim_width, rim_height))
    for k in range(screws):
        body = body.union(screw(360.0 * (k + 0.5) / screws))
    return drill(body, staff_dia)


def cut_balance():
    body = disc(hub_dia, SEAT).union(capsule((-RIM + 0.6 * rim_width, 0), (RIM - 0.6 * rim_width, 0), 0.5 * hub_dia, SEAT))
    body = body.intersect(disc(rim_dia - rim_width, SEAT + 1.0))
    root = math.degrees(0.25 * hub_dia / RIM) + 1.0
    side = max(1, screws // 2)
    for turn_ in (0.0, 180.0):
        arc = sector(RIM - rim_width, RIM, -root, 166.0 - root, rim_height)
        # The outer metal stands a little higher than the inner one, so that both can be seen.
        arc = arc.cut(sector(RIM - rim_width - 1.0, RIM - 0.6 * rim_width, -root - 5.0, 171.0 - root, 2.0, 0.85 * rim_height))
        for k in range(side if screws else 0):
            arc = arc.union(screw(12.0 + (148.0 - root) * (k + 0.5) / side))
        body = body.union(arc.rotate((0, 0, 0), (0, 0, 1), turn_))
    return drill(body, staff_dia)


def staff():
    tip = 2.0 * pivot_dia
    body = staff_length - 2.0 * tip
    flange = max(1.0, 0.04 * body)
    low, high = 0.4 * body, 0.6 * body - flange - SEAT - strip_height - 1.0
    return arbor([(pivot_dia, tip), (0.6 * staff_dia, low), (staff_dia + 2.5, flange), (staff_dia, SEAT), (GRIP, strip_height + 1.0), (0.6 * staff_dia, high), (pivot_dia, tip)],
                 -flange - low - tip)


def block(x0, x1, y0, y1, height, z=0.0):
    return flat([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], height, z)


def hairspring():
    first, (last, _) = CROSSINGS[0], spiral_end(CROSSINGS)
    ring = tube(collet_dia, GRIP, strip_height).cut(block(-collet_dia, 0.0, -0.4, 0.4, strip_height + 2.0, -1.0))
    body = ring.union(block(0.35 * collet_dia + 0.1 * GRIP, first + strip / 2.0, -1.2, 0.4, strip_height))
    body = body.union(coil(CROSSINGS, strip, strip_height))
    return body.union(block(last - 1.5, last + 1.5, -0.4, 2.6, strip_height + 1.5))


def tall_spring():
    wire = 1.5 * strip
    path = cq.Workplane(obj=cq.Wire.makeHelix(coil_pitch + strip, coils * (coil_pitch + strip), tall_dia / 2.0))
    body = cq.Workplane("XZ").center(tall_dia / 2.0, 0).rect(wire, wire).sweep(path, isFrenet=True)
    end = 2.4 * wire
    for z, y in ((0.0, -end + 0.3), (coils * (coil_pitch + strip), -0.3)):
        body = body.union(cq.Workplane("XY").box(end, end, end, centered=(True, False, True)).translate((tall_dia / 2.0, y, z)))
    return body


def index():
    before, last = CROSSINGS[-2], CROSSINGS[-1]
    middle, radius, at = (last - before) / 2.0, (last + before) / 2.0, math.radians(-28.0)
    away = (strip + HOLD) / 2.0 + 0.1
    pins = [(middle + r * math.cos(at), r * math.sin(at)) for r in (radius - away, radius + away)]
    ring, thick = hub_dia + 4.0, 1.5
    far = math.hypot(*pins[1])
    lean = math.atan2(pins[1][1], pins[1][0])
    end = ((far + 1.0) * math.cos(lean), (far + 1.0) * math.sin(lean))
    tail = (-0.75 * (ring + far) * math.cos(lean), -0.75 * (ring + far) * math.sin(lean))
    body = disc(ring, thick).union(capsule((0, 0), end, 2.0 * away + HOLD + 1.6, thick)).union(capsule((0, 0), tail, 2.0, thick))
    for x, y in pins:
        body = body.union(disc(HOLD, strip_height + 1.6, -strip_height - 0.8, x, y))
    return drill(body, hub_dia)


MAKERS = {"balance": balance, "cut_balance": cut_balance, "staff": staff, "hairspring": hairspring, "tall_spring": tall_spring, "index": index}
result = MAKERS.get(target_part, balance)()
