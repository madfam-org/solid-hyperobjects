"""
Contrate wheel — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A wheel whose teeth stand up from its face, and the pinion that meets it at a right angle. It is
how a train of flat wheels comes to drive an upright shaft: the crown wheel of a verge watch, the
platform of a carriage clock.

Parts:
  - contrate_wheel: teeth on the face, toward its edge
  - cross_pinion: on an arbor that crosses the wheel's

Model frame: millimetres, the wheel's axis on z, its teeth pointing to +z with their pitch line at
z = 0; the pinion's axis along x at y = 0, half its pitch diameter above

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write contrate-wheel`.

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


target_part = str(PARAM(lambda: target_part, "contrate_wheel"))
teeth = int(PARAM(lambda: teeth, 48))
leaves = int(PARAM(lambda: leaves, 8))
module = float(PARAM(lambda: module, 2))
face = float(PARAM(lambda: face, 6))
backlash = float(PARAM(lambda: backlash, 0.2))
thickness = float(PARAM(lambda: thickness, 3))
spokes = int(PARAM(lambda: spokes, 4))
hub_dia = float(PARAM(lambda: hub_dia, 14))
bore = float(PARAM(lambda: bore, 5))
arbor_dia = float(PARAM(lambda: arbor_dia, 5))
arbor_length = float(PARAM(lambda: arbor_length, 60))

# inline-parts: clock_teeth clock_wheels

PITCH = module * teeth / 2.0                  # radius to the middle of the teeth
MANY = 4000                                   # a wheel this large has a straight edge
HIGH = wheel_addendum(MANY, module, leaves)   # a tooth above the pitch line
DEEP = 1.57 * module                          # and below it
WIDE = 1.4 * face + 0.8 * module              # width of the rim


def tooth():
    """One tooth seen from the axis: (sideways, up) with the pitch line at height 0."""
    big = module * MANY / 2.0
    tip, point = epicycloid(MANY, module, leaves)
    side = [(math.pi * module / 4.0 - backlash / 2.0, -DEEP - 0.4)]
    for k in range(7):
        radius, angle = point(tip * k / 6.0)
        if radius - big > HIGH:
            break
        side.append((big * (math.pi / (2.0 * MANY) - angle) - backlash / 2.0, radius - big))
    side = [p for p in side if p[0] > 0.02 * module]
    return side + [(-x, y) for x, y in reversed(side)]


def contrate_wheel():
    blade = cq.Workplane("YZ").polyline(tooth()).close().extrude(face).translate((PITCH - face / 2.0, 0, 0))
    out = math.hypot(PITCH + face / 2.0, module) + 0.3      # the disc reaches just past the corners of the teeth
    body = disc(2.0 * out, thickness, -DEEP - thickness)
    body = body.cut(crossings(hub_dia / 2.0 - 0.3, out - WIDE, spokes, 0.5 * WIDE + 1.0, thickness + 2.0, -DEEP - thickness - 1.0))
    body = body.union(disc(hub_dia, thickness + 0.6 * DEEP, -DEEP - thickness))
    blades = [blade.val().rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 360.0 * k / teeth) for k in range(teeth)]
    return drill(body.union(blade.newObject(blades)), bore)


def cross_pinion():
    """It is drawn with a space between two leaves over the tooth on the x axis."""
    body = flat(turn(clock_pinion_outline(leaves, module, MANY), 180.0 / leaves), 1.3 * face)
    body = body.union(disc(arbor_dia, arbor_length, 0.0)).union(disc(0.6 * arbor_dia, arbor_length + 0.8 * arbor_dia, -0.4 * arbor_dia))
    return body.translate((0, 0, PITCH - 0.65 * face)).rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0, 0, module * leaves / 2.0))


MAKERS = {"contrate_wheel": contrate_wheel, "cross_pinion": cross_pinion}
result = MAKERS.get(target_part, contrate_wheel)()
