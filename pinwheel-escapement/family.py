"""
Pinwheel Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement of many French tower clocks and regulators: instead of teeth the wheel has half-
round pins standing on its face, and the pallets are two long arms that hang beside each other
with the pins passing between them. A pin rests on one toe, slides off its slope and gives the
push, and drops on the toe of the other arm. Both pushes point the same way along the arbor's
side, so the clock's pivots carry less.

Parts:
  - wheel: a crossed wheel with half-round pins on its face
  - pallets: two arms on one arbor, each with its toe

Model frame: millimetres, +z toward the viewer. The wheel stands on z = 0 with its pins above it,
and a pin at rest near +x. The pallets are drawn on their own arbor, at the height they work at
and in the middle of their swing, hanging to -y. The wheel turns clockwise seen from +z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write pinwheel-escapement`.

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
pins = int(PARAM(lambda: pins, 30))
pin_circle = float(PARAM(lambda: pin_circle, 100))
pin_dia = float(PARAM(lambda: pin_dia, 3))
pin_height = float(PARAM(lambda: pin_height, 8))
arm = float(PARAM(lambda: arm, 80))
lift = float(PARAM(lambda: lift, 3))
lock = float(PARAM(lambda: lock, 0.6))
drop = float(PARAM(lambda: drop, 0.8))
arm_width = float(PARAM(lambda: arm_width, 7))
toe_length = float(PARAM(lambda: toe_length, 9))
pallet_hub = float(PARAM(lambda: pallet_hub, 16))
pallet_bore = float(PARAM(lambda: pallet_bore, 4))
rim_width = float(PARAM(lambda: rim_width, 7))
hub_dia = float(PARAM(lambda: hub_dia, 16))
bore = float(PARAM(lambda: bore, 4))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_wheels

R = pin_circle / 2.0
STEP = math.pi * R / pins                     # half the pitch of the pins
FIRST = arm - STEP / 2.0                      # pallet arbor to a pin at rest on the left toe
SLOPE = STEP - pin_dia / 2.0 - drop           # height of a toe's slope
CLEAR = 0.8                                   # between the pallets and the wheel, and over the pins


def path_angle(far):
    """Direction from the pallet arbor, in degrees from straight down toward +x, of a pin `far` from it."""
    # Where the circle of radius `far` round the arbor (R, arm) meets the pin circle, on the right.
    apart = math.hypot(R, arm)
    along = (R * R - far * far + apart * apart) / (2.0 * apart)
    off = math.sqrt(max(0.0, R * R - along * along))
    ux, uy = R / apart, arm / apart
    x, y = along * ux + off * uy, along * uy - off * ux
    return math.degrees(math.atan2(x - R, arm - y))


def toe_points(side):
    """The toe of the left (-1) or right (+1) arm, round the pallet arbor, at the middle of the swing."""
    rest = FIRST if side < 0 else FIRST + STEP
    top, low = rest + pin_dia / 2.0, rest + pin_dia / 2.0 + SLOPE
    corner = path_angle(rest) + side * (lift / 2.0 - lock)
    # The pin lets go of the foot of the slope with its edge, half a pin to one side of its middle.
    foot = path_angle(low) - side * (lift / 2.0 - math.degrees(pin_dia / 2.0 / low))
    back = side * math.degrees(toe_length / arm)
    def at(far, angle):
        a = math.radians(angle)
        return (far * math.sin(a), -far * math.cos(a))
    arc = [at(top, corner + back * k / 5.0) for k in range(6)]
    under = [at(low, foot + (corner + back - foot) * k / 4.0) for k in range(4, -1, -1)]
    return arc + under


def wheel():
    body = disc(2.0 * R + rim_width, thickness)
    body = cut_all(body, crossings(hub_dia / 2.0, R - rim_width / 2.0, 5, 0.55 * hub_dia, thickness))
    pin = disc(pin_dia, pin_height + thickness / 2.0, thickness / 2.0, R, 0.0)
    pin = pin.cut(cq.Workplane("XY").box(2.0 * pin_dia, pin_dia, 3.0 * pin_height, centered=(True, False, False)).translate((R, 0, thickness)))
    for k in range(pins):
        body = body.union(pin.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / pins))
    return drill(body, bore)


def pallets():
    over = thickness + pin_height + CLEAR
    body = disc(pallet_hub, thickness, over)
    for side in (-1, 1):
        points = toe_points(side)
        body = body.union(flat(points, pin_height + thickness, thickness + CLEAR))
        # The arm comes down over the back of the toe, clear of the pins' path.
        rest = FIRST if side < 0 else FIRST + STEP
        lean = path_angle(rest) + side * (lift / 2.0 - lock + math.degrees((toe_length - arm_width / 2.0) / arm))
        a, far = math.radians(lean), rest + pin_dia / 2.0 + SLOPE / 2.0
        body = body.union(capsule((0, 0), (far * math.sin(a), -far * math.cos(a)), arm_width, thickness, over))
    return drill(body, pallet_bore)


MAKERS = {"wheel": wheel, "pallets": pallets}
result = MAKERS.get(target_part, wheel)()
