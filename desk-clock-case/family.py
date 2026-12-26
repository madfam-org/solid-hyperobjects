"""
Desk clock case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Cases for clocks that show their time in figures. A rounded box with a window, a row of buttons
and a snooze bar on top holds a lit display or a flip clock; a low box with a row of round
openings holds glowing tubes.

Parts:
  - shell: open behind; window, buttons and knob cut in
  - window: glued in from inside
  - back_plate: with vents, a way out for the cable and four screws
  - push_button: its flange keeps it in
  - snooze_bar: wide, to be found in the dark
  - set_knob: for a flip clock, at the side
  - tube_box: low, with one opening for each tube
  - tube_floor: closes it from below

Model frame: millimetres, +y up and +z toward the viewer, the display's face in the plane z = 0
behind the middle of the window. The first button from the left is drawn. The tube box has its own
origin on its upper face, in the middle of the row

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write desk-clock-case`.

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


target_part = str(PARAM(lambda: target_part, "shell"))
view_wide = float(PARAM(lambda: view_wide, 130))
view_high = float(PARAM(lambda: view_high, 46))
pane = float(PARAM(lambda: pane, 2))
border = float(PARAM(lambda: border, 16))
front = float(PARAM(lambda: front, 8))
deep = float(PARAM(lambda: deep, 60))
wall = float(PARAM(lambda: wall, 2.5))
buttons = int(PARAM(lambda: buttons, 4))
press = float(PARAM(lambda: press, 2))
tubes = int(PARAM(lambda: tubes, 4))
tube_dia = float(PARAM(lambda: tube_dia, 47))
box_high = float(PARAM(lambda: box_high, 34))
play = float(PARAM(lambda: play, 0.4))

# inline-parts: clock_teeth clock_wheels clock_drives clock_bars clock_cases

W, H = view_wide / 2.0 + border, view_high / 2.0 + border       # half the case's outer size
INSIDE = front + pane                         # inner face of the front wall
FACE = INSIDE + wall                          # and its outer face
REAR = -deep
ROUND = 0.5 * border                          # of the corners
POST = 2.0 * wall + 2.0                       # diameter of the screw posts
SCREW = 0.45 * POST
AT = (W - wall - 0.45 * POST, H - wall - 0.45 * POST)
KEY = 8.0                                     # side of a button
ROW = REAR + 0.36 * (INSIDE - REAR)           # the buttons stand here
BAR = REAR + 0.72 * (INSIDE - REAR)           # and the bar here
BAR_WIDE = min(0.6 * view_wide, 2.0 * AT[0] - POST - 8.0)
BAR_DEEP = 0.2 * (INSIDE - REAR)
STEP = min(18.0, (2.0 * AT[0] - POST - 6.0 - KEY) / max(1, buttons - 1))      # from button to button
KNOB = 0.36 * min(H, 0.5 * deep)              # radius of the knob
KNOB_Z = REAR + 0.4 * (INSIDE - REAR)

SPAN = tube_dia + 2.0 * play + 2.0 * wall     # from tube to tube
TW, TD = tubes * SPAN / 2.0 + wall, SPAN / 2.0 + 2.0 * wall     # half the tube box


def upward(body):
    """From z up to y up."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def shell():
    body = rounded(W, H, ROUND, (REAR, FACE)).cut(rounded(W - wall, H - wall, max(0.6, ROUND - wall), (REAR - 1.0, INSIDE)))
    for x in (-AT[0], AT[0]):
        for y in (-AT[1], AT[1]):
            body = body.union(disc(POST, INSIDE - REAR - wall - play + 0.5, REAR + wall + play, x, y)).cut(disc(SCREW, 0.6 * deep, REAR, x, y))
    body = body.cut(slab((-view_wide / 2.0, view_wide / 2.0), (-view_high / 2.0, view_high / 2.0), (INSIDE - 1.0, FACE + 1.0)))
    top = (H - wall - 1.0, H + 1.0)
    for k in range(buttons):
        x = (k - (buttons - 1) / 2.0) * STEP
        body = body.cut(slab((x - KEY / 2.0 - play, x + KEY / 2.0 + play), top, (ROW - KEY / 2.0 - play, ROW + KEY / 2.0 + play)))
    body = body.cut(slab((-BAR_WIDE / 2.0 - play, BAR_WIDE / 2.0 + play), top, (BAR - BAR_DEEP / 2.0 - play, BAR + BAR_DEEP / 2.0 + play)))
    body = body.cut(cq.Workplane("YZ").circle(0.3 * KNOB + play).extrude(3.0 * wall).translate((W - 2.0 * wall, 0, KNOB_Z)))
    for x in (-0.7 * W, 0.7 * W):                       # feet
        body = body.union(slab((x - 0.1 * W, x + 0.1 * W), (-H - wall, -H + 0.5), (REAR + 0.1 * deep, INSIDE - 0.1 * deep)))
    return body


def window():
    a, b = view_wide / 2.0 + 4.0, view_high / 2.0 + 4.0
    return slab((-a, a), (-b, b), (front, INSIDE - 0.05))


def back_plate():
    body = rounded(W - wall - play, H - wall - play, max(0.5, ROUND - wall - play), (REAR, REAR + wall))
    for x in (-AT[0], AT[0]):
        for y in (-AT[1], AT[1]):
            body = drill(body, SCREW + 2.0 * play, x, y)
    n = max(2, int(0.9 * H / (3.0 * wall)))
    for k in range(n):
        y = 0.1 * H + 0.6 * H * k / n
        body = body.cut(slab((-0.45 * W, 0.45 * W), (y - 0.5 * wall, y + 0.5 * wall), (REAR - 1.0, REAR + wall + 1.0)))
    return body.cut(slab((-0.6 * W, -0.6 * W + 6.0), (-H, -H + wall + 7.0), (REAR - 1.0, REAR + wall + 1.0)))


def cap(half_x, half_z, x, z):
    """A key that stands out over the case by its travel and a little more, with a flange below."""
    low = H - wall - 0.1 - 0.6 * wall
    body = slab((x - half_x, x + half_x), (low, H + press + 1.0), (z - half_z, z + half_z)).edges("|Y").fillet(0.24 * min(half_x, half_z))
    f = 1.0 + 2.0 * play
    return body.union(slab((x - half_x - f, x + half_x + f), (low, low + 0.6 * wall), (z - half_z - f, z + half_z + f))).union(slab((x - 1.2, x + 1.2), (low - 1.0, low + 0.2), (z - 1.2, z + 1.2)))


def push_button():
    return cap(KEY / 2.0, KEY / 2.0, -(buttons - 1) / 2.0 * STEP, ROW)


def snooze_bar():
    return cap(BAR_WIDE / 2.0, BAR_DEEP / 2.0, 0.0, BAR)


def set_knob():
    r = 0.3 * KNOB
    body = knurled(2.0 * KNOB, 0.7 * KNOB, 20, 0.06 * KNOB, 0.0).union(disc(2.0 * r, 0.3 + 3.0 * wall, -0.3 - 3.0 * wall)).cut(disc(0.9 * r, 3.0 * wall, -0.31 - 3.0 * wall))
    return body.rotate((0, 0, 0), (0, 1, 0), 90.0).translate((W + 0.3, 0, KNOB_Z))


def tube_posts():
    return [(sx * (TW - wall - 0.45 * POST), sy * (TD - wall - 0.45 * POST)) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]


def tube_box():
    round_ = 0.8 * wall + 1.0
    body = rounded(TW, TD, round_, (-box_high, 0.0)).cut(slab((-TW + wall, TW - wall), (-TD + wall, TD - wall), (-box_high - 1.0, -wall)))
    for x, y in tube_posts():
        body = body.union(disc(POST, box_high - 1.5 * wall - play, -box_high + wall + play, x, y)).cut(disc(SCREW, 0.5 * box_high, -box_high, x, y))
    for k in range(tubes):
        x = (k - (tubes - 1) / 2.0) * SPAN
        body = drill(body, tube_dia + 2.0 * play, x)
        body = body.union(tube(tube_dia + 2.0 * play + 1.6 * wall, tube_dia + 2.0 * play, 0.8 * wall, -0.2).translate((x, 0, 0)))
    return upward(body)


def tube_floor():
    z = -box_high
    body = slab((-TW + wall + play, TW - wall - play), (-TD + wall + play, TD - wall - play), (z, z + wall))
    for x, y in tube_posts():
        body = drill(body, SCREW + 2.0 * play, x, y)
    return upward(body)


MAKERS = {"shell": shell, "window": window, "back_plate": back_plate, "push_button": push_button, "snooze_bar": snooze_bar, "set_knob": set_knob, "tube_box": tube_box, "tube_floor": tube_floor}
result = MAKERS.get(target_part, shell)()
