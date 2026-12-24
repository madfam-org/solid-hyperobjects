"""
Master and Slave Clock Parts — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

How one good clock moves all the others in a school or a station. Once or twice a minute the
master closes a contact, and in every slave clock a magnet pulls an armature back; when the
current stops, a spring pushes the pawl forward and the minute wheel goes one tooth. The slave has
no pendulum and no balance: it only counts.

Parts:
  - minute_wheel: saw teeth, one for each impulse
  - armature_lever: one arm goes to the magnet, the other carries the pawl
  - driving_pawl: it falls behind the next tooth, and then pushes it
  - holding_pawl: it keeps the wheel from going back
  - coil_yoke: two coils on an iron foot
  - contact_cam: it turns with the seconds arbor of the master clock
  - contact_blades: the cam lifts the lower blade until it touches the upper one

Model frame: millimetres, +z toward the viewer, every part where it works, at rest between two
impulses: the minute wheel at the origin, the lever to its left, the magnet below the lever's
outer arm. The cam and the contact belong to the master clock and stand together to the right.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write impulse-clock`.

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


target_part = str(PARAM(lambda: target_part, "minute_wheel"))
teeth = int(PARAM(lambda: teeth, 60))
wheel_dia = float(PARAM(lambda: wheel_dia, 80))
bore = float(PARAM(lambda: bore, 5))
thickness = float(PARAM(lambda: thickness, 3))
pin_dia = float(PARAM(lambda: pin_dia, 3))
pawl_arm = float(PARAM(lambda: pawl_arm, 34))
magnet_arm = float(PARAM(lambda: magnet_arm, 44))
play = float(PARAM(lambda: play, 0.25))
core_dia = float(PARAM(lambda: core_dia, 8))
coil_high = float(PARAM(lambda: coil_high, 24))
noses = int(PARAM(lambda: noses, 1))

# inline-parts: clock_wheels

R = wheel_dia / 2.0
STEP = 360.0 / teeth
ARC = 2.0 * math.pi * R / teeth
DEPTH = min(0.55 * ARC, 0.12 * R)
FOOT = R - DEPTH
HUB = 2.0 * pin_dia + 1.6
LONG = R + 0.5 * HUB + 0.8 * pin_dia + 3.0             # the driving pawl, along x
RISE = 0.1 * LONG                                      # its pin stands higher than its point, so that the push holds it down
PIN = (-LONG, FOOT + RISE)
AXIS = (-LONG, PIN[1] - pawl_arm)                      # of the lever
STROKE = 1.42 * ARC                                    # the pawl goes back so far
SWING = math.degrees(STROKE / pawl_arm)
SPREAD = 1.25 * core_dia                               # each core stands so far from the middle of the magnet
POLES = AXIS[1] - 0.5 * HUB - 0.6                      # height of the pole faces


def about(points, degrees, centre=(0.0, 0.0)):
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    return [(centre[0] + (x - centre[0]) * c - (y - centre[1]) * s, centre[1] + (x - centre[0]) * s + (y - centre[1]) * c) for x, y in points]


def rim(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def minute_wheel():
    """It turns clockwise. The steep faces look back; one of them stands on the y axis."""
    points = []
    for k in range(teeth):
        a = 90.0 - STEP * k
        points += [rim(FOOT, a), rim(R, a - 0.04 * STEP), rim(R, a - 0.16 * STEP)]
    body = flat(points, thickness)
    hub, edge = 1.1 * bore + 2.0, FOOT - max(3.0, 0.09 * R)
    if edge - hub > 5.0:
        body = cut_all(body, crossings(hub, edge, 5, max(2.0, 0.08 * R), thickness))
    return drill(body, bore)


def pawl(long_, rise):
    """The pawl as it lies against the face on the y axis: its point at x = 0, its pin at x = -`long_`."""
    low = FOOT + 0.3 * DEPTH
    wide = max(1.6, 0.045 * long_ + 0.5)
    shoulder = -0.62 * ARC
    high = R + 0.35 * DEPTH
    pin = (-long_, FOOT + rise)
    lean = math.atan2(pin[1] - high - 0.5 * wide, shoulder - pin[0])
    x, y = pin[0] + 0.42 * HUB * math.cos(lean), pin[1] - 0.42 * HUB * math.sin(lean)
    return [(-0.03 * ARC, low), (-0.03 * ARC, high + wide), (shoulder, high + wide), (x, y + 0.5 * wide), (x, y - 0.5 * wide), (shoulder - 0.3 * ARC, high + 0.02 * long_), (-0.1 * ARC, low)], pin


def driving_pawl():
    points, pin = pawl(LONG, RISE)
    body = flat(points, thickness).union(disc(HUB, thickness, 0.0, pin[0], pin[1]))
    return drill(body, pin_dia + play, pin[0], pin[1])


def holding_pawl():
    """The same pawl, shorter, farther round the wheel and a little behind its tooth."""
    long_ = 0.75 * R + HUB
    points, pin = pawl(long_, 0.1 * long_)
    a = -STEP * round(72.0 / STEP) + 0.12 * STEP
    pin = about([pin], a)[0]
    body = flat(about(points, a), thickness).union(disc(HUB, thickness, 0.0, pin[0], pin[1]))
    return drill(body, pin_dia + play, pin[0], pin[1])


def armature_lever():
    """It lies behind the pawl, whose pin it carries. The iron lies flat on the poles when the magnet pulls."""
    z = -thickness - play
    wide = max(2.0, 0.5 * HUB)
    body = capsule(AXIS, PIN, wide, thickness, z).union(disc(HUB, thickness, z, AXIS[0], AXIS[1])).union(disc(HUB, thickness, z, PIN[0], PIN[1]))
    half = SPREAD + 0.75 * core_dia
    middle = AXIS[0] - magnet_arm
    iron = [(middle - half, POLES + 0.3), (middle + half, POLES + 0.3), (middle + half, POLES + 0.3 + 0.8 * HUB), (middle - half, POLES + 0.3 + 0.8 * HUB)]
    arm = [(middle, POLES + 0.3 + 0.4 * HUB - 0.5 * wide), (AXIS[0], AXIS[1] - 0.5 * wide), (AXIS[0], AXIS[1] + 0.5 * wide), (middle, POLES + 0.3 + 0.4 * HUB + 0.5 * wide)]
    body = body.union(flat(about(iron, -SWING, AXIS), thickness, z)).union(flat(about(arm, -SWING, AXIS), thickness, z))
    body = body.union(disc(pin_dia, thickness + play + 0.7 * thickness + 0.3, z + 0.3 * thickness, PIN[0], PIN[1]))
    return drill(body, pin_dia + play, AXIS[0], AXIS[1])


def pillar(x, y0, y1, diameter):
    """A round thing standing along y, in the plane of the lever."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(y0 - y1).translate((x, y0, -play - 0.5 * thickness))


def coil_yoke():
    middle = AXIS[0] - magnet_arm
    foot = 0.6 * core_dia
    low = POLES - 0.35 * core_dia - coil_high
    body = cq.Workplane("XY").box(2.0 * SPREAD + 2.4 * core_dia, foot, 1.5 * core_dia).translate((middle, low - foot / 2.0, -play - 0.5 * thickness))
    for s in (-1.0, 1.0):
        x = middle + s * SPREAD
        body = body.union(pillar(x, low - 0.2, POLES, core_dia))
        body = body.union(pillar(x, low - 0.2, low + 0.08 * coil_high, 2.36 * core_dia)).union(pillar(x, low, low + coil_high, 2.1 * core_dia)).union(pillar(x, low + 0.92 * coil_high, low + coil_high, 2.36 * core_dia))
    return body


CAM = 0.32 * R + bore                                  # radius of the cam's round part
CAM_X = 1.15 * R + HUB + 3.4 * CAM + 12.0
NOSE = 0.16 * CAM + 1.0                                # how far its nose stands out


def contact_cam():
    points = []
    for k in range(120):
        a = 3.0 * k
        near = min(abs((a - 60.0 - 360.0 * j / noses + 180.0) % 360.0 - 180.0) for j in range(noses))
        points.append((CAM_X + (CAM + NOSE * max(0.0, 1.0 - near / 18.0)) * math.cos(math.radians(a)), (CAM + NOSE * max(0.0, 1.0 - near / 18.0)) * math.sin(math.radians(a))))
    return drill(flat(points, thickness), bore, CAM_X, 0.0)


def contact_blades():
    """The lower blade's round shoe stands a hair over the cam's round part, and the nose lifts it to the upper blade."""
    blade = max(0.6, 0.05 * CAM)
    shoe = 0.35 * CAM
    y0 = CAM + 0.3 + shoe
    y1 = y0 + 0.62 * NOSE + blade
    end = CAM_X + 0.9 * CAM
    wall = CAM_X - 2.6 * CAM - 4.0
    body = cq.Workplane("XY").box(0.8 * CAM + 4.0, y1 - y0 + 0.8 * CAM + 4.0, 1.2 * thickness, centered=(False, False, False)).translate((wall - 0.8 * CAM - 3.5, y0 - 0.4 * CAM - 2.0, 0))
    body = body.union(capsule((wall - 1.0, y0), (CAM_X, y0), blade, thickness)).union(disc(2.0 * shoe, thickness, 0.0, CAM_X, y0))
    body = body.union(capsule((wall - 1.0, y1 + 0.9 * blade), (end, y1 + 0.9 * blade), blade, thickness))
    body = body.union(capsule((CAM_X, y0), (end, y0), blade, thickness))
    for y, s in ((y0, 1.0), (y1 + 0.9 * blade, -1.0)):                   # the two points that touch
        body = body.union(flat([(end - 0.35 * CAM, y), (end - 0.05 * CAM, y), (end - 0.05 * CAM, y + s * 0.95 * blade), (end - 0.35 * CAM, y + s * 0.95 * blade)], thickness))
    return drill(body, 0.3 * CAM, wall - 0.4 * CAM - 1.7, (y0 + y1) / 2.0)


MAKERS = {"minute_wheel": minute_wheel, "armature_lever": armature_lever, "driving_pawl": driving_pawl, "holding_pawl": holding_pawl, "coil_yoke": coil_yoke, "contact_cam": contact_cam, "contact_blades": contact_blades}
result = MAKERS.get(target_part, minute_wheel)()
