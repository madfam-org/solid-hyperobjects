"""
Tuning Fork — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The part that beats in place of a pendulum in two kinds of watch. In a quartz watch it is a fork
of crystal in a small sealed can, which hums 32,768 times a second when a current pushes it. In
the electric watches of the nineteen sixties it was a steel fork that hummed 360 times a second
and pushed a wheel of very fine teeth with a tiny finger, one tooth at each beat.

Parts:
  - crystal: a fork cut from quartz, with metal traces on its tines
  - can: the sealed tube around the crystal, opened on one side
  - header: closes the can and carries the two leads
  - steel_fork: with a magnet cup at the end of each tine
  - drive_coil: stands still inside a cup and pushes it
  - index_wheel: fine leaning teeth, one passed at each beat
  - index_finger: a thin spring with a jewel at its tip

Model frame: millimetres, two groups. Crystal, can and header share one frame: the foot of the
tines at the origin, the tines along +y, the middle of the crystal on z = 0. The steel fork, its
coil, the wheel and the finger share another: the middle of the bend at the origin, the tines
along +y, the middle of the fork on z = 0. The wheel stands by the right tine, the finger lies on
it.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write tuning-fork`.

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


target_part = str(PARAM(lambda: target_part, "crystal"))
tine_length = float(PARAM(lambda: tine_length, 60))
tine_width = float(PARAM(lambda: tine_width, 7))
slot = float(PARAM(lambda: slot, 5))
crystal_thickness = float(PARAM(lambda: crystal_thickness, 4))
can_wall = float(PARAM(lambda: can_wall, 1))
lead_dia = float(PARAM(lambda: lead_dia, 1.6))
fork_length = float(PARAM(lambda: fork_length, 90))
fork_gap = float(PARAM(lambda: fork_gap, 44))
fork_strip = float(PARAM(lambda: fork_strip, 6))
cup_dia = float(PARAM(lambda: cup_dia, 22))
index_teeth = int(PARAM(lambda: index_teeth, 60))
index_dia = float(PARAM(lambda: index_dia, 36))
index_bore = float(PARAM(lambda: index_bore, 3))
finger = float(PARAM(lambda: finger, 1))

# inline-parts: clock_teeth clock_wheels

ACROSS = 2.0 * tine_width + slot              # the crystal, from side to side
FOOT = 0.9 * ACROSS                           # height of the crystal's foot
INNER = 1.08 * math.hypot(ACROSS, crystal_thickness) + 1.2
OUTER = INNER + 2.0 * can_wall
CLIP = 0.22 * ACROSS                          # half the distance between the leads


def slab(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def along_y(diameter, start, stop, x=0.0, z=0.0):
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(-(stop - start)).translate((x, start, z))


def crystal():
    t = crystal_thickness / 2.0
    half, inner = ACROSS / 2.0, slot / 2.0
    points = [(-half, -FOOT), (half, -FOOT), (half, tine_length), (inner, tine_length), (inner, inner), (0.0, 0.0), (-inner, inner), (-inner, tine_length), (-half, tine_length)]
    body = flat(points, crystal_thickness, -t)
    lift, line = max(0.25, 0.08 * crystal_thickness), 0.34 * tine_width
    for side in (-1.0, 1.0):                  # a trace up each tine and a pad at the foot, on both faces
        x = side * (inner + tine_width / 2.0)
        for z in (-t - lift, t - 0.2):
            body = body.union(slab(x - line / 2.0, x + line / 2.0, -0.6 * FOOT, 0.8 * tine_length, z, z + lift + 0.2))
            body = body.union(slab(x - 0.8 * line, x + 0.8 * line, -0.95 * FOOT, -0.55 * FOOT, z, z + lift + 0.2))
    return body


LID = tine_length + 0.6 * tine_width
SKIRT = -FOOT - 0.5 * ACROSS                  # where the header begins


def can():
    body = along_y(OUTER, SKIRT, LID + can_wall).cut(along_y(INNER, SKIRT - 1.0, LID))
    return body.cut(slab(-OUTER, OUTER, SKIRT + 0.28 * ACROSS, LID - 0.5 * can_wall, 0.12 * OUTER, OUTER))


def header():
    body = along_y(INNER - 0.1, SKIRT, SKIRT + 0.24 * ACROSS)
    under = -crystal_thickness / 2.0 - 0.35 * crystal_thickness - lead_dia / 2.0
    for side in (-1.0, 1.0):
        body = body.union(along_y(lead_dia, SKIRT - 1.6 * ACROSS, SKIRT + 0.1, side * CLIP, 0.0))
        body = body.union(along_y(lead_dia, SKIRT + 0.1, -0.6 * FOOT, side * CLIP, under))
    return body


HALF = fork_gap / 2.0
CUP = 0.45 * cup_dia                          # depth of a cup
FLOOR = HALF + fork_strip / 2.0 + 0.8          # where its floor begins
GAP = max(1.2, 0.1 * cup_dia)                 # room around the magnet, for the coil


def across_x(diameter, start, stop, y, z=0.0):
    low, high = min(start, stop), max(start, stop)
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(high - low).translate((low, y, z))


def steel_fork():
    wide = max(4.0, 0.36 * cup_dia)
    outer, inner = HALF + fork_strip / 2.0, HALF - fork_strip / 2.0
    top = fork_length + 0.15 * cup_dia
    body = (cq.Workplane("XY").moveTo(-outer, top).lineTo(-outer, 0).threePointArc((0, -outer), (outer, 0)).lineTo(outer, top)
            .lineTo(inner, top).lineTo(inner, 0).threePointArc((0, -inner), (-inner, 0)).lineTo(-inner, top).close().extrude(wide).translate((0, 0, -wide / 2.0)))
    for side in (-1.0, 1.0):
        # The cup opens outward: a ring, a floor and the magnet in the middle.
        inside, floor, out = side * (HALF - 0.3 * fork_strip), side * FLOOR, side * (FLOOR + CUP)
        cup = across_x(cup_dia, inside, out, fork_length).cut(across_x(0.8 * cup_dia, floor, out + side, fork_length))
        body = body.union(cup).union(across_x(0.8 * cup_dia - 2.0 * GAP, floor - side * 0.3, out, fork_length))
    foot = slab(-0.32 * fork_gap, 0.32 * fork_gap, -outer - 0.45 * fork_gap, -inner - 0.3 * fork_strip, -wide / 2.0, wide / 2.0)
    body = body.union(foot)
    for side in (-1.0, 1.0):
        body = drill(body, 0.13 * fork_gap, side * 0.18 * fork_gap, -outer - 0.22 * fork_gap)
    return body


def drive_coil():
    """Stands in the right-hand cup without touching it, fixed from outside."""
    start, stop = FLOOR + 0.6, FLOOR + CUP + 0.35 * cup_dia
    thin = 0.4 * GAP
    middle = 0.8 * cup_dia - GAP
    body = across_x(middle + thin, start, stop, fork_length).cut(across_x(middle - thin, start - 1.0, stop + 1.0, fork_length))
    end = across_x(1.1 * cup_dia, stop, stop + 2.0, fork_length)
    return body.union(end)


PITCH = 360.0 / index_teeth
DEEP = min(0.62 * math.pi * index_dia / index_teeth, 0.12 * index_dia)
AT = 0.42 * fork_length                       # height of the finger on the tine
REACH = 0.55 * fork_gap                       # length of the finger
STAND = max(0.36 * cup_dia, 4.0) / 2.0 + 0.8  # the wheel turns over the fork
WHEEL = (HALF + fork_strip / 2.0 + REACH, AT - finger / 2.0 - index_dia / 2.0 + DEEP)
WIDE = max(1.2, 0.05 * index_dia)


def index_wheel():
    body = flat(saw_outline(index_teeth, index_dia / 2.0, index_dia / 2.0 - DEEP), WIDE, STAND)
    rim, hub = index_dia / 2.0 - DEEP - 0.09 * index_dia, 0.75 * index_bore + 0.05 * index_dia
    if rim > 1.7 * hub:
        body = cut_all(body, crossings(hub, rim, 4, 0.1 * index_dia, WIDE, STAND))
    # Turned so that a steep face stands just ahead of the finger's jewel.
    meet = math.degrees(math.atan2(index_dia / 2.0 - 0.3 * DEEP, -0.03 * index_dia)) - 0.03 * PITCH
    return drill(body, index_bore).rotate((0, 0, 0), (0, 0, 1), meet).translate((WHEEL[0], WHEEL[1], 0))


def index_finger():
    """The spring lies along x, over the wheel; its jewel stands in front of a tooth's steep face."""
    x0, x1 = HALF + fork_strip / 2.0, WHEEL[0] - 0.03 * index_dia
    y = WHEEL[1] + index_dia / 2.0 + 0.3
    body = slab(x0 + 0.1, x1, y, y + finger, STAND, STAND + WIDE)
    foot = slab(x0 + 0.1, x0 + 0.1 + 2.0 * finger + 1.0, y - 2.0 * finger - 3.0, y + finger, -1.0, STAND + WIDE)
    tip = slab(x1 - max(0.8, 0.4 * DEEP), x1, y - 0.5 * DEEP, y + 0.1, STAND, STAND + WIDE)
    return body.union(foot).union(tip)


MAKERS = {"crystal": crystal, "can": can, "header": header, "steel_fork": steel_fork, "drive_coil": drive_coil, "index_wheel": index_wheel, "index_finger": index_finger}
result = MAKERS.get(target_part, crystal)()
