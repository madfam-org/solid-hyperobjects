"""
Segment Display — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

One digit of a seven-segment display, as a model to look at and to touch: the segments that make
the figure stand up from the plate and the others lie low. Three modes: the whole digit, one
segment by itself, and the bare plate. A segment is drawn where it belongs in the digit, so seven
of them and a plate make a digit with no offsets, each one a part that can be lit by itself.

Model frame: millimetres, the origin at the middle of the digit on the plate's front face, +z
toward the viewer, +y up. Segments are numbered clockwise from the top (1 to 6), the middle is 7:
the letters a to g.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "digit"))
figure = int(PARAM(lambda: figure, 2))
segment_number = int(PARAM(lambda: segment_number, 1))
digit_height = float(PARAM(lambda: digit_height, 60.0))
digit_width = float(PARAM(lambda: digit_width, 34.0))
stroke = float(PARAM(lambda: stroke, 8.0))
gap = float(PARAM(lambda: gap, 1.0))
segment_height = float(PARAM(lambda: segment_height, 3.0))
rest_height = float(PARAM(lambda: rest_height, 0.6))
margin = float(PARAM(lambda: margin, 8.0))
plate_thickness = float(PARAM(lambda: plate_thickness, 2.0))

# Which segments make each figure, in the order 1 to 7 (a to g).
FIGURES = {
    0: (1, 1, 1, 1, 1, 1, 0), 1: (0, 1, 1, 0, 0, 0, 0), 2: (1, 1, 0, 1, 1, 0, 1),
    3: (1, 1, 1, 1, 0, 0, 1), 4: (0, 1, 1, 0, 0, 1, 1), 5: (1, 0, 1, 1, 0, 1, 1),
    6: (1, 0, 1, 1, 1, 1, 1), 7: (1, 1, 1, 0, 0, 0, 0), 8: (1, 1, 1, 1, 1, 1, 1),
    9: (1, 1, 1, 1, 0, 1, 1),
}

x = (digit_width - stroke) / 2.0   # centre line of the upright segments
y = (digit_height - stroke) / 2.0  # centre line of the top and bottom segments
tip = gap * 0.70711                # two pointed ends this far from a corner are `gap` apart
CENTRES = [(0, y, 0), (x, y / 2, 1), (x, -y / 2, 1), (0, -y, 0), (-x, -y / 2, 1), (-x, y / 2, 1), (0, 0, 0)]


def segment(number, height, sink=0.0):
    """Segment `number` in its place, rising `height` from the plate's face."""
    cx, cy, upright = CENTRES[number - 1]
    reach = (y / 2.0 if upright else x) - tip
    half = stroke / 2.0
    outline = [(-reach, 0), (-reach + half, -half), (reach - half, -half),
               (reach, 0), (reach - half, half), (-reach + half, half)]
    if upright:
        outline = [(-b, a) for a, b in outline]
    return (
        cq.Workplane("XY")
        .polyline([(cx + a, cy + b) for a, b in outline])
        .close()
        .extrude(height + sink)
        .translate((0, 0, -sink))
    )


def plate():
    return (
        cq.Workplane("XY")
        .box(digit_width + 2 * margin, digit_height + 2 * margin, plate_thickness)
        .translate((0, 0, -plate_thickness / 2.0))
    )


if target_part == "segment":
    result = segment(segment_number, segment_height)
elif target_part == "plate":
    result = plate()
else:
    result = plate()
    for number, shown in enumerate(FIGURES[figure], start=1):
        result = result.union(
            segment(number, segment_height if shown else rest_height, plate_thickness / 2.0))
