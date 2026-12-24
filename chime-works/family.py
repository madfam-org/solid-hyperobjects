"""
Chime Works — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

How a clock plays a tune. A barrel with teeth in four rows lifts four hammers in the order of the
Westminster quarters, and each hammer falls on a rod cut to its note. A wheel with four notches
tells the barrel when to stop. Beside it, a music box: a drum with pins that pluck a comb whose
teeth are cut to a scale.

Parts:
  - chime_barrel: four rows of teeth, five phrases in a turn
  - chime_hammer: one for each row; all four are alike
  - chime_rods: four rods, each as long as its note asks
  - quarter_wheel: notches after one, three, six and ten phrases
  - music_drum: pins that play a scale up and down
  - music_comb: one tooth for each note

Model frame: millimetres, the barrel's axis along z at the origin, its first row at z = 0 and the
others behind it toward +z. Hammers at rest, their heads a hair away from the rods to the right.
The quarter wheel shares the barrel's axis. The music box stands lower, its comb to the right of
its drum.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write chime-works`.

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


target_part = str(PARAM(lambda: target_part, "chime_barrel"))
barrel_dia = float(PARAM(lambda: barrel_dia, 44))
rows = float(PARAM(lambda: rows, 10))
longest = float(PARAM(lambda: longest, 180))
rod_dia = float(PARAM(lambda: rod_dia, 4))
notes = int(PARAM(lambda: notes, 14))
drum_dia = float(PARAM(lambda: drum_dia, 18))
tooth_wide = float(PARAM(lambda: tooth_wide, 2))
low_tooth = float(PARAM(lambda: low_tooth, 28))
thickness = float(PARAM(lambda: thickness, 3))
post_dia = float(PARAM(lambda: post_dia, 4))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_teeth clock_wheels

B = barrel_dia / 2.0
T = thickness
HOLE = post_dia + play
PHRASES = ((0, 1, 2, 3), (2, 0, 1, 3), (2, 1, 0, 2), (0, 2, 1, 3), (3, 1, 0, 2))      # 0 is the highest of the four notes
SEMITONES = (0, 2, 4, 9)                      # how far each lies below the highest
BEATS = 5 * len(PHRASES)                      # four notes and a rest in each phrase
BEAT = 360.0 / BEATS
TALL = 0.17 * B                               # height of the teeth
POST = (1.9 * B, 0.12 * B)                    # of the hammers
TAIL = (1.05 * B + 0.0, 0.12 * B)             # the end of a hammer's tail
HEAD = (POST[0] + 0.45 * B, 2.1 * B)
HEAD_LONG, HEAD_WIDE = 0.5 * B, 0.34 * B
ROD_X = HEAD[0] + HEAD_LONG / 2.0 + 0.03 * B + rod_dia / 2.0
ROOT = 1.35 * B                               # where the rods leave their block
WHEN = 7.0                                    # a tooth lets go this many degrees after it would point at the tail


def struck(row):
    """The beats at which one row plays."""
    return [5 * p + k for p, phrase in enumerate(PHRASES) for k, note in enumerate(phrase) if note == row]


def chime_barrel():
    """Drawn in the rest before the first phrase. It turns clockwise, so later notes lie further round anticlockwise."""
    body = disc(2.0 * B - 0.5 * B, 3.0 * rows + T).union(disc(2.4 * post_dia, 3.0 * rows + T + 0.4 * T, -0.4 * T))
    at = math.degrees(math.asin(TAIL[1] / math.hypot(*TAIL)))
    for row in range(4):
        body = body.union(disc(2.0 * B, T, row * rows))
        for beat in struck(row):
            a = at + (beat + 1.0) * BEAT
            tooth = [polar(0.9 * B, a - 1.0), polar(B, a - 9.0), polar(B + 0.35 * TALL, a - 6.5), polar(B + TALL, a - 1.6), polar(B + TALL, a), polar(0.9 * B, a)]
            body = body.union(flat(tooth, T, row * rows))
    return drill(body, HOLE)


def chime_hammer():
    """The one of the first row, resting."""
    body = capsule(POST, (HEAD[0] - 0.12 * B, HEAD[1]), 0.16 * B, T).union(capsule(POST, (TAIL[0] + 0.16 * B, TAIL[1]), 0.16 * B, T)).union(disc(2.2 * post_dia, T, 0.0, *POST))
    tip = [(TAIL[0], TAIL[1] - 0.02 * B), (TAIL[0], TAIL[1] + 0.03 * B), (TAIL[0] + 0.2 * B, TAIL[1] + 0.08 * B), (TAIL[0] + 0.2 * B, TAIL[1] - 0.08 * B)]
    body = body.union(flat(tip, T))
    big = 1.7 * T
    body = body.union(cq.Workplane("XY").box(HEAD_LONG, HEAD_WIDE, big, centered=(True, True, False)).translate((HEAD[0], HEAD[1], 0.5 * (T - big))))
    return drill(body, HOLE, *POST)


def rod_lengths():
    """A clamped rod's note goes with one over the square of its length."""
    return [longest * 2.0 ** (-(SEMITONES[3] - s) / 24.0) for s in SEMITONES]


def chime_rods():
    wide = 3.0 * rows + 2.0 * rod_dia + 4.0
    left = ROD_X - rod_dia / 2.0 - 1.5
    low = ROOT - 0.6 * B
    body = cq.Workplane("XY").box(0.9 * B, 0.6 * B, wide, centered=(False, False, True)).translate((left, low, 1.5 * rows + T / 2.0))
    for row, long in enumerate(rod_lengths()):
        body = body.union(cq.Workplane("XZ").circle(rod_dia / 2.0).extrude(-(long + 0.4 * B)).translate((ROD_X, ROOT - 0.4 * B, row * rows + T / 2.0)))
    for z in (0.25, 0.75):
        body = body.cut(cq.Workplane("YZ").circle(HOLE / 2.0).extrude(2.0 * B).translate((left - 1.0, low + 0.3 * B, 1.5 * rows + T / 2.0 + (z - 0.5) * (2.0 * rows))))
    return body


def quarter_wheel():
    """Behind the barrel. It turns half as fast, so a phrase takes 36 degrees."""
    z = -1.6 * T - 1.0
    body = disc(2.0 * B, T, z).cut(crossings(0.3 * B, 0.72 * B, 4, 0.16 * B, T + 2.0, z - 1.0))
    for done in (0, 1, 3, 6):
        a = 90.0 + 36.0 * done
        body = body.cut(sector(0.86 * B, B + 1.0, a - 5.0, a + 5.0, T + 2.0, z - 1.0))
    return drill(body, HOLE)


D = drum_dia / 2.0
PIN = max(0.6, 0.11 * D)                      # how far the pins stand out
STEP = 1.45 * tooth_wide                      # from one tooth to the next
DRUM = (0.0, -2.2 * B - D)
SCALE = (0, 2, 4, 5, 7, 9, 11)


def music_drum():
    """One pin for each note going up and one coming down."""
    body = tube(2.0 * D, 2.0 * D - 2.0 * max(1.0, 0.12 * D), notes * STEP + 2.0, -1.0).union(tube(1.9 * D, HOLE, 2.0, -1.0)).union(tube(1.9 * D, HOLE, 2.0, notes * STEP - 1.0))
    order = list(range(notes)) + list(range(notes - 1, -1, -1))
    for k, note in enumerate(order):
        a = 20.0 + (k + (0.5 if k >= notes else 0.0)) * 340.0 / (2.0 * notes)
        z = (note + 0.5) * STEP
        pin = cq.Workplane("YZ").circle(0.16 * tooth_wide + 0.1).extrude(PIN + 0.1 * D).translate((0.9 * D, 0, z))
        body = body.union(pin.rotate((0, 0, 0), (0, 0, 1), a))
    return body.translate((DRUM[0], DRUM[1], 0))


def music_comb():
    """The longest tooth has the lowest note. Its points stand in the pins' way by a third of a pin."""
    thin, base = max(0.5, 0.03 * low_tooth), 0.3 * low_tooth
    tip = 1.0 * D + 0.6 * PIN
    out = cq.Workplane("XY").box(base, 2.5 * thin, notes * STEP, centered=(False, True, False)).translate((tip + low_tooth, 0, 0))
    for note in range(notes):
        pitch = SCALE[note % 7] + 12 * (note // 7)
        long = low_tooth * 2.0 ** (-pitch / 24.0)
        root = tip + long
        z = note * STEP + 0.5 * (STEP - tooth_wide)
        out = out.union(cq.Workplane("XY").box(long + 0.5, thin, tooth_wide, centered=(False, True, False)).translate((tip, 0, z)))
        out = out.union(cq.Workplane("XY").box(tip + low_tooth + 0.5 - root, 2.5 * thin, STEP, centered=(False, True, False)).translate((root, 0, note * STEP)))
    for z in (0.2, 0.8):
        out = out.cut(cq.Workplane("XZ").circle(HOLE / 4.0).extrude(8.0 * thin).translate((tip + low_tooth + 0.6 * base, 4.0 * thin, z * notes * STEP)))
    return out.translate((DRUM[0], DRUM[1], 0))


MAKERS = {"chime_barrel": chime_barrel, "chime_hammer": chime_hammer, "chime_rods": chime_rods, "quarter_wheel": quarter_wheel, "music_drum": music_drum, "music_comb": music_comb}
result = MAKERS.get(target_part, chime_barrel)()
