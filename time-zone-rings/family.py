"""
Time Zone Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Two ways to carry a second time. For the whole world at once, a ring of twenty-four places round a
ring of twenty-four hours that turns once a day: each place reads the hour beside it. For a
traveller, an hour hand that jumps: its pipe has a star of twelve points held by two springs
inside the hour wheel, so the crown can move it hour by hour while the minutes run on.

Parts:
  - city_ring: twenty-four places, one for each whole hour from Greenwich
  - day_ring: turns once a day; the night half stands higher
  - zone_wheel: its two springs hold the star
  - zone_star: carries the hour hand, and jumps an hour at a time

Model frame: millimetres, the hands' axis at the origin, +z toward the viewer, twelve o'clock
toward +y. The two rings lie on z = 0, one inside the other. The hour wheel and the star have
their own z = 0, the lower face of both.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write time-zone-rings`.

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


target_part = str(PARAM(lambda: target_part, "city_ring"))
ring_dia = float(PARAM(lambda: ring_dia, 190))
word_size = float(PARAM(lambda: word_size, 5))
word_room = float(PARAM(lambda: word_room, 34))
hour_size = float(PARAM(lambda: hour_size, 8))
relief = float(PARAM(lambda: relief, 0.7))
thickness = float(PARAM(lambda: thickness, 2))
play = float(PARAM(lambda: play, 0.4))
module = float(PARAM(lambda: module, 1.2))
wheel_teeth = int(PARAM(lambda: wheel_teeth, 48))
leaves = int(PARAM(lambda: leaves, 12))
star_dia = float(PARAM(lambda: star_dia, 22))
blade = float(PARAM(lambda: blade, 1))
pipe_bore = float(PARAM(lambda: pipe_bore, 7))
pipe_wall = float(PARAM(lambda: pipe_wall, 1.2))
pipe_length = float(PARAM(lambda: pipe_length, 10))

# inline-parts: clock_teeth clock_wheels clock_jumps clock_marks

PLACES = ("DAKAR", "LAGOS", "HARARE", "NAIROBI", "DUBAI", "KARACHI", "DHAKA", "BANGKOK", "BEIJING", "TOKYO", "BRISBANE", "NOUMÉA",
          "TARAWA", "PAGO PAGO", "HONOLULU", "GAMBIER", "PITCAIRN", "PHOENIX", "MÉXICO", "LIMA", "LA PAZ", "SÃO PAULO", "NORONHA", "PRAIA")
INSIDE = ring_dia / 2.0 - word_room
TIP = star_dia / 2.0
ROOT = 0.76 * TIP
NOSE = nose_for(12, TIP, ROOT, 0.5)
HOLD = nose_place(12, TIP, ROOT, NOSE)
RIM = module * (wheel_teeth - 4) / 2.0 - 1.0


def spokes_of(words, radius, size, height, z, first=0):
    """Words that run outward like spokes, clockwise, the one numbered `first` at twelve o'clock."""
    out = None
    for k, word in enumerate(words):
        text = cq.Workplane("XY").text(word, size, height, font=DIAL_FONT, combine=False).translate((radius, 0, z))
        text = text.rotate((0, 0, 0), (0, 0, 1), 90.0 - 360.0 * (k - first) / len(words))
        out = text if out is None else out.add(text)
    return out


def city_ring():
    body = tube(ring_dia, 2.0 * INSIDE, thickness)
    words = spokes_of(PLACES, ring_dia / 2.0 - 0.5 * word_room, word_size, relief + 0.2, thickness - 0.2, 18)
    return body.union(words).union(dial_marks(24, INSIDE + 0.4, INSIDE + 1.6, 0.8, relief + 0.2, thickness - 0.2))


def day_ring():
    outer = INSIDE - play
    inner = outer - 2.2 * hour_size
    body = tube(2.0 * outer, 2.0 * inner, thickness)
    body = body.union(sector(inner + 0.4, outer - 0.4, -90.0, 90.0, 0.3 + 0.2, thickness - 0.2).rotate((0, 0, 0), (0, 0, 1), 90.0))
    figures = dial_figures([str(k if k else 24) for k in range(24)], (inner + outer) / 2.0, hour_size, relief + 0.4, thickness - 0.2, upright=False)
    return body.union(figures)


def zone_wheel():
    """The rim, and from it two springs that reach in to opposite gaps of the star."""
    out = TIP + 0.7 * NOSE + blade
    body = flat(clock_wheel_outline(wheel_teeth, module, leaves), thickness).cut(disc(2.0 * RIM, thickness + 2.0, -1.0))
    for side in (0.0, 180.0):
        a = 15.0 + side
        at, knee, foot = polar(HOLD, a), polar(out, a), polar(RIM + 0.4 * blade, a + 75.0)
        body = body.union(disc(NOSE, thickness, 0.0, *at)).union(capsule(at, knee, 0.72 * NOSE, thickness)).union(capsule(knee, foot, blade, thickness))
        body = body.union(sector(RIM - 1.6 * blade, RIM + 0.3, a + 70.0, a + 88.0, thickness))
    return body


def zone_star():
    body = flat(star_points(12, TIP, ROOT), thickness).union(disc(pipe_bore + 2.0 * pipe_wall, thickness + pipe_length))
    return drill(body, pipe_bore)


MAKERS = {"city_ring": city_ring, "day_ring": day_ring, "zone_wheel": zone_wheel, "zone_star": zone_star}
result = MAKERS.get(target_part, city_ring)()
