"""
Synchronous Clock Motor — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The motor of the clock that is plugged into the wall and keeps no time of its own. The mains swing
50 or 60 times a second; a ring-shaped coil turns that into two rows of iron fingers that change
poles together, and a magnet with the same number of poles walks from one finger to the next. It
cannot go faster or slower than the mains, so the power station keeps the hour.

Parts:
  - claw_plate: two of them face each other, with their fingers in between
  - coil_bobbin: a ring of wire between the two plates
  - pole_rotor: a magnet with many poles, its shaft and its pinion
  - motor_cup: it carries the magnetism back round the outside, and holds one end of the shaft
  - motor_lid: it holds the other end of the shaft
  - start_knob: the first ones had to be given a spin by hand

Model frame: millimetres, every part on the shaft's axis and at the height it works at: z = 0 is
the underside of the lower plate. The plate is drawn as the lower one; the upper one is the same
part turned over, half a finger step round.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write synchronous-clock-motor`.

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


target_part = str(PARAM(lambda: target_part, "claw_plate"))
poles = int(PARAM(lambda: poles, 24))
rotor_dia = float(PARAM(lambda: rotor_dia, 40))
gap = float(PARAM(lambda: gap, 0.8))
finger = float(PARAM(lambda: finger, 1.6))
height = float(PARAM(lambda: height, 16))
winding = float(PARAM(lambda: winding, 9))
wall = float(PARAM(lambda: wall, 2))
shaft_dia = float(PARAM(lambda: shaft_dia, 3))
leaves = int(PARAM(lambda: leaves, 8))
module = float(PARAM(lambda: module, 1))
play = float(PARAM(lambda: play, 0.2))

# inline-parts: clock_drives clock_teeth clock_wheels

NEAR = rotor_dia / 2.0 + gap                           # inside of the fingers, radius
FAR = NEAR + finger
COIL_IN = FAR + play + 0.2
COIL_OUT = COIL_IN + winding
EDGE = COIL_OUT + 0.4                                  # outside of the plates
TOP = 2.0 * finger + height                            # upper face of the upper plate
PITCH = 360.0 / poles


def claw_plate():
    """Turned in one piece, then cut away between the fingers: wide gaps above, narrow ones below."""
    end = finger + 0.9 * height
    body = turned([(NEAR, 0.0), (EDGE, 0.0), (EDGE, finger), (FAR, finger), (FAR, end), (NEAR, end)])
    wide = 0.36 * PITCH
    for k in range(poles // 2):
        a = 2.0 * PITCH * k
        body = body.cut(sector(0.6 * NEAR, FAR + 0.8, a + wide, a + 2.0 * PITCH - wide, height, finger + 0.1))
        body = body.cut(sector(0.7 * NEAR, FAR + 1.0, a + 0.66 * wide, a + 2.0 * PITCH - 0.66 * wide, height, finger + 0.55 * height))
    return body


def coil_bobbin():
    low, high = finger + 0.2, finger + height - 0.2
    cheek = max(0.8, 0.05 * height)
    a, b = COIL_IN, COIL_OUT
    core = a + max(0.8, 0.08 * winding)
    wire = b - 0.12 * winding
    outline = [(a, low), (b, low), (b, low + cheek), (wire, low + cheek), (wire, high - cheek), (b, high - cheek), (b, high), (a, high)]
    body = turned(outline)
    notch = cq.Workplane("XY").box(b - wire + 1.0, 0.16 * b, 0.6 * height, centered=(False, True, False)).translate((wire - 0.5, 0, high - 0.5 * height))
    return body.cut(notch) if core < wire else body


def pole_rotor():
    r, low = rotor_dia / 2.0, finger + 0.08 * height
    tall = 0.84 * height
    ring = tube(rotor_dia, rotor_dia - max(4.0, 0.22 * rotor_dia), tall, low)
    deep = 0.35 * min(gap, 1.0)
    for k in range(poles):                             # a mark between one pole and the next
        ring = ring.cut(disc(2.0 * deep, tall + 2.0, low - 1.0, (r + 0.4 * deep) * math.cos(math.radians(PITCH * (k + 0.5))), (r + 0.4 * deep) * math.sin(math.radians(PITCH * (k + 0.5)))))
    web = disc(rotor_dia - 3.0, 0.3 * tall, low + 0.35 * tall)
    hub = disc(2.0 * shaft_dia + 2.0, 0.8 * tall, low + 0.1 * tall)
    out = TOP + wall + 0.8                             # the pinion stands over the lid
    face = 5.0 * module + 1.0
    body = ring.union(web).union(hub).union(arbor([(shaft_dia, out + face + 0.5 * shaft_dia + wall)], -wall))
    return body.union(flat(clock_pinion_outline(leaves, module, 8 * leaves), face, out))


def motor_cup():
    r = EDGE + play
    body = turned([(0.0, -wall), (r + wall, -wall), (r + wall, TOP), (r, TOP), (r, 0.0), (0.0, 0.0)])
    slot = cq.Workplane("XY").box(wall + 2.0, 0.2 * r, 0.5 * height, centered=(False, True, False)).translate((r - 1.0, 0, finger + 0.4 * height))
    return drill(body.cut(slot), shaft_dia + play)


def motor_lid():
    r = EDGE + play + wall
    body = disc(2.0 * r, wall, TOP).union(tube(2.0 * NEAR - 0.6, 2.0 * NEAR - 0.6 - 2.0 * min(wall, 0.2 * NEAR), 0.6 * finger + 0.2, TOP - 0.6 * finger))
    for s in (-1.0, 1.0):
        body = body.union(capsule((s * (r - 0.5), 0.0), (s * (r + 2.4 * wall), 0.0), 3.4 * wall, wall, TOP)).cut(disc(1.7 * wall, 3.0 * wall, TOP - wall, s * (r + 2.4 * wall), 0.0))
    return drill(body, shaft_dia + play)


def start_knob():
    """It goes on the end of the shaft at the back, and stands clear of the cup."""
    d = 4.0 * shaft_dia + 8.0
    body = knurled(d, 1.6 * shaft_dia + 2.0, 18, 0.03 * d, 0.0).union(disc(2.0 * shaft_dia + 2.0, shaft_dia + 0.5, 1.6 * shaft_dia + 1.5))
    body = body.cut(disc(shaft_dia + 0.1, 2.6 * shaft_dia + 2.0, 0.8 * shaft_dia))
    return body.translate((0, 0, -wall - 0.5 - 2.6 * shaft_dia - 2.0))


MAKERS = {"claw_plate": claw_plate, "coil_bobbin": coil_bobbin, "pole_rotor": pole_rotor, "motor_cup": motor_cup, "motor_lid": motor_lid, "start_knob": start_knob}
result = MAKERS.get(target_part, claw_plate)()
