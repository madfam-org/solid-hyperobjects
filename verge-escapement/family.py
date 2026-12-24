"""
Verge Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The first mechanical escapement, the one that drove clocks for four centuries: a crown wheel whose
teeth stand up like a saw's, and a staff, the verge, with two flags that catch them in turn on
opposite sides of the wheel. It carries a foliot, a bar with a weight at each end that is moved
along its notches to make the clock run faster or slower. The length of the flags is computed from
the wheel, the angle between them and the drop.

Parts:
  - crown_wheel: the escape wheel, with its teeth standing along the axis
  - verge: the staff with its two flags, and a square on which the foliot sits
  - foliot: the bar, notched along the top, with its square hole
  - weight: one of the two weights that hang from the notches

Model frame: millimetres. The crown wheel's axis is z, its floor stands on z = 0 and its teeth
point to +z. The verge's axis is z too, with the middle of the lower flag at z = 0, that flag
pointing to +x and the foliot's square at the top. The foliot lies flat on z = 0 with its hole at
the origin and its bar along x; the weight hangs along -z from its hook.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write verge-escapement`.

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


target_part = str(PARAM(lambda: target_part, "crown_wheel"))
teeth = int(PARAM(lambda: teeth, 13))
wheel_dia = float(PARAM(lambda: wheel_dia, 70))
wall = float(PARAM(lambda: wall, 3))
tooth_height = float(PARAM(lambda: tooth_height, 10))
band = float(PARAM(lambda: band, 5))
staff_dia = float(PARAM(lambda: staff_dia, 4))
flag_angle = float(PARAM(lambda: flag_angle, 100))
drop = float(PARAM(lambda: drop, 0.6))
flag_width = float(PARAM(lambda: flag_width, 8))
bar_length = float(PARAM(lambda: bar_length, 130))
notches = int(PARAM(lambda: notches, 7))
weight_dia = float(PARAM(lambda: weight_dia, 14))
hub_dia = float(PARAM(lambda: hub_dia, 12))
bore = float(PARAM(lambda: bore, 4))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_wheels

RING = (wheel_dia - wall) / 2.0               # radius at the middle of the teeth
PITCH = 2.0 * math.pi * RING / teeth
ABOVE = staff_dia / 2.0 + 0.4                 # the verge's axis above the tips
SQUARE = 0.68 * staff_dia                     # the square the foliot sits on
BAR = max(6.0, 1.2 * staff_dia + 3.0)         # width of the foliot's bar


def flag_length():
    """Length of a flag from the verge's axis, found from the drop.

    A tooth leaves a flag where its tip reaches the flag's end. The other flag, `flag_angle`
    behind, must then stand `drop` in front of the tooth half a pitch away on the far side."""
    def free(length):
        leave = math.sqrt(length * length - ABOVE * ABOVE)
        other = math.radians(flag_angle) - math.acos(ABOVE / length)
        return ABOVE * math.tan(other) - leave + PITCH / 2.0
    low, high = 1.02 * ABOVE, ABOVE + PITCH
    for _ in range(60):
        middle = (low + high) / 2.0
        if free(middle) > drop:
            low = middle
        else:
            high = middle
    return low


def gap_points():
    """What is cut away between two tips: an almost upright face, and a hollow back to the next tip.

    The back is hollow because the flag comes down close behind each tooth it lets go."""
    height, land = band + tooth_height, min(0.1 * PITCH, 1.2)
    lean, foot = 0.18 * tooth_height, 0.42 * PITCH
    back = [(PITCH - (PITCH - foot) * (1.0 - k / 6.0) ** 2.2, band + tooth_height * k / 6.0) for k in range(7)]
    return [(land, height + 1.0), (land, height), (land + lean, band)] + back + [(PITCH, height + 1.0)]


def flag_points(side):
    """A flag seen along the staff, pointing to +x; its body lies on the `side` of the pushing face, thinned toward the end."""
    length, blade = flag_length(), min(thickness, 0.5 * staff_dia)
    return [(0, 0), (length, 0), (length, side * 0.3 * blade), (0.5 * length, side * blade), (0, side * blade)]


def crown_wheel():
    floor = disc(wheel_dia, thickness)
    floor = cut_all(floor, crossings(hub_dia / 2.0 + 1.0, wheel_dia / 2.0 - wall - 1.0, 4, 0.28 * hub_dia + 1.5, thickness))
    height = band + tooth_height
    ring = tube(wheel_dia, wheel_dia - 2.0 * wall, height)
    outline = gap_points()
    for k in range(teeth):
        gap = (cq.Workplane("XZ").polyline(outline).close()
               .extrude(4.0 * wall + 0.3 * wheel_dia).translate((0, wheel_dia / 2.0 + 2.0 * wall + 0.15 * wheel_dia, 0)))
        gap = gap.intersect(cq.Workplane("XY").box(2.0 * PITCH + 4.0, 3.0 * wall + 2.0, 3.0 * height, centered=(True, True, True)).translate((0, RING, 0)))
        ring = ring.cut(gap.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / teeth))
    return drill(floor.union(ring), bore)


def verge():
    span = 2.0 * RING
    end = flag_width / 2.0 + 1.5 * staff_dia
    staff = arbor([(0.5 * staff_dia, staff_dia), (staff_dia, span + 2.0 * end)], -end - staff_dia)
    top = span + end
    staff = staff.union(cq.Workplane("XY").rect(SQUARE, SQUARE).extrude(1.5 * thickness + 1.0).translate((0, 0, top - 0.5)))
    staff = staff.union(disc(0.5 * staff_dia, staff_dia, top + 1.5 * thickness))
    lower = flat(flag_points(1), flag_width, -flag_width / 2.0)
    upper = flat(flag_points(-1), flag_width, span - flag_width / 2.0).rotate((0, 0, 0), (0, 0, 1), -flag_angle)
    return staff.union(lower).union(upper)


def foliot():
    half = bar_length / 2.0
    step = (half - BAR - 5.0) / notches
    top = [(half, BAR / 2.0)]
    for k in range(notches):
        x = half - 3.0 - k * step
        top += [(x, BAR / 2.0), (x - 1.0, BAR / 2.0 - 1.6), (x - 2.0, BAR / 2.0)]
    outline = [(-x, y) for x, y in top] + [(-half, -BAR / 2.0), (half, -BAR / 2.0)]
    body = flat(outline[:len(top)] + [(-3.0, BAR / 2.0), (3.0, BAR / 2.0)] + list(reversed(top)) + [(half, -BAR / 2.0), (-half, -BAR / 2.0)], thickness)
    body = body.union(disc(1.5 * BAR, thickness))
    return body.cut(cq.Workplane("XY").rect(SQUARE + 0.3, SQUARE + 0.3).extrude(thickness + 2.0).translate((0, 0, -1.0)))


def weight():
    tall = 1.3 * weight_dia
    bob = turned([(0.0, -tall), (weight_dia / 2.0, -tall), (weight_dia / 2.0, -0.18 * tall), (0.16 * weight_dia, 0.0), (0.0, 0.0)])
    inner = BAR + 1.0
    hook = (cq.Workplane("XZ").rect(thickness + 4.0, inner + 4.0).extrude(1.8).translate((0, 0.9, inner / 2.0 + 1.0))
            .cut(cq.Workplane("XZ").rect(thickness + 0.8, inner).extrude(6.0).translate((0, 3.0, inner / 2.0 + 1.0))))
    # Open on one side, so that it lifts over the bar.
    return bob.union(hook.cut(cq.Workplane("XY").box(4.0, 6.0, inner * 0.72).translate((thickness / 2.0 + 1.4, 0, 1.0 + inner * 0.42))))


MAKERS = {"crown_wheel": crown_wheel, "verge": verge, "foliot": foliot, "weight": weight}
result = MAKERS.get(target_part, crown_wheel)()
