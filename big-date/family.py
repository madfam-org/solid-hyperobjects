"""
Big Date — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A date in two large figures, each on a disc of its own. One wheel with thirty-one places turns a
step a day. Thirty fingers on it move the units; four move the tens, on the 9th, the 19th, the
29th and the 31st. From the 31st to the 1st the units stay where they are.

Parts:
  - program_wheel: thirty fingers for the units, thirty-one points for the day, four fingers for the tens
  - units_disc: ten points underneath, 0 to 9 on top
  - tens_disc: eight points underneath, a blank, 1, 2 and 3 twice over
  - units_jumper: holds the units disc
  - tens_jumper: holds the tens disc
  - program_jumper: holds the wheel from one midnight to the next
  - day_finger: turns once in twenty-four hours
  - date_window: one window for both figures

Model frame: millimetres, +z toward the viewer, every part where it works, on the first of the
month: the middle of the window over the origin, the units disc to the right of it and the tens
disc to the left, the program wheel below both. The lowest layer lies on z = 0.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write big-date`.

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


target_part = str(PARAM(lambda: target_part, "program_wheel"))
disc_dia = float(PARAM(lambda: disc_dia, 62))
figure_size = float(PARAM(lambda: figure_size, 13))
relief = float(PARAM(lambda: relief, 0.8))
gap = float(PARAM(lambda: gap, 0.6))
program_dia = float(PARAM(lambda: program_dia, 80))
day_reach = float(PARAM(lambda: day_reach, 18))
thickness = float(PARAM(lambda: thickness, 2.5))
bore = float(PARAM(lambda: bore, 5))
blade = float(PARAM(lambda: blade, 1.2))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_wheels clock_jumps clock_marks

R = program_dia / 2.0
PITCH = 2.0 * math.pi / 31.0
UNITS, TENS = R * 10.0 / 31.0, R * 8.0 / 31.0          # the stars, point to axis
MEET = 0.74                                            # of a star's step: where a finger meets it and leaves it
WIDE = 0.26 * R * PITCH                                # width of a finger
LAYER = thickness - gap / 2.0                          # what a star keeps of its layer
UP = 3.0 * thickness + gap                             # lower face of the two discs
TOP = UP + thickness + relief + gap                    # lower face of the window plate
APART = (disc_dia + gap) / 2.0                         # from the middle to each disc's axis
FIGURE = disc_dia / 2.0 - 0.52 * figure_size           # the circle of the figures


def away(points, tip):
    """Distance from the program wheel's axis to a star's."""
    a = MEET * 2.0 * math.pi / points
    return tip * math.cos(a) + math.sqrt(R * R - (tip * math.sin(a)) ** 2)


UNITS_AWAY, TENS_AWAY = away(10, UNITS), away(8, TENS)
PX = (TENS_AWAY ** 2 - UNITS_AWAY ** 2) / (4.0 * APART)                    # the program wheel's axis
PY = -math.sqrt(UNITS_AWAY ** 2 - (PX - APART) ** 2)
UNITS_SIDE = math.degrees(math.atan2(-PY, APART - PX))                     # the stars, seen from the program wheel
TENS_SIDE = math.degrees(math.atan2(-PY, -APART - PX))
STEP = 360.0 / 31.0


def spot(radius, degrees, about=(0.0, 0.0)):
    a = math.radians(degrees)
    return (about[0] + radius * math.cos(a), about[1] + radius * math.sin(a))


def fingers(days, side, points, tip, z):
    """A finger for each of `days`: it stands half a step before the star's side the evening of that day."""
    low = away(points, tip) - tip - gap - 0.6                               # the body stays clear of the star
    body = disc(2.0 * low, thickness, z)
    for day in days:
        a = side + (day - 0.5) * STEP
        body = body.union(capsule(spot(low - WIDE, a), spot(R - WIDE / 2.0, a), WIDE, thickness, z))
    return body


DAY_ROOT = R - 0.5 * R * PITCH
DAY_GAP = -90.0 + 180.0 / 31.0


def program_wheel():
    """It turns clockwise, a step a day."""
    day = flat(star_points(31, R, DAY_ROOT), thickness, thickness).rotate((0, 0, 0), (0, 0, 1), DAY_GAP)
    body = fingers(range(1, 31), UNITS_SIDE, 10, UNITS, 0.0).union(day).union(fingers((9, 19, 29, 31), TENS_SIDE, 8, TENS, 2.0 * thickness))
    return drill(body, bore).translate((PX, PY, 0))


def figure_ring(texts, side, z):
    """Figures round a disc, each one upright when it comes to `side`: 1 to the right, -1 to the left."""
    out = None
    for k, text in enumerate(texts):
        if text:
            word = cq.Workplane("XY").text(text, figure_size, relief + 0.2, font=DIAL_FONT, combine=False)
            word = word.translate((side * FIGURE, 0, z)).rotate((0, 0, 0), (0, 0, 1), -360.0 * k / len(texts))
            out = word if out is None else out.add(word)
    return out


def star_disc(points, tip, z, side):
    root = tip * (1.0 - 1.9 / points)
    star = flat(star_points(points, tip, root), LAYER, z).rotate((0, 0, 0), (0, 0, 1), side + 180.0)
    body = star.union(disc(1.5 * root, UP - z, z)).union(disc(disc_dia, thickness, UP))
    return body


def units_disc():
    body = star_disc(10, UNITS, 0.0, UNITS_SIDE)
    body = body.union(figure_ring([str((k + 1) % 10) for k in range(10)], -1.0, UP + thickness - 0.2))
    return drill(body, bore).translate((APART, 0, 0))


def tens_disc():
    body = star_disc(8, TENS, 2.0 * thickness + gap / 2.0, TENS_SIDE)
    body = body.union(figure_ring(["", "1", "2", "3"] * 2, 1.0, UP + thickness - 0.2))
    return drill(body, bore).translate((-APART, 0, 0))


def star_spring(points, tip, about, side, gaps, lean, z):
    """The spring of a star: its nose lies `gaps` and a half from the side that looks at the program wheel."""
    root = tip * (1.0 - 1.9 / points)
    nose = 0.62 * nose_for(points, tip, root)
    at = side + 180.0 + (gaps + 0.5) * 360.0 / points
    out = tip + 0.7 * nose + blade
    return jumper(spot(nose_place(points, tip, root, nose), at, about), spot(out, at, about), spot(out + 1.2 * screw_dia, at + lean, about), nose, blade, LAYER, screw_dia, z)


def units_jumper():
    return star_spring(10, UNITS, (APART, 0.0), UNITS_SIDE, 3, 62.0, 0.0)


def tens_jumper():
    return star_spring(8, TENS, (-APART, 0.0), TENS_SIDE, -4, -66.0, 2.0 * thickness + gap / 2.0)


DAY_NOSE = nose_for(31, R, DAY_ROOT)
THIN = thickness - gap                                 # the day's layer, between two rows of fingers


def program_jumper():
    at = DAY_GAP - 8.5 * STEP
    out = R + 0.7 * DAY_NOSE + blade
    where = (PX, PY)
    return jumper(spot(nose_place(31, R, DAY_ROOT, DAY_NOSE), at, where), spot(out, at, where), spot(out + 0.8 * screw_dia, at + 34.0, where), DAY_NOSE, blade, THIN, screw_dia, thickness + gap / 2.0)


def day_finger():
    """Drawn at noon, pointing away from the wheel. It turns anticlockwise."""
    body = finger(bore, 1.7 * bore + 1.0, day_reach, max(0.3 * R * PITCH, 0.8), THIN, thickness + gap / 2.0).rotate((0, 0, 0), (0, 0, 1), -90.0)
    return body.translate((PX, PY - finger_axis(31, R, day_reach, 0.66), 0))


def date_window():
    wide, tall = 1.5 * figure_size, 1.18 * figure_size
    end = APART + disc_dia / 2.0 + 1.6 * screw_dia
    plate = capsule((-end, 0), (end, 0), tall + 0.5 * figure_size, thickness, TOP)
    plate = plate.cut(cq.Workplane("XY").rect(wide, tall).extrude(thickness + 2.0).translate((0, 0, TOP - 1.0)))
    return drill(drill(plate, screw_dia, end, 0.0), screw_dia, -end, 0.0)


MAKERS = {"program_wheel": program_wheel, "units_disc": units_disc, "tens_disc": tens_disc, "units_jumper": units_jumper, "tens_jumper": tens_jumper, "program_jumper": program_jumper, "day_finger": day_finger, "date_window": date_window}
result = MAKERS.get(target_part, program_wheel)()
