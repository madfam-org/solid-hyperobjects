"""
Stepping Motor — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The motor of nearly every quartz watch and wall clock: a small round magnet in a split iron plate,
and a coil. A pulse in the coil turns the magnet half a turn, the next pulse the other way turns
it the other half. Turned from outside instead, the same parts are the generator that charges a
watch from the wearer's arm, or the brake that keeps an electronic spring movement to time.

Parts:
  - stator: soft iron, cut nearly in two at the necks so that the field must cross the magnet
  - core: the iron bar inside the coil; it closes the ring
  - coil: thousands of turns of thin wire, drawn as one body
  - rotor: the arbor, with the pinion that drives the train
  - magnet: magnetised across; the groove marks the line between its poles

Model frame: millimetres, +z toward the viewer, every part where it works: the rotor's axis at the
origin, the stator on z = 0, the coil's axis along x at y = `coil_offset`.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write stepping-motor`.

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


target_part = str(PARAM(lambda: target_part, "stator"))
magnet_dia = float(PARAM(lambda: magnet_dia, 14))
magnet_height = float(PARAM(lambda: magnet_height, 8))
gap = float(PARAM(lambda: gap, 1.5))
pivot_dia = float(PARAM(lambda: pivot_dia, 1.4))
module = float(PARAM(lambda: module, 1))
pinion_leaves = int(PARAM(lambda: pinion_leaves, 8))
wheel_teeth = int(PARAM(lambda: wheel_teeth, 60))
stator_length = float(PARAM(lambda: stator_length, 90))
coil_offset = float(PARAM(lambda: coil_offset, 28))
arm_width = float(PARAM(lambda: arm_width, 12))
neck = float(PARAM(lambda: neck, 1.2))
notch = float(PARAM(lambda: notch, 2))
thickness = float(PARAM(lambda: thickness, 4))
screw_dia = float(PARAM(lambda: screw_dia, 5))
coil_dia = float(PARAM(lambda: coil_dia, 22))
coil_length = float(PARAM(lambda: coil_length, 56))

# inline-parts: clock_teeth clock_wheels

HOLE = magnet_dia + 2.0 * gap
ENDS = [(-stator_length / 2.0, coil_offset), (stator_length / 2.0, coil_offset)]
RING = HOLE + 2.0 * max(1.6 * notch + neck, 0.3 * arm_width)
CORE_WIDTH = 0.7 * arm_width


def stator():
    body = disc(RING, thickness)
    for x, y in ENDS:
        body = body.union(capsule((x, y), (x, 0), arm_width, thickness)).union(capsule((x, 0), (0, 0), arm_width, thickness))
    body = drill(body, HOLE)
    for angle in (45.0, 225.0):                      # where the magnet will rest
        body = drill(body, 2.0 * notch, *polar(HOLE / 2.0, angle))
    reach = max(RING, arm_width) / 2.0
    for side in (-1.0, 1.0):                         # the necks
        slot = cq.Workplane("XY").box(1.6 * neck, reach, thickness + 2.0, centered=(True, False, False)).translate((0, HOLE / 2.0 + neck, -1.0))
        body = body.cut(slot if side > 0 else slot.mirror("XZ"))
    for x, y in ENDS:
        body = drill(body, screw_dia, x, y)
    return body


def core():
    body = None
    for x, y in ENDS:
        pad = disc(arm_width, thickness, thickness, x, y)
        body = pad if body is None else body.union(pad)
    bar_ = cq.Workplane("XY").box(stator_length, CORE_WIDTH, thickness, centered=(True, True, False)).translate((0, coil_offset, thickness))
    body = body.union(bar_)
    for x, y in ENDS:
        body = drill(body, screw_dia, x, y)
    return body


def coil():
    ends = 1.5
    body = cq.Workplane("YZ").circle(coil_dia / 2.0 - 0.8).extrude(coil_length).translate((-coil_length / 2.0, 0, 0))
    for x in (-coil_length / 2.0, coil_length / 2.0 - ends):
        body = body.union(cq.Workplane("YZ").circle(coil_dia / 2.0).extrude(ends).translate((x, 0, 0)))
    window = cq.Workplane("XY").box(2.0 * coil_length, CORE_WIDTH + 0.6, thickness + 0.6)
    return body.cut(window).translate((0, coil_offset, 1.5 * thickness))


LOW = (thickness - magnet_height) / 2.0              # the magnet is centred on the stator
FACE = 5.0 * module
STEM = max(pivot_dia + 0.6, 0.55 * module * (pinion_leaves - 3.2))


def rotor():
    top = LOW + magnet_height + 1.0
    body = arbor([(pivot_dia, 2.0 * pivot_dia), (STEM, 2.0 + magnet_height + 1.0 + FACE + 1.0), (pivot_dia, 2.0 * pivot_dia)], LOW - 2.0 - 2.0 * pivot_dia)
    return body.union(flat(clock_pinion_outline(pinion_leaves, module, wheel_teeth), FACE, top))


def magnet():
    body = drill(disc(magnet_dia, magnet_height, LOW), STEM)
    groove = cq.Workplane("XY").box(2.0 * magnet_dia, 0.08 * magnet_dia, 1.0).rotate((0, 0, 0), (0, 0, 1), 135.0)
    return body.cut(groove.translate((0, 0, LOW + magnet_height)))


MAKERS = {"stator": stator, "core": core, "coil": coil, "rotor": rotor, "magnet": magnet}
result = MAKERS.get(target_part, stator)()
