"""
Chronometer Detent Escapement — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The escapement of the marine chronometer, the clock that gave ships their longitude. The wheel is
held by a stone on a thin spring, the detent. Once in each full swing a small pallet on the
balance pushes the detent aside, the wheel jumps, and one tooth drives the balance directly, with
no lever between them and no oil. On the way back the small pallet slips past a light spring and
the wheel does not move.

Parts:
  - wheel: pointed teeth, their front faces leaning back
  - staff: the large roller that takes the push and the small one that lets the wheel go
  - detent: foot, spring, locking stone and horn in one piece
  - passing_spring: the light strip that lets the small pallet back

Model frame: millimetres, +z toward the viewer, every part where it works while the wheel is at
rest: the wheel at the origin on z = 0, turning clockwise seen from +z, the staff on +y and the
detent on the right. The staff's own drawing has its axis at the origin and is turned to where the
small pallet meets the detent.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write detent-escapement`.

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


target_part = str(PARAM(lambda: target_part, "wheel"))
teeth = int(PARAM(lambda: teeth, 15))
outer_dia = float(PARAM(lambda: outer_dia, 100))
drop = float(PARAM(lambda: drop, 1.5))
roller_dia = float(PARAM(lambda: roller_dia, 46))
small_dia = float(PARAM(lambda: small_dia, 20))
staff_dia = float(PARAM(lambda: staff_dia, 6))
pivot_dia = float(PARAM(lambda: pivot_dia, 1.6))
lock = float(PARAM(lambda: lock, 1.2))
bar = float(PARAM(lambda: bar, 3))
blade = float(PARAM(lambda: blade, 0.6))
strip = float(PARAM(lambda: strip, 0.5))
rim_width = float(PARAM(lambda: rim_width, 5))
hub_dia = float(PARAM(lambda: hub_dia, 14))
bore = float(PARAM(lambda: bore, 3))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_wheels

R, F, S = outer_dia / 2.0, roller_dia / 2.0, small_dia / 2.0
PUSH = 180.0 / teeth - drop                   # half the turn in which a tooth pushes
CENTRE = R * math.cos(math.radians(PUSH)) + math.sqrt(F * F - (R * math.sin(math.radians(PUSH))) ** 2)
MEET = math.degrees(math.asin(R * math.sin(math.radians(PUSH)) / F))
REACH = R + F - CENTRE                        # how deep a tooth goes into the large roller
AT = 540.0 / teeth                            # the resting tooth: a pitch and a half past the staff
ALONG = CENTRE * math.sin(math.radians(AT))   # from the resting tooth back to the foot of the staff's perpendicular
ASIDE = CENTRE * math.cos(math.radians(AT)) - R    # the staff's axis, outside the line of the detent
SPAN = 1.05 * R                               # from the stone to where the detent bends
START, SLIP = 8.0, 15.0                       # the small pallet lifts the detent over these degrees, either side of square
LINE = max(ASIDE - S * math.sin(math.radians(START)), strip + 0.4)    # the bar's lower face, over the tips
END = ALONG - S - 0.5                         # the horn's end
OVER = S * (1.0 - math.cos(math.radians(SLIP))) + 0.5                 # the passing spring reaches this far past it
LEVEL = thickness + 0.8                       # height at which the detent and the small roller work


def tooth_points():
    """A tooth with its leading tip on +x, for a wheel that turns clockwise."""
    deep, root = 0.14 * outer_dia, R - 0.14 * outer_dia
    lean, wide = 0.42 * deep, 0.055 * outer_dia
    return [(R, 0.0), (R - 0.01 * R, 0.016 * R), (root + 0.35 * deep, lean + 0.3 * wide), (root - 1.0, lean + wide), (root - 1.0, 0.95 * lean)]


def stone_points():
    """The locking stone in the detent's own lines: x toward the foot, y away from the wheel."""
    pull = math.tan(math.radians(6.0))        # leans so that the tooth draws the stone in
    return [(-lock * pull, -lock), (0.045 * R, -lock), (0.06 * R, LINE + 0.5 * bar), (0.0, LINE + 0.5 * bar), (0.0, 0.0)]


def bar_points():
    return [(-END, LINE), (SPAN - 0.12 * R, LINE), (SPAN - 0.12 * R, LINE + bar), (-0.4 * END, LINE + bar), (-END, LINE + 0.55 * bar)]


def strip_points():
    """The passing spring, along the lower face of the bar and a little past its end."""
    return [(-END - OVER, LINE - strip), (0.3 * R, LINE - strip), (0.3 * R, LINE), (-END - OVER, LINE)]


def notch_points():
    """Cut from the large roller: the pushing face ends it on the side the staff turns to."""
    face, back = -90.0 - MEET, -90.0 - MEET - 46.0
    floor = F - 1.9 * REACH - 0.8
    out = 1.3 * F
    return [polar(floor, face), polar(out, face), polar(out, face - 16.0), polar(out, back), polar(floor, back + 14.0)]


def pallet_points():
    """The small pallet at the moment its face is square to the detent."""
    face = AT * -1.0                          # toward the horn: the detent's line runs `AT` below +x
    return [polar(0.3 * S, face - 40.0), polar(S, face - 9.0), polar(S, face), polar(0.3 * S, face)]


def wheel():
    root = 0.36 * outer_dia
    body = cut_all(disc(2.0 * root, thickness), crossings(hub_dia / 2.0, root - rim_width, 4, 0.5 * hub_dia, thickness))
    one = flat(tooth_points(), thickness)
    for k in range(teeth):
        body = body.union(one.rotate((0, 0, 0), (0, 0, 1), 90.0 - 180.0 / teeth + 360.0 * k / teeth))
    return drill(body, bore)


def staff():
    tip, ends = 1.5 * pivot_dia, 3.0 * thickness
    low, high = -0.4, thickness + 0.4         # the large roller, level with the wheel
    body = arbor([(pivot_dia, tip), (staff_dia, ends + LEVEL + thickness + ends), (pivot_dia, tip)], -ends - tip)
    large = disc(2.0 * F, high - low, low).cut(flat(notch_points(), thickness + 4.0, -2.0))
    small = flat(pallet_points(), thickness, LEVEL).union(disc(0.7 * S * 2.0, thickness, LEVEL))
    return body.union(large).union(small)


def placed(body):
    """From the detent's own lines to its place beside the wheel."""
    a = math.radians(AT)
    return body.rotate((0, 0, 0), (0, 0, 1), -AT).translate((R * math.sin(a), R * math.cos(a), 0))


def detent():
    body = flat(bar_points(), thickness, LEVEL)
    body = body.union(flat(stone_points(), LEVEL + 0.5 * thickness + 0.4, -0.4))
    middle, thin = LINE + 0.5 * bar, blade / 2.0
    foot = SPAN + 0.12 * R
    body = body.union(flat([(SPAN - 0.14 * R, middle - thin), (foot + 1.0, middle - thin), (foot + 1.0, middle + thin), (SPAN - 0.14 * R, middle + thin)], thickness, LEVEL))
    wide = 0.13 * R
    block = flat([(foot, middle - wide), (foot + 0.4 * R, middle - wide), (foot + 0.4 * R, middle + wide), (foot, middle + wide)], LEVEL + thickness, 0.0)
    return placed(drill(body.union(block), 0.11 * R, foot + 0.2 * R, middle))


def passing_spring():
    body = flat(strip_points(), 0.8 * thickness, LEVEL + 0.1 * thickness)
    # A pad where it is fastened, bent round the end of the bar's lower face.
    return placed(body.union(flat([(0.16 * R, LINE - 2.5 * strip), (0.3 * R, LINE - 2.5 * strip), (0.3 * R, LINE), (0.16 * R, LINE)], 0.8 * thickness, LEVEL + 0.1 * thickness)))


MAKERS = {"wheel": wheel, "staff": staff, "detent": detent, "passing_spring": passing_spring}
result = MAKERS.get(target_part, wheel)()
