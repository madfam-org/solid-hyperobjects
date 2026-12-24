"""
Sun Cams — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Three cams that turn once a year and tell about the sun. One shows how far a sundial runs ahead of
a clock or behind it, up to a quarter of an hour. The other two show when the sun rises and sets
at a chosen latitude. One lever reads them all and points at a scale of minutes or of hours.

Parts:
  - equation_cam: sun time less clock time, through the year
  - sunrise_cam: when the sun rises, through the year
  - sunset_cam: when the sun sets, through the year
  - sun_lever: a finger on one side, a pointer on the other
  - minute_scale: from a quarter of an hour behind to a little more ahead
  - hour_scale: marks every quarter of an hour, for sunrise or sunset

Model frame: millimetres, +z toward the viewer, every part where it works, on the first of
January: the cams' axis at the origin, the lever's pivot to the left of it, the scale farther to
the left. Each cam lies on z = 0, and only one is in place at a time.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write sun-cams`.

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


target_part = str(PARAM(lambda: target_part, "equation_cam"))
latitude = float(PARAM(lambda: latitude, 20))
hour_span = float(PARAM(lambda: hour_span, 4))
low_dia = float(PARAM(lambda: low_dia, 44))
thickness = float(PARAM(lambda: thickness, 3))
bore = float(PARAM(lambda: bore, 6))
months = float(PARAM(lambda: months, 0.8))
arm = float(PARAM(lambda: arm, 60))
pointer = float(PARAM(lambda: pointer, 90))
swing = float(PARAM(lambda: swing, 18))
nose = float(PARAM(lambda: nose, 4))
screw_dia = float(PARAM(lambda: screw_dia, 3))

# inline-parts: clock_wheels clock_cams clock_marks

LOW = low_dia / 2.0 + nose / 2.0                       # the finger's middle at its lowest
PIVOT = (-arm, LOW + arm * math.sin(math.radians(swing / 2.0)))
MONTHS = (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334)
BEHIND, AHEAD = -16.0, 18.0                            # minutes at the two ends of the minute scale
HUB = max(1.8 * bore, bore + 4.0)
BEAM = max(1.3 * nose, 0.6 * HUB)
UNDER = thickness + months + 0.5                       # the lever moves over the marks of the cams


def spot(radius, degrees, about=(0.0, 0.0)):
    a = math.radians(degrees)
    return (about[0] + radius * math.cos(a), about[1] + radius * math.sin(a))


def equation(day):
    """Minutes that the sun is ahead of the clock on a day of the year, counted from 0."""
    m = 6.24004077 + 0.01720197 * (day + 0.5)
    return -7.659 * math.sin(m) + 9.863 * math.sin(2.0 * m + 3.5932)


def half_day(day):
    """Hours from the middle of the day to sunset."""
    tilt = math.asin(0.39779 * math.cos(math.radians(0.98565 * (day + 10.0) + 1.914 * math.sin(math.radians(0.98565 * (day - 2.0))))))
    place = math.radians(latitude)
    c = (-0.01454 + math.sin(place) * math.sin(tilt)) / (math.cos(place) * math.cos(tilt))
    return math.degrees(math.acos(max(-1.0, min(1.0, c)))) / 15.0


def share(kind, day):
    """Where the pointer stands on its scale, 0 at the bottom and 1 at the top."""
    if kind == 0:
        return (equation(day) - BEHIND) / (AHEAD - BEHIND)
    late = half_day(day) - 6.0 if kind == 2 else 6.0 - half_day(day)
    return 0.5 + (late - equation(day) / 60.0) / hour_span


def level(up):
    """The lever's angle: the finger is low when the pointer is high."""
    return swing * (0.5 - up)


def year_cam(kind):
    track = cam_track(PIVOT, arm, lambda t: level(share(kind, 365.0 * t)), 180)
    body = flat(cam_edge(track, nose + 0.04), thickness)
    inner = bore / 2.0 + 1.5
    for k in range(12):
        a = 90.0 + 360.0 * MONTHS[k] / 365.0
        far = inner + (0.85 if k == 0 else 0.45) * (low_dia / 2.0 - 1.5 - inner)
        body = body.union(capsule(spot(inner + 0.5, a), spot(far, a), 1.0, months + 0.2, thickness - 0.2))
    return drill(body, bore)


def equation_cam():
    return year_cam(0)


def sunrise_cam():
    return year_cam(1)


def sunset_cam():
    return year_cam(2)


def sun_lever():
    """Drawn in the middle of its swing. The finger hangs from the beam, down to the cam's level."""
    rise = math.radians(swing)
    bow = 0.5 * (LOW + arm * rise) * (rise + 0.3) ** 2
    knee = (arm - (BEAM - nose) / 2.0, BEAM / 2.0 + max(0.8 * nose, bow))
    body = disc(HUB, thickness, UNDER).union(capsule((0, 0), knee, BEAM, thickness, UNDER))
    body = body.union(capsule(knee, (arm, 0), nose, thickness, UNDER)).union(disc(nose, UNDER + thickness, 0.0, arm, 0.0))
    body = body.union(flat([(0, BEAM / 2.0), (-pointer, 0.4), (-pointer, -0.4), (0, -BEAM / 2.0)], thickness, UNDER))
    return drill(body, bore).translate((*PIVOT, 0))


def scale_arc(shares, lengths):
    """An arc behind the pointer's tip, with a mark at each of `shares` of its height."""
    more = math.degrees(2.4 * screw_dia / pointer)
    half = swing / 2.0
    inner, outer = pointer - 12.0, pointer + 5.0
    body = sector(inner, outer, 180.0 - half - more, 180.0 + half + more, thickness)
    for side in (-1.0, 1.0):
        body = body.union(disc(3.4 * screw_dia, thickness, 0.0, *spot(pointer - 3.5, 180.0 + side * (half + more))))
    for side in (-1.0, 1.0):
        body = drill(body, screw_dia, *spot(pointer - 3.5, 180.0 + side * (half + more)))
    wide = min(1.2, 0.45 * math.radians(swing) * pointer / (len(shares) - 1.0))
    for up, far in zip(shares, lengths):
        a = 180.0 - swing * (up - 0.5)
        body = body.union(capsule(spot(pointer + 3.0 - far, a), spot(pointer + 3.0, a), wide, months + 0.2, thickness - 0.2))
    return body.translate((*PIVOT, 0))


def minute_scale():
    minutes = range(int(BEHIND), int(AHEAD) + 1, 2) if math.radians(swing) * pointer < 40.0 else range(int(BEHIND), int(AHEAD) + 1)
    marks = sorted(set(minutes) | {-15, -10, -5, 0, 5, 10, 15}) if math.radians(swing) * pointer >= 40.0 else [-15, -10, -5, 0, 5, 10, 15]
    return scale_arc([(m - BEHIND) / (AHEAD - BEHIND) for m in marks], [13.0 if m == 0 else 8.0 if m % 5 == 0 else 4.5 for m in marks])


def hour_scale():
    quarters = range(-int(2.0 * hour_span), int(2.0 * hour_span) + 1)
    return scale_arc([0.5 + q / 4.0 / hour_span for q in quarters], [13.0 if q == 0 else 8.0 if q % 4 == 0 else 4.5 for q in quarters])


MAKERS = {"equation_cam": equation_cam, "sunrise_cam": sunrise_cam, "sunset_cam": sunset_cam, "sun_lever": sun_lever, "minute_scale": minute_scale, "hour_scale": hour_scale}
result = MAKERS.get(target_part, equation_cam)()
