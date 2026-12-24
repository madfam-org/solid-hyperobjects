"""
Pin-Pallet Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The lever escapement of cheap alarm clocks and pocket watches: in place of shaped jewels the lever
carries two plain round pins, and all the push comes from the slope of the wheel's teeth. It needs
no jeweller, which is why it could be made by the million. The teeth are computed from the pins,
the lift, the lock and the drop. It works with the double roller of the lever escapement of this
commons, made for the same fork.

Parts:
  - wheel: the wheel; the slopes of its teeth give all the push
  - lever: the lever: two pins, the fork and the guard finger

Model frame: millimetres, +z toward the viewer: the wheel's origin is on its axis on the lower
face; the lever's is on its arbor on the lower face, with the fork toward +y and the two pins
hanging below. The wheel turns clockwise seen from +z.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write pin-pallet-escapement`.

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
outer_dia = float(PARAM(lambda: outer_dia, 80))
tooth_height = float(PARAM(lambda: tooth_height, 11))
rim_width = float(PARAM(lambda: rim_width, 4))
pallet_pin = float(PARAM(lambda: pallet_pin, 2.6))
swing = float(PARAM(lambda: swing, 12))
lock = float(PARAM(lambda: lock, 2.5))
drop = float(PARAM(lambda: drop, 2.5))
draw = float(PARAM(lambda: draw, 15))
balance_lift = float(PARAM(lambda: balance_lift, 60))
fork_length = float(PARAM(lambda: fork_length, 56))
arm_width = float(PARAM(lambda: arm_width, 6))
impulse_pin = float(PARAM(lambda: impulse_pin, 4))
play = float(PARAM(lambda: play, 0.4))
hub_dia = float(PARAM(lambda: hub_dia, 9))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_levers

HALF = 2.5 * 180.0 / teeth                    # half the angle the pins embrace, in tooth angles
R = outer_dia / 2.0
D = R / math.cos(math.radians(HALF))          # wheel axis to lever arbor
PIN = pallet_pin / 2.0
FACE = 180.0 / teeth - drop - math.degrees(PIN / R)    # end of a tooth, as an angle of the wheel
FORK = {"length": fork_length, "swing": swing, "lift": balance_lift, "pin": impulse_pin, "play": play,
        "thickness": thickness, "width": 0.24 * fork_length, "guard": 0.6 * thickness}


def pins():
    """The two pins' centres on the lever: each clears a front corner when the lock ends."""
    out = []
    for side in (1.0, -1.0):
        x, y = polar(R + 0.7 * PIN, 90.0 + side * HALF)
        out.append(turn([(x, y - D)], side * (lock - swing / 2.0))[0])
    return out


def heel():
    """Radius of the high end of a tooth: it passes just under a pin that is fully lifted."""
    x, y = turn([pins()[0]], -swing / 2.0)[0]
    return math.hypot(x, y + D) - PIN


def wheel_points():
    """One tooth: a front that leans by the draw, and a long slope that lifts the pin."""
    root, high = R - tooth_height, heel()
    foot = math.degrees(math.atan2(math.tan(math.radians(draw)) * tooth_height, root))
    base = foot + math.degrees(0.42 * tooth_height / root)
    neck = polar(high - 0.3 * tooth_height, FACE)
    tooth = [polar(root, foot), (R, 0.0), polar(high, FACE), neck, polar(root, max(base, FACE))]
    gap = 360.0 / teeth + foot - max(base, FACE)
    return repeat(tooth + [polar(root, max(base, FACE) + gap * k / 3.0) for k in (1, 2)], teeth)


def wheel():
    body = flat(wheel_points(), thickness)
    body = cut_all(body, crossings(hub_dia / 2.0 + 1.0, R - tooth_height - rim_width, 4, 0.9 * rim_width, thickness))
    return drill(body, bore)


def lever():
    body = disc(hub_dia, thickness).union(lever_fork(FORK, 0.0))
    for x, y in pins():
        body = body.union(capsule((0.0, 0.0), (x, y), arm_width, thickness))
        body = body.union(disc(pallet_pin, 1.5 * thickness + play, -thickness - play, x, y))
    return drill(body, bore)


MAKERS = {"wheel": wheel, "lever": lever}
result = MAKERS.get(target_part, wheel)()
