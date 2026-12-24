"""
Fingerboard — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The fingerboard of a guitar, a bass or a ukulele: a tapered board, flat or curved across its
width, with a slot for every fret. Fret n sits scale_length x (1 - 2^(-n/12)) from the nut.

Model frame, shared with `fretted-neck` and `string-nut`: the origin is where the strings
leave the nut, on the centreline, on the glue face. +x runs toward the saddle, +z toward the
player, +y toward string 1 (the highest). The board starts at x = 0, against the nut.

Deliberately not modelled: the fret wire, which is bought, and position markers. The
manifest's `instrument` block declares every fret, and the keystone holds each one to the law.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


scale_length = float(PARAM(lambda: scale_length, 650.0))
fret_count = int(PARAM(lambda: fret_count, 19))
nut_width = float(PARAM(lambda: nut_width, 52.0))
heel_width = float(PARAM(lambda: heel_width, 62.0))
joint_fret = int(PARAM(lambda: joint_fret, "12"))
board_thickness = float(PARAM(lambda: board_thickness, 6.0))
radius = float(PARAM(lambda: radius, "0"))
slot_width = float(PARAM(lambda: slot_width, 0.6))
slot_depth = float(PARAM(lambda: slot_depth, 1.6))
end_overhang = float(PARAM(lambda: end_overhang, 12.0))


def fret_x(n):
    """Where fret n sits: equal temperament, 12 frets to the octave."""
    return scale_length * (1.0 - 2.0 ** (-n / 12.0))


def width_at(x):
    """The board's width at x: the neck's own taper, carried on past the body joint."""
    return nut_width + (heel_width - nut_width) * x / fret_x(joint_fret)


# ── Board ────────────────────────────────────────────────────────────────────
end = fret_x(fret_count) + end_overhang
result = (
    cq.Workplane("XY")
    .polyline([(0, -nut_width / 2.0), (end, -width_at(end) / 2.0),
               (end, width_at(end) / 2.0), (0, nut_width / 2.0)])
    .close()
    .extrude(board_thickness)
)
if radius > 0:
    result = result.intersect(
        cq.Workplane("YZ").center(0, board_thickness - radius).circle(radius)
        .extrude(1500.0, both=True))

# ── Fret slots ───────────────────────────────────────────────────────────────
for n in range(1, fret_count + 1):
    x = fret_x(n)
    # On a curved board the slot's floor drops with the edge, so its depth holds there too.
    drop = width_at(x) ** 2 / (8.0 * radius) if radius > 0 else 0.0
    floor = board_thickness - slot_depth - drop
    result = result.cut(
        cq.Workplane("XY").box(slot_width, 300.0, 20.0).translate((x, 0, floor + 10.0)))
