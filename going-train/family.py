"""
Going Train — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The wheels between a clock's barrel and its hands, as one set that meshes from end to end. The
barrel turns the centre wheel, once an hour; the centre wheel turns the third; and the third turns
the seconds pinion, once a minute. Each wheel is one piece with the pinion of its own arbor.

The barrel is `mainspring-barrel`'s and what follows the centre arbor to the hour hand is
`motion-work`'s: at the defaults of the three cartridges, every pair meshes.

Parts:
  - centre_wheel: turned by the barrel, once an hour
  - third_wheel: between the centre and the seconds
  - seconds_pinion: once a minute, with a seat for the escape wheel

Model frame: millimetres, +z toward the viewer, every part on its own axis, all at the heights
they work at: z = 0 is the lower face of the barrel. In both wheels a tooth stands on +x, and in
all three pinions a leaf.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write going-train`.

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


target_part = str(PARAM(lambda: target_part, "centre_wheel"))
barrel_teeth = int(PARAM(lambda: barrel_teeth, 72))
barrel_module = float(PARAM(lambda: barrel_module, 1.2))
centre_leaves = int(PARAM(lambda: centre_leaves, 12))
barrel_height = float(PARAM(lambda: barrel_height, 14))
module = float(PARAM(lambda: module, 1.3))
third_leaves = int(PARAM(lambda: third_leaves, 8))
seconds_leaves = int(PARAM(lambda: seconds_leaves, 8))
thickness = float(PARAM(lambda: thickness, 3))
rim_width = float(PARAM(lambda: rim_width, 3))
spokes = int(PARAM(lambda: spokes, 5))
spoke_width = float(PARAM(lambda: spoke_width, 3.5))
air = float(PARAM(lambda: air, 1))
arbor_dia = float(PARAM(lambda: arbor_dia, 4))
third_bore = float(PARAM(lambda: third_bore, 3))
seconds_bore = float(PARAM(lambda: seconds_bore, 1.6))
escape_bore = float(PARAM(lambda: escape_bore, 3))
escape_thickness = float(PARAM(lambda: escape_thickness, 3))

# inline-parts: clock_teeth clock_wheels

CENTRE_TEETH = 8 * third_leaves               # eight turns of the third for one of the centre
THIRD_TEETH = 15 * seconds_leaves // 2        # and seven and a half of the seconds: sixty in all
CENTRE = barrel_height + air                  # lower face of the centre wheel, over the barrel
THIRD = CENTRE + thickness + air              # lower face of the third wheel, over the centre wheel
SEAT = THIRD + thickness + air                # where the escape wheel sits, over the third wheel


def wheel(teeth, leaves, z, hub):
    """A crossed-out wheel standing on `z`, cut for the pinion it turns."""
    body = flat(clock_wheel_outline(teeth, module, leaves), thickness, z)
    edge = module * teeth / 2.0 - 2.0 * module - rim_width
    return cut_all(body, crossings(hub, edge, spokes, spoke_width, thickness, z))


def leaves(count, size, driver, low, high):
    """The pinion of an arbor, cut for the wheel of `driver` teeth that turns it."""
    return flat(clock_pinion_outline(count, size, driver), high - low, low)


# The leaves run through the wheel to its upper face, so the two are one piece from the bore out.
def centre_wheel():
    body = wheel(CENTRE_TEETH, third_leaves, CENTRE, pinion_root(centre_leaves, barrel_module, barrel_teeth))
    return drill(body.union(leaves(centre_leaves, barrel_module, barrel_teeth, 0.0, CENTRE + thickness)), arbor_dia)


def third_wheel():
    body = wheel(THIRD_TEETH, seconds_leaves, THIRD, pinion_root(third_leaves, module, CENTRE_TEETH))
    return drill(body.union(leaves(third_leaves, module, CENTRE_TEETH, CENTRE - air / 2.0, THIRD + thickness)), third_bore)


def seconds_pinion():
    body = leaves(seconds_leaves, module, THIRD_TEETH, THIRD - air / 2.0, SEAT)
    return drill(body.union(disc(escape_bore, 0.5 * thickness + air + escape_thickness, SEAT - 0.5 * thickness - air)), seconds_bore)


MAKERS = {"centre_wheel": centre_wheel, "third_wheel": third_wheel, "seconds_pinion": seconds_pinion}
result = MAKERS.get(target_part, centre_wheel)()
