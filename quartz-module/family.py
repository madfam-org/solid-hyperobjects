"""
Quartz Watch Electronics — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What sits between the battery and the motor or the screen. A board with a bed for the crystal, the
chip that halves the crystal's 32,768 beats fifteen times until one is left each second, and the
parts that let a watch charge itself or set itself: a dial made of solar cells, a cell that stores
the charge, a rod that hears the long-wave time signal, a square antenna that hears the
satellites, and the small computer of a connected watch.

Parts:
  - circuit_board: with a bed for the crystal, a place for the chip and tracks between them
  - clock_chip: it counts the crystal down to one beat a second and drives the motor or the screen
  - radio_antenna: a ferrite rod with its winding, for the time signal
  - sky_antenna: a ceramic tile with a metal square on top
  - solar_dial: cells side by side under a see-through dial
  - storage_cell: it keeps the charge for months in the dark
  - watch_computer: the module of a connected watch, with its shield, its aerial and the light that reads the pulse

Model frame: millimetres, every part flat on z = 0 and centred, with its face up. The board's flat
edge looks toward −y, and the crystal's bed lies along it.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write quartz-module`.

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


target_part = str(PARAM(lambda: target_part, "circuit_board"))
board_dia = float(PARAM(lambda: board_dia, 70))
board = float(PARAM(lambda: board, 1.6))
chip_side = float(PARAM(lambda: chip_side, 14))
leads = int(PARAM(lambda: leads, 16))
can_dia = float(PARAM(lambda: can_dia, 8))
rod_dia = float(PARAM(lambda: rod_dia, 7))
rod_long = float(PARAM(lambda: rod_long, 46))
patch_side = float(PARAM(lambda: patch_side, 22))
solar_dia = float(PARAM(lambda: solar_dia, 96))
cells = int(PARAM(lambda: cells, 6))
cell_dia = float(PARAM(lambda: cell_dia, 24))

# inline-parts: clock_wheels

CAN_LONG = min(2.6 * can_dia, 0.55 * board_dia)        # the bed of the crystal
EDGE = -0.4 * board_dia                                # the flat side of the board
CAN_Y = EDGE + 0.7 * can_dia
CHIP_Y = 0.12 * board_dia
HALF_LEADS = leads // 2
LEAD_STEP = 0.86 * chip_side / HALF_LEADS
LEAD = 0.5 * LEAD_STEP
CHIP_WIDE = 0.62 * chip_side                           # the body, across its rows of leads
REACH = 0.22 * chip_side                               # how far the leads stand out


def slab(x, y, wide, long, high, z=0.0):
    return cq.Workplane("XY").box(wide, long, high, centered=(True, True, False)).translate((x, y, z))


def circuit_board():
    body = disc(board_dia, board).cut(slab(0.0, EDGE - board_dia, 2.0 * board_dia, 2.0 * board_dia, 3.0 * board, -board))
    body = body.cut(slab(0.0, CAN_Y, CAN_LONG, 1.06 * can_dia, 3.0 * board, -board))
    raised = 0.25 * board
    for k in range(HALF_LEADS):                        # pads for the chip
        x = LEAD_STEP * (k - (HALF_LEADS - 1) / 2.0)
        for s in (-1.0, 1.0):
            body = body.union(slab(x, CHIP_Y + s * (CHIP_WIDE / 2.0 + 0.8 * REACH), 0.9 * LEAD, 0.7 * REACH, raised + 0.2, board - 0.2))
    low = CAN_Y + 0.75 * can_dia                       # two tracks from the crystal to the chip
    for s in (-1.0, 1.0):
        x = s * LEAD_STEP / 2.0
        top = CHIP_Y - CHIP_WIDE / 2.0 - 0.8 * REACH
        body = body.union(slab(x, (low + top) / 2.0, 0.6 * LEAD, top - low, raised + 0.2, board - 0.2))
        body = body.union(slab(s * (LEAD_STEP + CAN_LONG) / 4.0 + s * 0.15 * LEAD, low, abs(CAN_LONG - LEAD_STEP) / 2.0 + 0.9 * LEAD, 0.9 * LEAD, raised + 0.2, board - 0.2))
    for a in (30.0, 150.0, 90.0):
        body = body.cut(disc(0.05 * board_dia, 3.0 * board, -board, 0.43 * board_dia * math.cos(math.radians(a)), 0.43 * board_dia * math.sin(math.radians(a))))
    return body


def clock_chip():
    high = 0.16 * chip_side
    foot = 0.12 * high + 0.05
    thick = 0.16 * high + 0.1
    body = slab(0.0, 0.0, chip_side, CHIP_WIDE, high, foot).edges("|Z").chamfer(0.03 * chip_side)
    body = body.cut(disc(0.09 * chip_side, high, foot + 0.9 * high, -0.38 * chip_side, -0.3 * CHIP_WIDE))
    y, mid = CHIP_WIDE / 2.0, foot + 0.5 * high
    side = [(y - 0.5, mid), (y - 0.5, mid - thick), (y + 0.35 * REACH, mid - thick), (y + 0.55 * REACH, 0.0), (y + REACH, 0.0), (y + REACH, thick), (y + 0.55 * REACH + 0.8 * thick, thick), (y + 0.35 * REACH + 0.8 * thick, mid)]
    for k in range(HALF_LEADS):
        x = LEAD_STEP * (k - (HALF_LEADS - 1) / 2.0)
        lead = cq.Workplane("YZ").polyline(side).close().extrude(LEAD).translate((x - LEAD / 2.0, 0, 0))
        body = body.union(lead).union(lead.mirror("XZ"))
    return body


def radio_antenna():
    r, half = rod_dia / 2.0, rod_long / 2.0
    wound = 0.62 * rod_long
    count = max(6, int(wound / (0.22 * rod_dia)))
    step = wound / count
    outline = [(0.0, -half), (r, -half), (r, -wound / 2.0 - 0.3 * r), (1.6 * r, -wound / 2.0 - 0.3 * r), (1.6 * r, -wound / 2.0)]
    for k in range(count):                             # one layer of wire, drawn as rings
        z = -wound / 2.0 + step * k
        outline += [(1.2 * r, z), (1.36 * r, z + 0.3 * step), (1.36 * r, z + 0.7 * step)]
    outline += [(1.2 * r, wound / 2.0), (1.6 * r, wound / 2.0), (1.6 * r, wound / 2.0 + 0.3 * r), (r, wound / 2.0 + 0.3 * r), (r, half), (0.0, half)]
    return turned(outline).rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0, 0, 1.6 * r))


def sky_antenna():
    s, high = patch_side, 0.17 * patch_side
    body = slab(0.0, 0.0, s, s, high).edges("|Z").chamfer(0.03 * s)
    p, c = 0.38 * s, 0.09 * s                          # two cut corners make it hear waves that turn
    patch = flat([(-p, -p), (p - c, -p), (p, -p + c), (p, p), (-p + c, p), (-p, p - c)], 0.04 * s + 0.1, high - 0.1)
    pin = disc(0.05 * s, high + 0.2 * s + 0.07 * s, -0.2 * s, 0.12 * s, 0.0)
    return body.union(patch).union(pin)


def solar_dial():
    r, base = solar_dia / 2.0, 0.012 * solar_dia + 0.4
    body = disc(solar_dia, base)
    gap = 0.012 * solar_dia
    if cells == 1:
        body = body.union(disc(solar_dia - 2.0 * gap, 0.5 * base, base - 0.1))
    else:
        for k in range(cells):
            a, half = 360.0 * k / cells + 90.0, 180.0 / cells
            near = 0.09 * solar_dia
            lean = math.degrees(math.asin(gap / 2.0 / near))
            body = body.union(sector(near, r - gap, a - half + lean, a + half - lean, 0.5 * base, base - 0.1))
    return drill(body, 0.09 * solar_dia)


def storage_cell():
    r, high = cell_dia / 2.0, 0.24 * cell_dia
    body = turned([(0.0, 0.0), (r - 0.06 * cell_dia, 0.0), (r, 0.06 * cell_dia), (r, 0.8 * high), (0.86 * r, 0.8 * high), (0.86 * r, high), (0.0, high)])
    thick, wide = max(0.4, 0.02 * cell_dia), 0.22 * cell_dia
    body = body.union(slab(0.75 * r, 0.0, 1.5 * r, wide, thick, high - 0.05)).union(slab(-0.75 * r, 0.0, 1.5 * r, wide, thick, 0.05 - thick))
    return body.translate((0, 0, thick - 0.05))


def watch_computer():
    d, base = 0.8 * board_dia, board
    can = 0.42 * d
    body = disc(d, base).union(slab(0.0, 0.06 * d, can, can, 0.1 * d + 0.1, base - 0.1).edges("|Z").fillet(0.06 * can))
    ring = tube(0.95 * d, 0.9 * d, 0.35 * base + 0.1, base - 0.1)       # the aerial runs along the edge, and stops short of closing
    body = body.union(ring.cut(slab(0.0, 0.5 * d, 0.12 * d, 0.3 * d, 3.0 * base, 0.0)))
    for x in (-0.11 * d, 0.0, 0.11 * d):               # two lights and an eye, on the side of the skin
        body = body.union(disc(0.07 * d, 0.6 * base + 0.1, -0.6 * base, x, -0.3 * d))
    return body.union(slab(0.0, -0.36 * d, 0.3 * d, 0.08 * d, 0.05 * d + 0.1, base - 0.1)).translate((0, 0, 0.6 * base))


MAKERS = {"circuit_board": circuit_board, "clock_chip": clock_chip, "radio_antenna": radio_antenna, "sky_antenna": sky_antenna, "solar_dial": solar_dial, "storage_cell": storage_cell, "watch_computer": watch_computer}
result = MAKERS.get(target_part, circuit_board)()
