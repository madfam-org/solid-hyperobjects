"""
Calendar Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The date and the day of the week. A ring with thirty-one points turned inward carries the dates, a
star with seven points carries the days, and one wheel that turns once in twenty-four hours moves
both at midnight with two fingers. A spring holds each one in its place, and a second wheel,
turned by the crown, sets the date quickly.

Parts:
  - date_ring: one to thirty-one, moved from inside
  - day_disc: seven names on a star of seven points
  - date_wheel: one turn a day; one finger for the date, one for the day
  - date_jumper: holds the ring
  - day_jumper: holds the star
  - corrector: three fingers that the crown turns, to set the date without turning the hands

Model frame: millimetres, +z toward the viewer, twelve o'clock toward +y, every part where it
works: the hands' axis at the origin and the date ring on z = 0, read at three o'clock. The day's
star lies under the ring's level and its disc over it; the midnight wheel stands at six o'clock
and the corrector at half past eight.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write calendar-works`.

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


target_part = str(PARAM(lambda: target_part, "date_ring"))
ring_dia = float(PARAM(lambda: ring_dia, 120))
band = float(PARAM(lambda: band, 13))
figure_size = float(PARAM(lambda: figure_size, 7))
relief = float(PARAM(lambda: relief, 0.6))
day_disc_dia = float(PARAM(lambda: day_disc_dia, 56))
name_size = float(PARAM(lambda: name_size, 5.5))
language = int(PARAM(lambda: language, 0))
thickness = float(PARAM(lambda: thickness, 2))
gap = float(PARAM(lambda: gap, 0.4))
bore = float(PARAM(lambda: bore, 5))
finger_reach = float(PARAM(lambda: finger_reach, 13))
blade = float(PARAM(lambda: blade, 1.2))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_wheels clock_jumps clock_marks

INNER = ring_dia / 2.0 - band                 # where the points of the ring begin
STEP = 2.0 * math.pi * INNER / 31.0
TIP = INNER - 0.5 * STEP
NOSE = nose_for(31, TIP, INNER)
HOLD = nose_place(31, TIP, INNER, NOSE)
MIDNIGHT = finger_axis(31, TIP, finger_reach, 0.7, True)      # from the centre, straight down
STAR = 0.5 * day_disc_dia * 0.72              # the day star's points
STAR_ROOT = 0.62 * STAR
HALF = 0.55 * 2.0 * math.pi / 7.0
DAY_REACH = math.hypot(MIDNIGHT - STAR * math.cos(HALF), STAR * math.sin(HALF))
DAY_NOSE = 0.55 * nose_for(7, STAR, STAR_ROOT)
DAY_HOLD = nose_place(7, STAR, STAR_ROOT, DAY_NOSE)
LOW = -thickness - gap                        # the star's level, under the ring
HIGH = thickness + gap                        # the level of the disc with the names
WIDE = max(0.3 * STEP, 0.8)
NAMES = (("DOM", "LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB"), ("SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"))


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def sideways(texts, radius, size, height, z):
    """Words round a circle, each one level when it comes to three o'clock."""
    out = None
    for k, text in enumerate(texts):
        word = cq.Workplane("XY").text(text, size, height, font=DIAL_FONT, combine=False).translate((radius, 0, z)).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / len(texts))
        out = word if out is None else out.add(word)
    return out


def date_ring():
    """A gap of its points lies at six o'clock and a date at three."""
    hole = flat(star_points(31, TIP, INNER), thickness + 2.0, -1.0).rotate((0, 0, 0), (0, 0, 1), -90.0 + 180.0 / 31.0)
    body = disc(ring_dia, thickness).cut(hole)
    return body.union(sideways([str(k + 1) for k in range(31)], ring_dia / 2.0 - 0.5 * band, figure_size, relief + 0.2, thickness - 0.2))


def day_disc():
    star = flat(star_points(7, STAR, STAR_ROOT), thickness, LOW).rotate((0, 0, 0), (0, 0, 1), -90.0 + 180.0 / 7.0)
    body = star.union(disc(1.5 * STAR_ROOT, HIGH - LOW, LOW)).union(disc(day_disc_dia, thickness, HIGH))
    body = body.union(sideways(NAMES[language], day_disc_dia / 2.0 - 1.35 * name_size - 1.0, name_size, relief + 0.2, HIGH + thickness - 0.2))
    return drill(body, bore)


def date_wheel():
    """Drawn six hours before midnight: both fingers point aside."""
    hub = bore + 0.32 * finger_reach
    body = finger(bore, hub, finger_reach, WIDE, thickness)
    low = finger(bore, hub, DAY_REACH, max(WIDE, 0.1 * STAR), thickness, LOW).rotate((0, 0, 0), (0, 0, 1), 180.0)
    body = body.union(low).union(disc(hub, thickness - LOW, LOW))
    return drill(body, bore).translate((0, -MIDNIGHT, 0))


SIDE = -90.0 + 360.0 / 31.0 * 8.0             # a gap of the ring, half past three


def date_jumper():
    at = spot(HOLD, SIDE)
    back = TIP - 0.7 * NOSE - blade
    return jumper(at, spot(back, SIDE), spot(back - 0.6 * screw_dia, SIDE + 38.0), NOSE, blade, thickness, screw_dia)


DAY_SIDE = -90.0 + 360.0 / 7.0 * 3.0          # a gap of the star


def day_jumper():
    out = STAR + 0.7 * DAY_NOSE + blade
    return jumper(spot(DAY_HOLD, DAY_SIDE), spot(out, DAY_SIDE), spot(out + 0.6 * screw_dia, DAY_SIDE + 62.0), DAY_NOSE, blade, thickness, screw_dia, LOW)


SET_AT = -90.0 - 360.0 / 31.0 * 7.0           # the corrector's place, also at a gap


def corrector():
    """At rest its fingers stand aside and leave the ring free."""
    body = disc(bore + 0.32 * finger_reach, thickness)
    for k in range(3):
        body = body.union(capsule((0, 0), spot(finger_reach - WIDE / 2.0, 60.0 + 120.0 * k), WIDE, thickness))
    return drill(body, bore).rotate((0, 0, 0), (0, 0, 1), SET_AT).translate((*spot(MIDNIGHT, SET_AT), 0))


MAKERS = {"date_ring": date_ring, "day_disc": day_disc, "date_wheel": date_wheel, "date_jumper": date_jumper, "day_jumper": day_jumper, "corrector": corrector}
result = MAKERS.get(target_part, date_ring)()
