"""
Clock Gears — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The wheels and pinions of a clock's train. A clock gears up, eight turns of a pinion for one of
its wheel, so its teeth are not the involutes of a gearbox: the wheel's are cut as pointed arches
(epicycloids) and the pinion's as straight, round-tipped leaves. The family also holds the older
pair, a lantern pinion of round pins between two discs, and the wheel cut to drive it.

Parts:
  - wheel: a crossed-out wheel, cut for the leaves of its pinion
  - pinion: a cut pinion with straight leaves
  - lantern_wheel: the same wheel, cut for a lantern pinion
  - lantern_pinion: round pins between two discs

Model frame: millimetres, every part on its own axis with its lower face at z = 0. In the wheel a
tooth stands on +x; in the pinion, a leaf; in the lantern wheel, a space; in the lantern pinion, a
pin.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write clock-gears`.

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
module = float(PARAM(lambda: module, 1.5))
wheel_teeth = int(PARAM(lambda: wheel_teeth, 64))
pinion_leaves = int(PARAM(lambda: pinion_leaves, 8))
pin_play = float(PARAM(lambda: pin_play, 0.2))
thickness = float(PARAM(lambda: thickness, 3))
rim_width = float(PARAM(lambda: rim_width, 4))
spokes = int(PARAM(lambda: spokes, 5))
spoke_width = float(PARAM(lambda: spoke_width, 4))
hub_dia = float(PARAM(lambda: hub_dia, 14))
bore = float(PARAM(lambda: bore, 5))
face = float(PARAM(lambda: face, 8))
cap = float(PARAM(lambda: cap, 2))
pinion_bore = float(PARAM(lambda: pinion_bore, 3))

# inline-parts: clock_teeth clock_wheels

PIN = 1.05 * module                           # a lantern pin is a third of the pitch thick


def crossed(outline):
    """A wheel sawn from its outline: teeth, rim, spokes and hub."""
    body = flat(outline, thickness)
    edge = module * wheel_teeth / 2.0 - 2.0 * module - rim_width
    body = cut_all(body, crossings(hub_dia / 2.0, edge, spokes, spoke_width, thickness))
    return drill(body, bore)


def wheel():
    return crossed(clock_wheel_outline(wheel_teeth, module, pinion_leaves))


def lantern_wheel():
    return crossed(lantern_wheel_outline(wheel_teeth, module, pinion_leaves, PIN, pin_play))


def pinion():
    return drill(flat(clock_pinion_outline(pinion_leaves, module, wheel_teeth), face), pinion_bore)


def lantern_pinion():
    pitch = module * pinion_leaves / 2.0
    size = 2.0 * pitch + PIN + 1.2 * module
    body = disc(size, cap).union(disc(size, cap, cap + face))
    for k in range(pinion_leaves):
        body = body.union(disc(PIN, face + cap, cap / 2.0, *polar(pitch, 360.0 * k / pinion_leaves)))
    return drill(body, pinion_bore)


MAKERS = {"wheel": wheel, "pinion": pinion, "lantern_wheel": lantern_wheel, "lantern_pinion": lantern_pinion}
result = MAKERS.get(target_part, wheel)()
