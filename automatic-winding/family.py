"""
Automatic Winding — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A watch that winds itself from the movement of the arm. A half-round weight swings on its hub.
Under the hub sits an eccentric, and a lever with two claws rides on it: one claw pushes a toothed
wheel, the other pulls it, so the wheel advances whichever way the weight turns. A one-way wheel
shows the other way to do it.

Parts:
  - winding_rotor: the weight, with the eccentric under its hub
  - pawl_lever: one claw pushes, one pulls
  - pawl_wheel: fine slanted teeth; its arbor winds the mainspring
  - oneway_rim: slanted teeth inside, a plain outside for a gear
  - oneway_hub: three springy arms that catch the rim one way and slip the other

Model frame: millimetres, +z toward the back of the watch, every part where it works: the rotor's
axis at the origin, the pawl wheel on +x, lever and wheel on z = 0 and the rotor over them. The
one-way wheel stands alone, with both its parts on z = 0 round the origin.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write automatic-winding`.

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


target_part = str(PARAM(lambda: target_part, "winding_rotor"))
rotor_dia = float(PARAM(lambda: rotor_dia, 150))
rim_height = float(PARAM(lambda: rim_height, 6))
bore = float(PARAM(lambda: bore, 5))
eccentric_dia = float(PARAM(lambda: eccentric_dia, 13))
throw = float(PARAM(lambda: throw, 2.4))
teeth = int(PARAM(lambda: teeth, 48))
wheel_dia = float(PARAM(lambda: wheel_dia, 56))
centre = float(PARAM(lambda: centre, 62))
arm_wide = float(PARAM(lambda: arm_wide, 2))
thickness = float(PARAM(lambda: thickness, 2.5))
ring_dia = float(PARAM(lambda: ring_dia, 44))
ring_teeth = int(PARAM(lambda: ring_teeth, 24))

# inline-parts: clock_teeth clock_wheels

TIP = wheel_dia / 2.0
PITCH = 2.0 * math.pi * TIP / teeth
DEPTH = 0.42 * PITCH
ROOT = TIP - DEPTH
STEP = 360.0 / teeth
EYE = -throw                                           # the lever's hub, at the far end of its stroke
AWAY = centre + throw                                  # from there to the wheel's axis
PUSH = math.degrees(math.acos(ROOT / AWAY)) - math.degrees(math.atan2(DEPTH, PITCH)) - 7.0    # where the pushing claw stands on the wheel, from the side of the hub
PULL_R = TIP + 0.25 * DEPTH + 0.3 + arm_wide / 2.0
PULL = math.degrees(math.acos(PULL_R / AWAY))
PULL = PUSH + STEP * math.floor((360.0 - PULL - PUSH) / STEP + 1.0)     # the nearest tooth there
PLAY = 0.3
HUB = eccentric_dia + 2.0 * PLAY + 2.0 * max(2.0, 0.8 * arm_wide)


def seat(radius, degrees):
    """A point of the wheel, `degrees` from the side that looks at the rotor, over the top."""
    a = math.radians(180.0 - degrees)
    return (centre + radius * math.cos(a), radius * math.sin(a))


def pawl_wheel():
    """It turns clockwise. The steep faces look back."""
    points = []
    for k in range(teeth):
        a = PUSH + STEP * k
        points += [seat(ROOT, a), seat(TIP, a + 0.04 * STEP), seat(TIP, a + 0.16 * STEP)]
    return drill(flat(points, thickness), bore, centre, 0.0)


def pawl_lever():
    back = 0.12 * DEPTH + 0.05                         # it does not press on the tooth as drawn
    tip = seat(ROOT + 0.12 * DEPTH, PUSH - 57.3 * back / ROOT)
    far = math.hypot(tip[0] - EYE, tip[1])
    ux, uy = (tip[0] - EYE) / far, tip[1] / far
    wide = arm_wide
    start = (EYE + 0.42 * HUB * ux, 0.42 * HUB * uy)
    push = flat([tip, seat(TIP - 0.1 * DEPTH, PUSH - 57.3 * back / ROOT - 0.02 * STEP), (tip[0] - uy * wide - ux * wide, tip[1] + ux * wide - uy * wide), (start[0] - uy * wide, start[1] + ux * wide), start], thickness)
    a = PULL - 57.3 * back / ROOT
    knee = seat(PULL_R + 0.1 * wide, a - 0.4 * STEP)
    hook = [seat(ROOT + 0.12 * DEPTH, a), seat(PULL_R, a), seat(PULL_R + 0.1 * wide, a - 0.7 * STEP), seat(TIP + 0.2 * DEPTH, a - 0.55 * STEP)]
    hub = (EYE + 0.42 * HUB * math.cos(math.radians(-60.0)), 0.42 * HUB * math.sin(math.radians(-60.0)))
    body = disc(HUB, thickness, 0.0, EYE, 0.0).union(push).union(capsule(hub, knee, wide, thickness)).union(flat(hook, thickness))
    return drill(body, eccentric_dia + 2.0 * PLAY, EYE, 0.0)


def winding_rotor():
    """The weight hangs to the left as drawn; the eccentric stands below the plate, away from the wheel."""
    low = thickness + 0.5
    r = rotor_dia / 2.0
    heavy = max(0.16 * r, 4.0)
    hub = eccentric_dia + 2.0 * throw + 5.0
    body = disc(hub, thickness, low).union(sector(0.3 * hub, r, 92.0, 268.0, thickness, low))
    body = body.union(sector(r - heavy, r, 92.0, 268.0, rim_height, low))
    for a in (118.0, 156.0, 204.0, 242.0):             # lighter near the hub, so that the weight counts
        body = body.cut(sector(hub / 2.0 + 0.12 * r, r - heavy - 0.05 * r, a - 13.0, a + 13.0, thickness + 2.0, low - 1.0))
    body = body.union(disc(eccentric_dia, low + 0.2, 0.0, EYE, 0.0))
    return drill(body, bore)


RING_IN = ring_dia / 2.0 - max(1.6, 0.05 * ring_dia)   # the roots of the rim's teeth
RING_PITCH = 2.0 * math.pi * RING_IN / ring_teeth
RING_DEPTH = 0.34 * RING_PITCH


def oneway_rim():
    points = []
    for k in range(ring_teeth):
        a = 2.0 * math.pi * k / ring_teeth
        for radius, turn_ in ((RING_IN, 0.0), (RING_IN - RING_DEPTH, 0.03), (RING_IN - RING_DEPTH, 0.14)):
            b = a + turn_ * 2.0 * math.pi / ring_teeth
            points.append((radius * math.cos(b), radius * math.sin(b)))
    return disc(ring_dia, thickness).cut(flat(points, thickness + 2.0, -1.0))


def oneway_hub():
    """Turned anticlockwise its arms catch the steep faces; clockwise they slide."""
    hub = 1.7 * bore + 3.0
    wide = max(0.9, 0.055 * ring_dia)
    body = disc(hub, thickness)
    reach = RING_IN - 0.12 * RING_DEPTH - 0.1
    for k in range(3):
        tip = 360.0 / ring_teeth * round(ring_teeth / 3.0) * k - 0.05 * 360.0 / ring_teeth
        path = [(hub / 2.0 - 0.3 * wide, tip - 150.0), (0.72 * reach, tip - 95.0), (reach - RING_DEPTH - 0.7 * wide, tip - 48.0)]
        spots = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, a in path]
        end = (reach * math.cos(math.radians(tip)), reach * math.sin(math.radians(tip)))
        low = ((reach - wide) * math.cos(math.radians(tip)), (reach - wide) * math.sin(math.radians(tip)))
        x, y = spots[2]
        out = math.atan2(y, x)
        blade = [end, (x + 0.5 * wide * math.cos(out), y + 0.5 * wide * math.sin(out)), (x - 0.5 * wide * math.cos(out), y - 0.5 * wide * math.sin(out)), low]
        body = body.union(capsule(spots[0], spots[1], wide, thickness)).union(capsule(spots[1], spots[2], wide, thickness)).union(flat(blade, thickness))
    return drill(body, bore)


MAKERS = {"winding_rotor": winding_rotor, "pawl_lever": pawl_lever, "pawl_wheel": pawl_wheel, "oneway_rim": oneway_rim, "oneway_hub": oneway_hub}
result = MAKERS.get(target_part, winding_rotor)()
