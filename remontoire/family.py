"""
Remontoire — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A small store of force between the mainspring and the escapement, filled again many times an hour
so that the escapement always gets the same push. A three-cornered cam on the escape wheel's arbor
rocks a fork. The fork's two stones let a stop wheel go one step at a time, and with each step the
train winds a small spring by the same little amount.

Parts:
  - rounded_cam: the same width in every direction
  - stop_fork: two jaws round the cam, two stones at the stop wheel
  - stop_wheel: the train drives it; the fork holds it
  - spring_wheel: turns loose on the escape arbor and holds the outer end of the small spring

Model frame: millimetres, +z toward the viewer, every part where it works: the escape arbor with
the cam at the origin, the fork's pivot to the left of it, the stop wheel farther to the left. All
lie on z = 0, and the spring wheel stands on the escape arbor, over the cam.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write remontoire`.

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


target_part = str(PARAM(lambda: target_part, "rounded_cam"))
cam_wide = float(PARAM(lambda: cam_wide, 24))
cam_play = float(PARAM(lambda: cam_play, 0.2))
fork_arm = float(PARAM(lambda: fork_arm, 42))
stone_arm = float(PARAM(lambda: stone_arm, 40))
stop_teeth = int(PARAM(lambda: stop_teeth, 12))
stop_dia = float(PARAM(lambda: stop_dia, 50))
stone_wide = float(PARAM(lambda: stone_wide, 2.4))
spring_dia = float(PARAM(lambda: spring_dia, 46))
thickness = float(PARAM(lambda: thickness, 2.5))
bore = float(PARAM(lambda: bore, 4))

# inline-parts: clock_wheels

R = stop_dia / 2.0
STEP = 360.0 / stop_teeth
ROUND = 0.06 * cam_wide                                # radius of the cam's corners
CORE = cam_wide - 2.0 * ROUND
CORNER = CORE / math.sqrt(3.0)                         # from the cam's axis to the centre of each corner
SWING = math.degrees((0.0774 * CORE - cam_play) / fork_arm)        # the fork goes so far to each side
TRAVEL = math.radians(SWING) * stone_arm
LOCK = 0.32 * TRAVEL                                   # how deep both stones stand in the middle of the swing
WANT = math.degrees(math.atan(stone_arm / R))
HALVES = min((abs((k + 0.5) * STEP / 2.0 - WANT), k) for k in range(stop_teeth // 2))[1]
PSI = (HALVES + 0.5) * STEP / 2.0                      # half the span of the stones, on the wheel
AWAY = R * math.cos(math.radians(PSI)) + math.sqrt(max(1.0, stone_arm ** 2 - (R * math.sin(math.radians(PSI))) ** 2))
BETA = math.degrees(math.atan2(R * math.sin(math.radians(PSI)), R * math.cos(math.radians(PSI)) - AWAY))      # the stones, seen from the pivot


def spot(radius, degrees):
    a = math.radians(degrees)
    return (radius * math.cos(a), radius * math.sin(a))


def cam_outline():
    """Six arcs: three wide ones, each round the corner opposite, and three small ones at the corners."""
    out = []
    for k in range(180):
        a = 2.0 * k + 1.0
        near = round((a - 90.0) / 60.0)                # an even place is a corner, an odd one a side
        corner = 90.0 + 60.0 * (near if near % 2 == 0 else near + 3)
        far = ROUND if near % 2 == 0 else CORE + ROUND
        x, y = spot(CORNER, corner)
        out.append((x + far * math.cos(math.radians(a)), y + far * math.sin(math.radians(a))))
    return out


def rounded_cam():
    """Drawn with a corner up: the fork stands at the end of its swing."""
    return drill(flat(cam_outline(), thickness), bore)


def stop_wheel():
    """It turns anticlockwise. Only the points touch the stones."""
    pitch = 2.0 * math.pi * R / stop_teeth
    deep = min(0.75 * pitch, 0.34 * R)
    points = []
    for k in range(stop_teeth):
        a = PSI + STEP * k
        lean = 57.3 * 0.22 * deep / (R - deep)
        points += [spot(R - deep, a - 0.62 * STEP), spot(R, a - 57.3 * 0.05 * pitch / R), spot(R, a), spot(R - deep, a - lean)]
    return drill(flat(points, thickness), bore).translate((-fork_arm - AWAY, 0, 0))


HUB = max(2.2 * bore, bore + 4.0)
ARM = max(0.5 * HUB, 1.3 * stone_wide)


def stone(side):
    """One stone with its arm: side 1 stands above the wheel and stops a tooth from outside, -1 below it, from inside."""
    inner, outer = (stone_arm, stone_arm + stone_wide) if side > 0 else (stone_arm - stone_wide, stone_arm)
    edge = side * BETA + math.degrees(LOCK / stone_arm)                    # both reach the same way: down into the wheel above, out of it below
    if side < 0:
        edge = -BETA - math.degrees(LOCK / stone_arm)
    lift = math.degrees((LOCK + TRAVEL + 0.6 * ARM + 0.06 * R) / stone_arm)
    far = side * (BETA - lift)
    low, high = sorted((edge, far))
    body = sector(inner, outer, low, high, thickness)
    knee = spot((inner + outer) / 2.0, far)
    return body.union(capsule((0, 0), knee, ARM, thickness))


def stop_fork():
    """Drawn in the middle of its swing."""
    body = disc(HUB, thickness).union(stone(1)).union(stone(-1))
    gap = cam_wide / 2.0 + cam_play
    wall = max(0.14 * cam_wide, 1.6)
    back, front = fork_arm - 0.6 * cam_wide - cam_play, fork_arm + 0.42 * cam_wide
    yoke = cq.Workplane("XY").rect(front - back + wall, 2.0 * (gap + wall)).extrude(thickness).translate(((front + back - wall) / 2.0, 0, 0))
    yoke = yoke.cut(cq.Workplane("XY").rect(front - back + 1.0, 2.0 * gap).extrude(thickness + 2.0).translate(((front + back + 1.0) / 2.0, 0, -1.0)))
    body = body.union(yoke).union(capsule((0, 0), (back - 0.3 * wall - 0.5 * max(0.5 * HUB, wall), 0), max(0.5 * HUB, wall), thickness))
    return drill(body, bore).translate((-fork_arm, 0, 0))


def spring_wheel():
    z = thickness + 1.0
    rim = spring_dia - 2.0 * max(1.6, 0.07 * spring_dia)
    hub = bore + 0.16 * spring_dia
    body = disc(spring_dia, thickness, z).cut(crossings(hub, rim, 3, max(1.4, 0.09 * spring_dia), thickness + 2.0, z - 1.0))
    post = max(2.4, 0.09 * spring_dia)
    body = body.union(disc(post, 2.2 * thickness, z, (rim + spring_dia) / 4.0 - 0.1 * post, 0.0))
    slot = cq.Workplane("XY").rect(0.3 * post, 2.0 * post).extrude(1.2 * thickness + 1.0).translate(((rim + spring_dia) / 4.0 - 0.1 * post, 0, z + 1.2 * thickness))
    return drill(body.cut(slot), bore + 0.3)


MAKERS = {"rounded_cam": rounded_cam, "stop_fork": stop_fork, "stop_wheel": stop_wheel, "spring_wheel": spring_wheel}
result = MAKERS.get(target_part, rounded_cam)()
