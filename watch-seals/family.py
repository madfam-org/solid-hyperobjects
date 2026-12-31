"""
Crown, buttons and valve — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

Everything that passes through the wall of a watch case without letting water in: a crown that
screws down on its tube, a button that springs back, and the one-way valve that lets helium out
after a dive in a pressure chamber. Each with its gaskets, springs and clips.

Parts:
  - case_tube: pressed into the case, threaded outside
  - screw_crown: turned down, it shuts the tube
  - crown_seal: between the crown and the end of its tube
  - stem_ring: seals the stem even with the crown pulled out
  - push_button: its cap hides the spring
  - button_ring: slides in the hole with the button
  - button_spring: pushes it out again
  - snap_clip: keeps it from coming out
  - valve_sleeve: pressed into the case
  - valve_plunger: water pushes it shut, gas from inside pushes it open
  - valve_seal: under the plunger's head
  - valve_spring: sets the pressure at which it opens
  - valve_clip: holds the spring on the plunger

Model frame: millimetres; each of the three groups stands on its own axis along z, +z away from
the watch, with the flat of the case in the plane z = 0 and the inside of the wall at z = -wall.
The crown is drawn screwed down, the button out, the valve shut.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write watch-seals`.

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


target_part = str(PARAM(lambda: target_part, "case_tube"))
wall = float(PARAM(lambda: wall, 16))
stem_dia = float(PARAM(lambda: stem_dia, 7))
tube_dia = float(PARAM(lambda: tube_dia, 14))
crown_dia = float(PARAM(lambda: crown_dia, 32))
crown_long = float(PARAM(lambda: crown_long, 20))
pitch = float(PARAM(lambda: pitch, 3))
button_dia = float(PARAM(lambda: button_dia, 8))
travel = float(PARAM(lambda: travel, 5))
valve_dia = float(PARAM(lambda: valve_dia, 14))
lift = float(PARAM(lambda: lift, 2.5))
seal = float(PARAM(lambda: seal, 1.6))
play = float(PARAM(lambda: play, 0.25))

# inline-parts: clock_wheels clock_drives clock_bars clock_cases

DEPTH = 0.35 * pitch                          # of the thread
STEM = stem_dia / 2.0
MALE = tube_dia / 2.0                         # the tube's wall, inside the case and out
FEMALE = MALE + DEPTH + play                  # the crown's
STEP = 2.0                                    # height of the tube's collar
TALL = STEP + 3.2 * pitch                     # end of the tube
CEILING = TALL + seal                         # inner face of the crown's cap
RING = 0.8 * seal                             # width of the rings that slide, across the shaft


def case_tube():
    middle, bore = 0.5 * TALL, STEM + play
    body = turned([(bore, -wall), (MALE, -wall), (MALE, 0.0), (FEMALE + 0.6, 0.0), (FEMALE + 0.6, STEP), (MALE, STEP), (MALE, TALL), (bore, TALL),
                   (bore, middle + 0.55 * seal), (STEM + RING, middle + 0.55 * seal), (STEM + RING, middle - 0.55 * seal), (bore, middle - 0.55 * seal)])
    return body.union(screw_ridge(MALE, DEPTH, pitch, STEP + 0.9 * pitch, 1.6, play))


def stem_ring():
    return tube(2.0 * (STEM + RING), stem_dia, seal, 0.5 * TALL - 0.5 * seal)


def screw_crown():
    low = STEP + 0.3
    body = knurled(crown_dia, crown_long, 28, 0.03 * crown_dia, low).cut(disc(2.0 * FEMALE, CEILING - low + 1.0, low - 1.0))
    body = body.cut(disc(0.8 * stem_dia, 0.6 * (low + crown_long - CEILING) + 1.0, CEILING - 1.0))
    return body.union(screw_ridge(FEMALE, DEPTH, pitch, STEP + 1.4 * pitch, 0.8, play, False))


def crown_seal():
    return tube(2.0 * MALE - 0.2, 2.0 * STEM + 2.0 * play, seal, TALL)


SHAFT = button_dia / 2.0 - play
WIRE = max(0.8, 0.14 * button_dia)
COILS = 4
COIL = SHAFT + play + 0.4 + WIRE / 2.0        # the spring's radius, to the middle of the wire
SOLID = (COILS + 1.5) * WIRE                  # its height pressed flat
CAP = travel + SOLID                          # inner face of the cap, with the button out
CLIP = max(1.0, 0.1 * button_dia)             # thickness of the clips


def push_button():
    skirt = COIL + WIRE / 2.0 + 0.4
    top, thick = CAP + 2.4, max(1.4, 0.12 * button_dia)
    end = -wall - 0.3 - CLIP - 1.6
    ring, neck = -0.4 * wall, SHAFT - RING + play
    return turned([(0.0, end), (SHAFT, end), (SHAFT, -wall - 0.3 - CLIP), (0.72 * SHAFT, -wall - 0.3 - CLIP), (0.72 * SHAFT, -wall - 0.2), (SHAFT, -wall - 0.2),
                   (SHAFT, ring), (neck, ring), (neck, ring + 1.1 * seal), (SHAFT, ring + 1.1 * seal), (SHAFT, CAP), (skirt, CAP), (skirt, travel + 0.4),
                   (skirt + thick, travel + 0.4), (skirt + thick, top - 0.6), (skirt + thick - 0.6, top), (0.0, top)])


def button_ring():
    return tube(button_dia, button_dia - 2.0 * RING, seal, -0.4 * wall + 0.05 * seal)


def button_spring():
    return wire_coil(COIL, WIRE, (CAP - WIRE) / COILS, COILS)


def clip(inner, outer, z):
    """An open ring that snaps on from the side."""
    return sector(inner, outer, 35.0, 325.0, CLIP, z)


def snap_clip():
    return clip(0.72 * SHAFT + 0.1, button_dia / 2.0 + 1.6, -wall - 0.25 - CLIP)


VR = valve_dia / 2.0
ROD = 0.17 * valve_dia                        # radius of the plunger's stem
GUIDE = ROD + play
CAVE = VR - 1.4                               # radius of the room for the spring
LEDGE = -0.25 * wall                          # the spring pushes against this
CATCH = -wall + 1.4                           # the clip's lower face
THIN = max(0.8, 0.07 * valve_dia)             # its wire
LONG = LEDGE - (CATCH + CLIP)                 # the spring's length with the valve shut
WINDS = max(2.0, float(int((LONG - lift) / THIN - 1.5)) if LONG - lift < 6.0 * THIN else 4.0)
HEAD = STEP + 0.6 * seal                      # underside of the plunger's head


def valve_sleeve():
    out = VR + 1.8
    return turned([(GUIDE, LEDGE), (CAVE, LEDGE), (CAVE, -wall), (VR, -wall), (VR, 0.0), (out, 0.0), (out, STEP), (VR, STEP), (VR, STEP - 0.4 * seal),
                   (VR - seal, STEP - 0.4 * seal), (VR - seal, STEP), (GUIDE, STEP)])


def valve_plunger():
    end = CATCH - 1.0
    body = turned([(0.0, end), (ROD, end), (ROD, CATCH - 0.05), (0.7 * ROD, CATCH - 0.05), (0.7 * ROD, CATCH + CLIP + 0.05), (ROD, CATCH + CLIP + 0.05), (ROD, HEAD), (VR + 1.0, HEAD), (VR + 1.0, HEAD + 1.4),
                   (VR - 0.6, HEAD + 3.0), (0.0, HEAD + 3.0)])
    for s in (-1.0, 1.0):                              # the gas goes by along these
        x = (0.8 * ROD, 2.0 * ROD) if s > 0 else (-2.0 * ROD, -0.8 * ROD)
        body = body.cut(slab(x, (-2.0 * ROD, 2.0 * ROD), (CATCH + CLIP + 1.0, HEAD - 0.01)))
    return body


def valve_seal():
    return tube(2.0 * VR - 0.1, 2.0 * (VR - seal) + 0.1, seal, STEP - 0.4 * seal)


def valve_spring():
    return wire_coil((ROD + CAVE) / 2.0, THIN, (LONG - THIN) / WINDS, WINDS, CATCH + CLIP)


def valve_clip():
    return clip(0.7 * ROD + 0.1, CAVE - 0.5, CATCH)


MAKERS = {"case_tube": case_tube, "screw_crown": screw_crown, "crown_seal": crown_seal, "stem_ring": stem_ring, "push_button": push_button, "button_ring": button_ring, "button_spring": button_spring, "snap_clip": snap_clip, "valve_sleeve": valve_sleeve, "valve_plunger": valve_plunger, "valve_seal": valve_seal, "valve_spring": valve_spring, "valve_clip": valve_clip}
result = MAKERS.get(target_part, case_tube)()
