"""
Weight Drive — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The oldest and steadiest power a clock can have: a weight on a cord, wound on a drum, that pulls
just as hard on the last day as on the first. The family holds the grooved drum that takes the
cord, the weight with its hook, and the pulley and its stirrup, which let the weight fall half as
far for the same running time.

Parts:
  - drum: grooved for the cord, with a flange at each end and a hole for the knot
  - weight: a cased weight with an eye on top
  - pulley: the wheel the cord runs under
  - stirrup: the fork that holds the pulley, with the hook for the weight

Model frame: millimetres. The drum and the pulley stand on their axis, lower face at z = 0. The
stirrup shares the pulley's frame, its hook toward -y. The weight hangs below the origin, which is
the middle of its eye.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write weight-drive`.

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


target_part = str(PARAM(lambda: target_part, "drum"))
cord_dia = float(PARAM(lambda: cord_dia, 2.5))
turns = int(PARAM(lambda: turns, 10))
drum_dia = float(PARAM(lambda: drum_dia, 40))
arbor_dia = float(PARAM(lambda: arbor_dia, 8))
flange = float(PARAM(lambda: flange, 2.5))
weight_dia = float(PARAM(lambda: weight_dia, 45))
weight_height = float(PARAM(lambda: weight_height, 110))
pulley_dia = float(PARAM(lambda: pulley_dia, 40))
pin_dia = float(PARAM(lambda: pin_dia, 4))
strap = float(PARAM(lambda: strap, 2.5))
play = float(PARAM(lambda: play, 0.3))

# inline-parts: clock_wheels

PITCH = 1.15 * cord_dia                       # from one turn of the cord to the next
LONG = (turns + 1.0) * PITCH                  # grooved length
CHEEK = pulley_dia / 2.0 + 1.3 * cord_dia     # outside of the pulley, radius
WIDE = 1.8 * cord_dia + 2.0                   # width of the pulley


def drum():
    body = arbor([(drum_dia + 2.4 * cord_dia, flange), (drum_dia - 0.1 * cord_dia, LONG), (drum_dia + 2.4 * cord_dia, flange)])
    path = cq.Workplane(obj=cq.Wire.makeHelix(PITCH, turns * PITCH, drum_dia / 2.0))
    groove = cq.Workplane("XZ").center(drum_dia / 2.0, 0).circle(cord_dia / 2.0).sweep(path, isFrenet=True)
    body = body.cut(groove.translate((0, 0, flange + 0.5 * PITCH)))
    # The knot sits outside the lower flange, and the cord comes up through this hole into the groove.
    return drill(body.cut(disc(1.1 * cord_dia, flange + 1.0, -0.5, drum_dia / 2.0, 0.0)), arbor_dia)


def eye(z):
    """A ring of strap standing upright, its middle at height z."""
    return (cq.Workplane("XZ").circle(2.2 * strap).circle(1.2 * strap).extrude(strap).translate((0, strap / 2.0, z)))


def weight():
    r, neck = weight_dia / 2.0, 1.3 * strap
    top = -1.8 * strap
    outline = [(0.0, top), (neck, top), (neck, top - strap), (0.8 * r, top - strap - 0.12 * r), (r, top - strap - 0.4 * r)]
    low = top - strap - weight_height
    body = turned(outline + [(r, low + 0.4 * r), (0.8 * r, low + 0.12 * r), (0.3 * r, low), (0.0, low)])
    for z in (outline[-1][1] - 1.0, low + 0.4 * r + 1.0):
        body = body.union(tube(weight_dia + 1.6, weight_dia - 1.0, 1.6, z - 0.8))
    return body.union(eye(0.0))


def pulley():
    base, w = pulley_dia / 2.0, WIDE / 2.0
    body = turned([(0.0, 0.0), (CHEEK, 0.0), (base, w - 0.25 * cord_dia), (base, w + 0.25 * cord_dia), (CHEEK, WIDE), (0.0, WIDE)])
    hub, edge = pin_dia + 1.5, base - 2.5
    if edge - hub >= 5.0:
        body = cut_all(body, crossings(hub, edge, 4, 0.8 * hub, WIDE))
    return drill(body, pin_dia + play)


def stirrup():
    side = 3.0 * pin_dia
    gap, drop = WIDE + 2.0 * play, CHEEK + 2.0 * cord_dia
    outside = gap + 2.0 * strap
    # A U of strap, seen from the side, then the pin across it and the hook under it.
    fork = (cq.Workplane("YZ").polyline([(0, -strap), (0, 0), (-drop, 0), (-drop, gap), (0, gap), (0, gap + strap), (-drop - strap, gap + strap), (-drop - strap, -strap)])
            .close().extrude(side).translate((-side / 2.0, 0, -play)))
    ears = disc(side, outside, -strap - play).cut(disc(side + 1.0, gap, -play))
    body = fork.union(ears).union(disc(pin_dia, outside, -strap - play))
    r = 2.0 * strap
    y, z = -drop - 1.2 * strap - r, WIDE / 2.0
    hook = tube(2.0 * r + strap, 2.0 * r - strap, strap, z - strap / 2.0).cut(flat([(0, 0), (4.0 * r, 0), (4.0 * r, 1.6 * r), (0.8 * r, 1.2 * r)], 2.0 * strap, z - strap))
    return body.union(hook.translate((0, y, 0)))


MAKERS = {"drum": drum, "weight": weight, "pulley": pulley, "stirrup": stirrup}
result = MAKERS.get(target_part, drum)()
