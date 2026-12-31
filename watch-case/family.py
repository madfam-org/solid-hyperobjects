"""
Watch case — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The body of a watch, round or rectangular, that keeps water out: a middle with lugs, a glass on a
gasket, a back that screws in or is held by four screws, and the rings that seal it. It takes the
dial from behind, against a ledge, with room above for the hands and below for the movement.

Parts:
  - round_case: with lugs, a thread for the back and holes for crown, buttons and valve
  - screw_back: six notches for the key
  - back_seal: lies in the back's groove
  - round_glass: pressed into its gasket
  - glass_seal: under and around the glass
  - square_case: for a digital watch, with four buttons
  - square_back: four screws, one gasket
  - square_seal: runs inside the screws
  - square_glass: cemented into its recess
  - spring_bar: holds the strap between the lugs

Model frame: millimetres, +z toward the viewer, the dial's underside in the plane z = 0 with its
middle at the origin, twelve o'clock on +y, the crown on +x

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write watch-case`.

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


target_part = str(PARAM(lambda: target_part, "round_case"))
case_dia = float(PARAM(lambda: case_dia, 172))
dial_dia = float(PARAM(lambda: dial_dia, 120))
square_wide = float(PARAM(lambda: square_wide, 150))
square_long = float(PARAM(lambda: square_long, 176))
below = float(PARAM(lambda: below, 44))
above = float(PARAM(lambda: above, 14))
dial_thick = float(PARAM(lambda: dial_thick, 2.8))
stem_down = float(PARAM(lambda: stem_down, 18))
tube_dia = float(PARAM(lambda: tube_dia, 14))
button_dia = float(PARAM(lambda: button_dia, 8))
buttons = int(PARAM(lambda: buttons, 0))
valve_dia = float(PARAM(lambda: valve_dia, 0))
pitch = float(PARAM(lambda: pitch, 4))
glass = float(PARAM(lambda: glass, 6))
seal = float(PARAM(lambda: seal, 2.4))
back = float(PARAM(lambda: back, 5))
screw_dia = float(PARAM(lambda: screw_dia, 3))
play = float(PARAM(lambda: play, 0.25))
strap_width = float(PARAM(lambda: strap_width, 88))
lug = float(PARAM(lambda: lug, 12))
bar_dia = float(PARAM(lambda: bar_dia, 6))

# inline-parts: clock_wheels clock_bars clock_cases

R = case_dia / 2.0
BORE = dial_dia / 2.0 + play                  # where dial and movement go in
OPEN = 0.46 * dial_dia                        # the opening in front of the dial
LEDGE = dial_thick + 0.1                      # underside of the ledge
SEAT = dial_thick + above                     # where the glass's gasket lies
GLASS = OPEN + 0.02 * dial_dia + 1.5          # radius of the glass
HOLD = GLASS + seal                           # and of the gasket round it
FRONT = SEAT + seal + 0.6 * glass             # front face of the case
FLOOR = -below                                # the case's underside, and the back's inner face

DEPTH = 0.35 * pitch                          # of the thread
SKIRT_IN = BORE + 0.2
MALE = SKIRT_IN + 2.4                         # wall of the back's skirt
FEMALE = MALE + DEPTH + play                  # wall of the case's thread
SKIRT = 2.6 * pitch                           # height of the skirt
GROOVE = FEMALE + 1.2                         # the back's gasket begins here
GASKET = 1.4 * seal                           # its width
FLANGE = GROOVE + GASKET + 1.6                # the back's radius
SUNK = 0.7 * seal                             # how deep the gasket lies in the back; the rest in the case

KNUCKLE = bar_dia / 2.0 + 2.5                 # radius of a lug's end
BAR_Z = FLOOR + KNUCKLE + 1.0
SX, SY = square_wide / 2.0, square_long / 2.0
CORNER = 0.09 * square_wide
AT = max(screw_dia + 1.5, 0.3 * CORNER + 0.71 * (screw_dia + 1.3))     # the screws lie this far inside the outline, clear of its round corners
RIM = 1.8                                     # of metal outside the gasket
CUT = SX + SY - 2.0 * AT - math.sqrt(2.0) * (0.5 * screw_dia + play + 1.5)     # x + y where the gasket passes a screw
WALL = RIM + 1.4 * seal + 1.2


def octagon(inside):
    """The rectangle the gasket follows, its corners cut off so that it passes inside the screws."""
    x, y, cut = SX - RIM - inside, SY - RIM - inside, CUT - math.sqrt(2.0) * inside
    return [(x, cut - x), (cut - y, y), (y - cut, y), (-x, cut - x), (-x, x - cut), (y - cut, -y), (cut - y, -y), (x, x - cut)]


def lugs(edge, bar_y, high):
    """Four horns from `edge` (inside the body) to the bar's axis at `bar_y`."""
    side = [(edge, high), (bar_y + 0.5 * KNUCKLE, BAR_Z + 0.87 * KNUCKLE), (bar_y + KNUCKLE, BAR_Z), (bar_y + 0.7 * KNUCKLE, BAR_Z - 0.7 * KNUCKLE),
            (bar_y, BAR_Z - KNUCKLE), (edge, FLOOR + 1.0)]
    out = None
    for x in (strap_width / 2.0, -strap_width / 2.0 - lug):
        horn = cq.Workplane("YZ").polyline(side).close().extrude(lug).translate((x, 0, 0))
        out = horn if out is None else out.union(horn)
    return out.union(out.rotate((0, 0, 0), (0, 0, 1), 180.0))


def bar_holes(body, bar_y):
    reach = strap_width / 2.0 + 0.6 * lug
    for s in (-1.0, 1.0):
        body = body.cut(cq.Workplane("YZ").circle(0.25 * bar_dia + play).extrude(2.0 * reach).translate((-reach, s * bar_y, BAR_Z)))
    return body


def radial(diameter, start, end, degrees):
    """A drill toward the middle, at the stem's height."""
    return cq.Workplane("YZ").circle(diameter / 2.0).extrude(end - start).translate((start, 0, -stem_down)).rotate((0, 0, 0), (0, 0, 1), degrees)


def ports():
    """(diameter, direction) of each hole in the wall."""
    out = [(tube_dia, 0.0)]
    if buttons:
        out += [(button_dia, 28.0), (button_dia, -28.0)]
    if valve_dia > 0.5:
        out += [(valve_dia, 180.0)]
    return out


def flat_at(diameter):
    """Radius of the flat turned for a crown, a button or a valve."""
    return math.sqrt(R * R - (1.2 * diameter) ** 2)


def round_bar():
    return R + bar_dia / 2.0 + 0.05 * dial_dia + 2.0


def round_case():
    low, soft = 0.03 * R, 0.5 * (R - HOLD)
    shell = turned([(0.5 * OPEN, FLOOR), (R - low, FLOOR), (R, FLOOR + low), (R, FRONT - 1.2 * soft), (R - soft, FRONT), (0.5 * OPEN, FRONT)])
    body = shell.union(lugs(0.0, round_bar(), FRONT - 1.4 * soft))
    body = body.cut(turned([(0.0, FLOOR - 1.0), (FEMALE, FLOOR - 1.0), (FEMALE, FLOOR + 3.0 * pitch), (BORE, FLOOR + 3.0 * pitch), (BORE, LEDGE), (OPEN, LEDGE),
                            (OPEN, SEAT), (HOLD, SEAT), (HOLD, FRONT + 1.0), (0.0, FRONT + 1.0)]))
    body = body.cut(tube(2.0 * (GROOVE + GASKET), 2.0 * GROOVE, seal - SUNK + 1.0, FLOOR - 1.0))
    for wide, at in ports():
        body = body.cut(radial(wide, 0.5 * R, R + 1.0, at)).cut(radial(2.4 * wide, flat_at(wide), R + 1.0, at))
    body = body.union(screw_ridge(FEMALE, DEPTH, pitch, FLOOR + 0.9 * pitch, 1.6, play, False))
    return bar_holes(body, round_bar())


def screw_back():
    body = turned([(0.0, FLOOR - back), (FLANGE - 1.0, FLOOR - back), (FLANGE, FLOOR - back + 1.0), (FLANGE, FLOOR), (MALE, FLOOR), (MALE, FLOOR + SKIRT), (SKIRT_IN, FLOOR + SKIRT),
                   (SKIRT_IN, FLOOR), (0.0, FLOOR)])
    body = body.cut(tube(2.0 * (GROOVE + GASKET), 2.0 * GROOVE, SUNK + 1.0, FLOOR - SUNK))
    body = body.union(screw_ridge(MALE, DEPTH, pitch, FLOOR + 1.4 * pitch, 0.8, play))
    notch = slab((0.8 * SKIRT_IN, SKIRT_IN), (-0.06 * R, 0.06 * R), (FLOOR - back - 1.0, FLOOR - 0.5 * back))
    return body.cut(around(notch, 6))


def back_seal():
    return tube(2.0 * (GROOVE + GASKET) - 0.2, 2.0 * GROOVE + 0.2, seal, FLOOR - SUNK)


def round_glass():
    top, edge = SEAT + seal + glass, 0.2 * glass
    return turned([(0.0, SEAT + seal), (GLASS, SEAT + seal), (GLASS, top - edge), (GLASS - edge, top), (0.0, top)])


def glass_seal():
    return turned([(OPEN + 0.5, SEAT), (HOLD, SEAT), (HOLD, FRONT - 0.4), (GLASS, FRONT - 0.4), (GLASS, SEAT + seal), (OPEN + 0.5, SEAT + seal)])


def square_bar():
    return SY + bar_dia / 2.0 + 0.05 * dial_dia + 2.0


def corners():
    return [(sx * (SX - AT), sy * (SY - AT)) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]


WINDOW = (SX - WALL - 0.05 * square_wide, SY - WALL - 0.05 * square_wide)
SHEET = (WINDOW[0] + 0.02 * square_wide + 1.0, WINDOW[1] + 0.02 * square_wide + 1.0)     # half the glass
SHUT = SEAT + 0.8 * glass                     # front face of this case


def groove(low, high, spare=0.0):
    """The ring the gasket fills."""
    return flat(octagon(spare), high - low, low).cut(flat(octagon(GASKET - spare), high - low + 2.0, low - 1.0))


def square_case():
    bevel = 0.5 * (SX - SHEET[0])
    top = SHUT - 0.8 * bevel
    body = rounded(SX, SY, CORNER, (FLOOR, top)).union(moulding(SX, SY, [(0.0, top), (-bevel, SHUT)]).intersect(rounded(SX, SY, CORNER, (top - 1.0, SHUT + 1.0))))
    body = body.union(lugs(SY - 0.5 * RIM, square_bar(), top - 1.0))
    body = body.cut(flat(octagon(GASKET + 1.2), LEDGE - FLOOR + 1.0, FLOOR - 1.0)).cut(groove(FLOOR - 1.0, FLOOR + seal - SUNK))
    body = body.cut(rounded(WINDOW[0], WINDOW[1], 2.0, (LEDGE - 1.0, SEAT + 1.0))).cut(rounded(SHEET[0], SHEET[1], 2.5, (SEAT, SHUT + 1.0)))
    for x, y in corners():
        body = body.cut(disc(0.84 * screw_dia, 5.0 * screw_dia + 1.0, FLOOR - 1.0, x, y))
    for s in (-1.0, 1.0):
        for y in (-0.42 * SY, 0.42 * SY):
            body = body.cut(cq.Workplane("YZ").circle(button_dia / 2.0).extrude(WALL + 6.0).translate((s * SX - (WALL + 3.0), y, -stem_down)))
    return bar_holes(body, square_bar())


def square_back():
    body = rounded(SX, SY, CORNER, (FLOOR - back, FLOOR)).cut(groove(FLOOR - SUNK, FLOOR + 1.0))
    for x, y in corners():
        body = body.cut(disc(screw_dia + 2.0 * play, back + 2.0, FLOOR - back - 1.0, x, y)).cut(disc(2.0 * screw_dia, 0.45 * back + 1.0, FLOOR - back - 1.0, x, y))
    return body


def square_seal():
    return groove(FLOOR - SUNK, FLOOR + seal - SUNK, 0.1)


def square_glass():
    return rounded(SHEET[0] - play, SHEET[1] - play, 2.5 - play, (SEAT, SEAT + glass))


def spring_bar():
    """Drawn where it works, between the lugs of the round case at twelve."""
    half, y = strap_width / 2.0, round_bar()
    bar = cq.Workplane("YZ").circle(bar_dia / 2.0).extrude(2.0 * half - 1.0).translate((-half + 0.5, y, BAR_Z))
    return bar.union(cq.Workplane("YZ").circle(0.25 * bar_dia).extrude(2.0 * half + lug).translate((-half - 0.5 * lug, y, BAR_Z)))


MAKERS = {"round_case": round_case, "screw_back": screw_back, "back_seal": back_seal, "round_glass": round_glass, "glass_seal": glass_seal, "square_case": square_case, "square_back": square_back, "square_seal": square_seal, "square_glass": square_glass, "spring_bar": spring_bar}
result = MAKERS.get(target_part, round_case)()
