"""
Cylinder Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement that made the thin pocket watch possible: the balance turns on a hollow cylinder
with one side cut away, and the wheel's teeth, small wedges raised on stalks, pass through it one
at a time. A tooth rests on the outside of the cylinder, pushes one lip aside as it goes in, rests
on the inside, and pushes the other lip as it leaves. The cylinder is computed from the wheel, so
that a tooth just fits inside it and it just fits between two teeth.

Parts:
  - wheel: the wheel, with its wedge teeth raised on stalks
  - cylinder: the hollow staff of the balance, cut away where the teeth pass

Model frame: millimetres, +z toward the viewer: the wheel's origin is on its axis on the lower
face, with its teeth above; the cylinder's is on its own axis at that same level, its opening
toward -y. The wheel turns clockwise seen from +z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write cylinder-escapement`.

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


target_part = str(PARAM(lambda: target_part, "wheel"))
teeth = int(PARAM(lambda: teeth, 15))
outer_dia = float(PARAM(lambda: outer_dia, 90))
tooth_depth = float(PARAM(lambda: tooth_depth, 2.6))
rim_width = float(PARAM(lambda: rim_width, 4))
lift = float(PARAM(lambda: lift, 26))
shell = float(PARAM(lambda: shell, 196))
play = float(PARAM(lambda: play, 0.3))
wall = float(PARAM(lambda: wall, 1.4))
tooth_level = float(PARAM(lambda: tooth_level, 4))
stalk = float(PARAM(lambda: stalk, 6))
pivot_dia = float(PARAM(lambda: pivot_dia, 2))
hub_dia = float(PARAM(lambda: hub_dia, 12))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_wheels

R = outer_dia / 2.0
PITCH = 2.0 * math.pi * R / teeth
CLIMB = math.sin(math.radians(lift / 2.0))    # half a tooth's rise, over the radius of the wall


def chord(radius, middle):
    """Width of a circle where a tooth lies across it aslant, its back higher than its point."""
    return 2.0 * math.sqrt(radius * radius - (middle * CLIMB) ** 2)


def outside():
    """Outside radius of the cylinder: a tooth inside it and a wall between two teeth fill the pitch."""
    low, high = wall, PITCH / 2.0
    for _ in range(60):
        out = (low + high) / 2.0
        if chord(out - wall, out - wall / 2.0) + chord(out, out - wall / 2.0) + 2.0 * play > PITCH * (R + (out - wall / 2.0) * CLIMB) / R:
            high = out
        else:
            low = out
    return low


OUT = outside()
IN = OUT - wall
MID = OUT - wall / 2.0
RISE = 2.0 * MID * CLIMB
CENTRE = R + RISE / 2.0                       # wheel axis to cylinder axis
FACE = math.degrees((chord(IN, MID) - play) / CENTRE)    # length of a tooth, as an angle of the wheel
FLOOR = 0.8 * thickness                       # the wheel's arms run this thick under the stalks


def tooth_points():
    """One wedge seen from above: the point leads, the outer edge climbs, the inner edge is hollow."""
    outer = [polar(R + RISE * k / 5.0, FACE * k / 5.0) for k in range(6)]
    back = polar(R + RISE - tooth_depth, FACE * 0.93)
    middle = polar(R + 0.35 * RISE - tooth_depth, 0.52 * FACE)
    return outer + [back, middle, polar(R - 0.18 * tooth_depth, 0.03 * FACE)]


def shell_points(arc, samples=24):
    """What is left of the cylinder's wall, `arc` degrees of it, centred on +y."""
    angles = [90.0 - arc / 2.0 + arc * k / samples for k in range(samples + 1)]
    return [polar(OUT, a) for a in angles] + [polar(IN, a) for a in reversed(angles)]


def wheel():
    edge = CENTRE - OUT - 0.8
    body = disc(2.0 * edge, thickness)
    body = cut_all(body, crossings(hub_dia / 2.0 + 1.0, edge - rim_width, 3, rim_width, thickness))
    leg = max(1.4, 0.75 * tooth_depth)
    at = polar(R + 0.52 * RISE - 0.62 * tooth_depth, 0.55 * FACE)
    foot = polar(edge - 0.5 * rim_width, 0.55 * FACE)
    tooth = flat(tooth_points(), tooth_level, stalk)
    tooth = tooth.union(disc(leg, stalk + 0.6 * tooth_level, 0.0, *at)).union(capsule(foot, at, leg, FLOOR))
    for k in range(teeth):
        body = body.union(tooth.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth))
    return drill(body, bore)


def cylinder():
    gap = 0.8
    low, top = -gap, stalk + tooth_level + gap
    end = max(2.0, 1.5 * wall)
    # Seen from outside: a full plug, the deep notch where the wheel's arms pass, the shell, a full plug.
    body = arbor([(pivot_dia, 1.5 * pivot_dia), (2.0 * OUT, end), (2.0 * OUT, top - low), (2.0 * OUT, end), (1.5 * pivot_dia, 2.0 * end), (pivot_dia, 1.5 * pivot_dia)],
                 low - end - 1.5 * pivot_dia)
    body = body.cut(disc(2.0 * IN, top - low, low))
    middle = stalk - gap
    body = body.cut(slot(360.0 - shell, top - middle, middle)).cut(slot(250.0, middle - low + 0.01, low))
    return body


def slot(open_, height, z):
    """The wedge to cut from the wall so that `open_` degrees round -y stand open."""
    half = open_ / 2.0
    far = 3.0 * OUT
    points = [(0.0, 0.0)] + [polar(far, -90.0 - half + open_ * k / 8.0) for k in range(9)]
    return flat(points, height, z)


MAKERS = {"wheel": wheel, "cylinder": cylinder}
result = MAKERS.get(target_part, wheel)()
