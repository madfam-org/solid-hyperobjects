"""
Flip Display — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Numbers printed in halves on hinged leaves. A drum carries the leaves round. The edge of a window
holds the front leaf upright by its tip; the drum lowers its hinge a little each minute until the
tip slips out, and the leaf falls and shows the next number in one instant.

Parts:
  - flip_drum: two rims with a hole for every hinge
  - flip_leaf: the upper half of one number in front, the lower half of the next behind
  - flip_frame: the axle's two cheeks, and the window whose upper edge holds the leaves

Model frame: millimetres, +z toward the viewer, +y up: the drum's axle runs along x through the
origin. The leaf is drawn upright with its hinge along x through the origin; move it by half the
hinge circle toward the viewer to put it on the drum. The frame is drawn round the drum.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write flip-display`.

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


target_part = str(PARAM(lambda: target_part, "flip_drum"))
leaves = int(PARAM(lambda: leaves, 12))
first = int(PARAM(lambda: first, 1))
figure = int(PARAM(lambda: figure, 7))
leaf_width = float(PARAM(lambda: leaf_width, 44))
leaf_height = float(PARAM(lambda: leaf_height, 32))
leaf_thick = float(PARAM(lambda: leaf_thick, 1))
figure_size = float(PARAM(lambda: figure_size, 40))
relief = float(PARAM(lambda: relief, 0.4))
hinge_dia = float(PARAM(lambda: hinge_dia, 48))
pin_dia = float(PARAM(lambda: pin_dia, 2))
thickness = float(PARAM(lambda: thickness, 3))
bore = float(PARAM(lambda: bore, 6))
play = float(PARAM(lambda: play, 0.4))

# inline-parts: clock_wheels clock_marks

R = hinge_dia / 2.0
STEP = 360.0 / leaves
BODY = leaf_width - 2.0 * play                         # width of a leaf
CHEEK = leaf_width / 2.0 + thickness + 1.0             # inner face of the frame's cheeks
HELD = R * math.sin(math.radians(0.35 * STEP))         # how much of the tip the window's edge covers
OUTER = R + 0.5 * (pin_dia + play) + max(1.0, 0.4 * thickness)     # radius of the rims
EDGE = R + leaf_thick / 2.0 + relief + 0.3             # where the tip of the upright leaf leans
FRONT = OUTER + 0.6                                    # inner face of the window


def along(diameter, start, stop, y=0.0, z=0.0):
    """A round bar along x."""
    return cq.Workplane("YZ").workplane(offset=start).center(y, z).circle(diameter / 2.0).extrude(stop - start)


def flip_drum():
    half = leaf_width / 2.0
    core = max(1.5 * bore, bore + 3.0)
    body = along(core, -half - 0.5, half + 0.5)
    for start in (-half - thickness, half):
        body = body.union(along(2.0 * OUTER, start, start + thickness))
    holes = None
    for k in range(leaves):
        a = math.radians(STEP * k)
        hole = along(pin_dia + play, -half - thickness - 1.0, half + thickness + 1.0, R * math.sin(a), R * math.cos(a))
        holes = hole if holes is None else holes.add(hole)
    return body.cut(holes).cut(along(bore, -half - thickness - 1.0, half + thickness + 1.0))


def half_figure(number, upper):
    """Half of a number, raised toward the viewer, cut a little short of the hinge."""
    text = cq.Workplane("XY").text(str(number), figure_size, relief + 0.1, font=DIAL_FONT, kind="bold", combine=False).translate((0, 0, leaf_thick / 2.0 - 0.1))
    gap = pin_dia / 2.0 + 0.3
    keep = cq.Workplane("XY").rect(BODY - 1.0, leaf_height - gap - 0.6).extrude(leaf_thick + 4.0).translate((0, (leaf_height + gap - 0.6) / 2.0 * (1.0 if upper else -1.0), -1.0))
    return text.intersect(keep)


def flip_leaf():
    """Upright, as it waits in the window."""
    low = pin_dia / 2.0 + 0.2
    body = cq.Workplane("XY").rect(BODY, leaf_height - low).extrude(leaf_thick).translate((0, (leaf_height + low) / 2.0, -leaf_thick / 2.0))
    neck = max(1.5, 0.12 * BODY)
    pin = leaf_width / 2.0 + thickness - 0.3
    for side in (-1.0, 1.0):
        inner = BODY / 2.0 - neck
        ends = sorted((side * inner, side * pin))
        body = body.union(along(pin_dia, ends[0], ends[1]))
        body = body.union(cq.Workplane("XY").rect(neck, low + 1.0).extrude(0.8 * leaf_thick).translate((side * (BODY / 2.0 - neck / 2.0), (low + 1.0) / 2.0, -0.4 * leaf_thick)))
    after = figure + 1 if figure + 1 < leaves + first else first
    body = body.union(half_figure(figure, True))
    return body.union(half_figure(after, False).rotate((0, 0, 0), (1, 0, 0), 180.0))


def flip_frame():
    top = leaf_height + HELD
    back, low, high = -R - 2.0 * thickness - pin_dia, -leaf_height - 2.0, top + 0.22 * leaf_height + 3.0
    wide = 2.0 * (CHEEK + thickness)
    face = cq.Workplane("XY").rect(wide, high - low + thickness).extrude(thickness).translate((0, (high + low - thickness) / 2.0, FRONT))
    window = cq.Workplane("XY").rect(leaf_width + 0.6, top - low).extrude(thickness + 2.0).translate((0, (top + low) / 2.0, FRONT - 1.0))
    body = face.cut(window)
    lip = cq.Workplane("XY").rect(leaf_width - 1.0, thickness).extrude(FRONT + 0.5 - EDGE).translate((0, top + thickness / 2.0, EDGE))
    body = body.union(lip)                             # it reaches back between the rims, to the leaves
    reach = R + pin_dia + play + 1.5
    for side in (-1.0, 1.0):
        start = CHEEK if side > 0 else -CHEEK - thickness
        cheek = cq.Workplane("YZ").workplane(offset=start).center(0.0, (FRONT + 0.5 + back) / 2.0).rect(2.0 * min(reach, leaf_height), FRONT + 0.5 - back).extrude(thickness)
        body = body.union(cheek)
    body = body.cut(along(bore + play, -wide, wide))
    return body.cut(along(max(2.0, 0.5 * bore), -wide, wide, 0.0, back + max(2.0, 0.5 * bore)))


MAKERS = {"flip_drum": flip_drum, "flip_leaf": flip_leaf, "flip_frame": flip_frame}
result = MAKERS.get(target_part, flip_drum)()
