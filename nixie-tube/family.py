"""
Nixie Tube — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A glass tube with ten figures of wire, one behind the other, in a little neon gas. The figure that
is given a current glows orange along its own shape, and the rest stay dark. This is a model to
take apart and look at: its parts are the glass, the figures, the grid in front of them and the
base with its pins.

Parts:
  - tube_figure: one number with its lead
  - tube_grid: stands in front and behind; the current comes from it
  - tube_base: a slot for every lead, and the pins
  - tube_glass: closed at the top, with the tip where the air was drawn out

Model frame: millimetres, the tube upright: +z up, the viewer on the -y side, the top of the base
on z = 0. The base, the glass and the grid stand where they work; the figure stands in the place
that belongs to it.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write nixie-tube`.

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


target_part = str(PARAM(lambda: target_part, "tube_figure"))
figure = int(PARAM(lambda: figure, 5))
figure_size = float(PARAM(lambda: figure_size, 30))
wire = float(PARAM(lambda: wire, 1))
between = float(PARAM(lambda: between, 1.2))
tube_dia = float(PARAM(lambda: tube_dia, 44))
wall = float(PARAM(lambda: wall, 1.2))
base_height = float(PARAM(lambda: base_height, 8))
pin_dia = float(PARAM(lambda: pin_dia, 1.6))
pin_length = float(PARAM(lambda: pin_length, 7))

# inline-parts: clock_wheels clock_marks

ORDER = (1, 0, 2, 9, 3, 4, 8, 5, 7, 6)                 # from front to back
EVERY = wire + between
INSIDE = tube_dia / 2.0 - wall
LIFT = 0.28 * figure_size                              # the foot of the figures over the base
TALL = 0.74 * figure_size                              # what a figure measures
CROWN = LIFT + TALL + 0.16 * figure_size               # where the glass begins to close
LEAD = max(1.2 * wire, 1.0)
DEEP = min(0.6 * base_height, 0.5 * base_height + 1.0)  # how far a lead goes into the base


def place(figure_):
    """(distance behind the tube's middle, place of the lead from side to side)."""
    k = ORDER.index(figure_)
    return ((k - 4.5) * EVERY, (k % 5 - 2.0) * 0.11 * figure_size)


def upright(plate, y):
    """A flat piece drawn on the xy plane, stood up facing the viewer, its front face at `y`."""
    return plate.rotate((0, 0, 0), (1, 0, 0), 90.0).translate((0, y + wire, 0))


def bar(x0, x1, z0, z1):
    return cq.Workplane("XY").rect(x1 - x0, z1 - z0).extrude(wire).translate(((x0 + x1) / 2.0, (z0 + z1) / 2.0, 0))


def tube_figure():
    y, x = place(figure)
    text = cq.Workplane("XY").text(str(figure), figure_size, wire, font=DIAL_FONT, combine=False)
    box = text.val().BoundingBox()
    text = text.translate((-(box.xmin + box.xmax) / 2.0, LIFT - box.ymin, 0))
    half = (box.xmax - box.xmin) / 2.0
    low = LIFT - 0.4 * LEAD
    body = text.union(bar(min(-half, x) - 0.3, max(half, x) + 0.3, low, low + 0.9 * LEAD))
    body = body.union(bar(x - LEAD / 2.0, x + LEAD / 2.0, -DEEP, low + 0.2))
    return upright(body, y - wire / 2.0)


GRID = 6.6 * EVERY                                     # from the middle to each grid
GRID_HALF = min(0.36 * figure_size, math.sqrt(max(1.0, (INSIDE - 0.8) ** 2 - (GRID + wire) ** 2)))


def tube_grid():
    """Two gratings joined by a bar over the figures, with a leg in front and one behind."""
    low, high = LIFT - 0.06 * figure_size, LIFT + TALL + 0.06 * figure_size
    edge = max(1.0, 1.1 * wire)
    face = bar(-GRID_HALF, GRID_HALF, low, high)
    columns, rows_ = 4, 6
    wide, tall = (2.0 * GRID_HALF - edge) / columns, (high - low - edge) / rows_
    holes = None
    for i in range(columns):
        for j in range(rows_):
            hole = cq.Workplane("XY").rect(wide - edge, tall - edge).extrude(wire + 2.0).translate((-GRID_HALF + edge / 2.0 + wide * (i + 0.5), low + edge / 2.0 + tall * (j + 0.5), -1.0))
            holes = hole if holes is None else holes.add(hole)
    face = face.cut(holes).union(bar(-LEAD / 2.0, LEAD / 2.0, -DEEP, low + 0.5 * edge))
    front, back = upright(face, -GRID - wire / 2.0), upright(face, GRID - wire / 2.0)
    bridge = cq.Workplane("XY").rect(2.0 * edge, 2.0 * GRID + wire).extrude(edge).translate((0, 0, high - 0.5 * edge))
    return front.union(back).union(bridge)


def tube_base():
    body = disc(tube_dia + 2.0 * wall, 0.45 * base_height, -base_height).union(disc(2.0 * INSIDE - 0.4, base_height, -base_height))
    slots = None
    for k in range(10):
        y, x = place(k)
        slot = cq.Workplane("XY").rect(LEAD + 0.3, wire + 0.3).extrude(DEEP + 1.0).translate((x, y, -DEEP - 0.3))
        slots = slot if slots is None else slots.add(slot)
    for y in (-GRID, GRID):
        slots = slots.add(cq.Workplane("XY").rect(LEAD + 0.3, wire + 0.3).extrude(DEEP + 1.0).translate((0, y, -DEEP - 0.3)))
    body = body.cut(slots)
    ring = INSIDE - 1.2 * pin_dia
    pins = None
    for k in range(11):
        a = 2.0 * math.pi * (k + 1.0) / 12.0 - math.pi / 2.0        # the gap shows how to plug it
        pin = disc(pin_dia, pin_length + 0.5, -base_height - pin_length, ring * math.cos(a), ring * math.sin(a))
        pins = pin if pins is None else pins.add(pin)
    return body.union(pins)


def tube_glass():
    r, inner = tube_dia / 2.0, INSIDE
    low = -0.55 * base_height + 0.05
    dome = 0.55 * r
    outer = [(r, low), (r, CROWN)] + [(r * math.cos(a), CROWN + dome * math.sin(a)) for a in (math.radians(9.0 * i) for i in range(1, 10))]
    tip = CROWN + dome
    outer += [(0.12 * r, tip + 0.1 * r), (0.06 * r, tip + 0.22 * r), (0.0, tip + 0.22 * r)]
    under = [(0.0, tip - wall), (0.05 * r, tip - wall)] + [(inner * math.cos(a), CROWN + (dome - wall) * math.sin(a)) for a in (math.radians(9.0 * i) for i in range(9, 0, -1))] + [(inner, CROWN), (inner, low)]
    return turned(outer + under)


MAKERS = {"tube_figure": tube_figure, "tube_grid": tube_grid, "tube_base": tube_base, "tube_glass": tube_glass}
result = MAKERS.get(target_part, tube_figure)()
