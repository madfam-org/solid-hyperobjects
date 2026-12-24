"""
Movement Plates — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What holds a movement together and every arbor at its true distance from the next. For a watch, a
round main plate with a train bridge and a balance cock; for a clock, two upright plates held
apart by pillars. The holes are not placed by hand: each one follows from the teeth and the module
of the wheels it must keep in mesh.

Parts:
  - main_plate: round, for a watch: barrel, four wheels, lever and balance
  - train_bridge: holds the upper pivots, from the barrel to the escape wheel
  - balance_cock: one foot, one arm, one jewel: the balance hangs under it
  - lever_bridge: the small bridge over the lever
  - clock_plate: upright, for a clock: great wheel at the bottom, escape wheel at the top
  - pillar: keeps the two clock plates apart

Model frame: millimetres, +z toward the viewer. The watch's parts share one frame: the centre
wheel's arbor at the origin, the main plate's upper face on z = 0 and the bridges over it, where
they work. The clock's parts share another: the centre arbor at the origin, the first wheel
straight below and the train straight up; the plate and the pillar both stand on z = 0.

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write movement-plates`.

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


target_part = str(PARAM(lambda: target_part, "main_plate"))
module = float(PARAM(lambda: module, 1))
barrel_teeth = int(PARAM(lambda: barrel_teeth, 80))
centre_leaves = int(PARAM(lambda: centre_leaves, 10))
centre_teeth = int(PARAM(lambda: centre_teeth, 80))
third_leaves = int(PARAM(lambda: third_leaves, 10))
third_teeth = int(PARAM(lambda: third_teeth, 75))
fourth_leaves = int(PARAM(lambda: fourth_leaves, 10))
fourth_teeth = int(PARAM(lambda: fourth_teeth, 80))
escape_leaves = int(PARAM(lambda: escape_leaves, 8))
lever_distance = float(PARAM(lambda: lever_distance, 46.2))
balance_distance = float(PARAM(lambda: balance_distance, 66))
balance_dia = float(PARAM(lambda: balance_dia, 74))
thickness = float(PARAM(lambda: thickness, 5))
bridge = float(PARAM(lambda: bridge, 4))
between = float(PARAM(lambda: between, 26))
pivot_dia = float(PARAM(lambda: pivot_dia, 2))
jewel_dia = float(PARAM(lambda: jewel_dia, 10))
screw_dia = float(PARAM(lambda: screw_dia, 3.5))

# inline-parts: clock_teeth clock_wheels

D1 = module * (barrel_teeth + centre_leaves) / 2.0
D2 = module * (centre_teeth + third_leaves) / 2.0
D3 = module * (third_teeth + fourth_leaves) / 2.0
D4 = module * (fourth_teeth + escape_leaves) / 2.0
ROOM = between


def step_from(point, distance, degrees):
    a = math.radians(degrees)
    return (point[0] + distance * math.cos(a), point[1] + distance * math.sin(a))


REACH = {"barrel": module * (0.5 * barrel_teeth + 1.5), "centre": module * (0.5 * centre_teeth + 1.5), "third": module * (0.5 * third_teeth + 1.5),
         "fourth": module * (0.5 * fourth_teeth + 1.5), "escape": 0.9 * lever_distance, "lever": 0.5 * jewel_dia, "balance": 0.5 * balance_dia}
ARBOR = 0.5 * pivot_dia + 0.6 * module
STEPS = [("fourth", "third", D3), ("barrel", "centre", D1), ("escape", "fourth", D4), ("lever", "escape", lever_distance), ("balance", "lever", balance_distance)]
MESH = [{"barrel", "centre"}, {"centre", "third"}, {"third", "fourth"}, {"fourth", "escape"}, {"escape", "lever"}]


def clear(name, spot, placed):
    """No wheel over another's arbor, and the balance past the barrel."""
    for other, there in placed.items():
        apart = math.hypot(spot[0] - there[0], spot[1] - there[1])
        if {name, other} == {"barrel", "balance"} and apart < REACH[name] + REACH[other]:
            return False
        if {name, other} not in MESH and apart < ARBOR + max(REACH[name] if name != "lever" else 0.0, REACH[other] if other != "lever" else 0.0):
            return False
    return True


def fold(placed, best, turn=12):
    """The train folded round the centre wheel into the smallest circle: every angle is tried, near ones first."""
    if len(placed) == 7:
        return placed, max(math.hypot(*placed[k]) + REACH[k] for k in placed)
    name, origin, distance = STEPS[len(placed) - 2]
    spots = [step_from(placed[origin], distance, a) for a in range(0, 360, turn)]
    kept = None
    for spot in sorted(spots, key=lambda q: math.hypot(*q)):
        if math.hypot(*spot) + REACH[name] >= best:
            break
        if clear(name, spot, placed):
            found, size = fold({**placed, name: spot}, best, turn)
            if found and size < best:
                kept, best = found, size
    return kept, best


# The watch. The centre wheel's arbor is the origin and the third wheel lies to its right.
CENTRE = (0.0, 0.0)
START = {"centre": CENTRE, "third": (D2, 0.0)}
SPOTS, _ = fold(START, 1e9)
if SPOTS is None:                       # nothing clears: the plain spiral
    SPOTS = dict(START)
    for (wheel, origin, distance), degrees in zip(STEPS, (241.0, 60.0, 184.0, 207.0, 80.0)):
        SPOTS[wheel] = step_from(SPOTS[origin], distance, degrees)
BARREL, THIRD, FOURTH, ESCAPE, LEVER, BALANCE = (SPOTS[k] for k in ("barrel", "third", "fourth", "escape", "lever", "balance"))
AWAY = math.degrees(math.atan2(LEVER[1] - ESCAPE[1], LEVER[0] - ESCAPE[0]))
LEVER_FEET = [step_from(LEVER, 0.5 * jewel_dia + 1.5 * screw_dia + 4.0, AWAY)]        # clear of the escape wheel
HOLES = [CENTRE, THIRD, FOURTH]
JEWELS = [ESCAPE, LEVER, BALANCE]
WIDE = max(3.0 * screw_dia, 2.4 * pivot_dia + 6.0)
MIDDLE = CENTRE
RADIUS = 1.5 * WIDE + max(max(math.hypot(*SPOTS[k]) + REACH[k] for k in SPOTS), math.hypot(*LEVER_FEET[0]))


def outward(point, far):
    """From `point` away from the middle of the plate, out to the radius `far`."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0])
    return (MIDDLE[0] + far * math.cos(a), MIDDLE[1] + far * math.sin(a))


EDGE = RADIUS - 0.62 * WIDE
FEET = [outward(BARREL, EDGE), outward(THIRD, EDGE), outward(FOURTH, EDGE)]
FOOT = outward(BALANCE, EDGE)


def beside(point, way):
    """Two screws in a foot, one on each side along the plate's edge."""
    a = math.atan2(point[1] - MIDDLE[1], point[0] - MIDDLE[0]) + way * 0.75 * WIDE / EDGE
    return (MIDDLE[0] + EDGE * math.cos(a), MIDDLE[1] + EDGE * math.sin(a))


def pierced(body, points, diameter):
    for x, y in points:
        body = drill(body, diameter, x, y)
    return body


def main_plate():
    body = disc(2.0 * RADIUS, thickness, -thickness, *MIDDLE)
    body = pierced(body, HOLES, pivot_dia)
    body = drill(body, 2.2 * pivot_dia, *BARREL)
    body = pierced(body, JEWELS, jewel_dia)
    small = 0.8 * screw_dia
    for foot in FEET + [FOOT]:
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], small)
    return pierced(body, LEVER_FEET, small)


def foot_block(foot):
    """A foot from the plate up through the bridge, long enough for two screws."""
    return capsule(beside(foot, -1.0), beside(foot, 1.0), 1.15 * WIDE, ROOM + bridge)


def train_bridge():
    web = 1.2 * WIDE
    paths = [(FEET[0], BARREL), (BARREL, CENTRE), (CENTRE, THIRD), (THIRD, FEET[1]), (THIRD, FOURTH), (FOURTH, FEET[2]), (FOURTH, ESCAPE)]
    body = disc(1.5 * WIDE, bridge, ROOM, *BARREL).union(disc(jewel_dia + 1.1 * WIDE, bridge, ROOM, *ESCAPE))
    for a, b in paths:
        body = body.union(capsule(a, b, web, bridge, ROOM))
    for foot in FEET:
        body = body.union(foot_block(foot))
        body = pierced(body, [beside(foot, -1.0), beside(foot, 1.0)], screw_dia)
    return drill(drill(pierced(body, HOLES, pivot_dia), 2.2 * pivot_dia, *BARREL), jewel_dia, *ESCAPE)


def balance_cock():
    body = capsule(FOOT, BALANCE, 1.3 * WIDE, bridge, ROOM).union(disc(jewel_dia + 1.1 * WIDE, bridge, ROOM, *BALANCE)).union(foot_block(FOOT))
    body = pierced(body, [beside(FOOT, -1.0), beside(FOOT, 1.0)], screw_dia)
    return drill(body, jewel_dia, *BALANCE)


LOW = 0.42 * between                          # the lever's bridge is lower: the balance swings over it


def lever_bridge():
    foot = LEVER_FEET[0]
    body = capsule(LEVER, foot, 1.9 * screw_dia, 0.75 * bridge, LOW).union(disc(jewel_dia + 5.0, 0.75 * bridge, LOW, *LEVER))
    body = body.union(disc(2.2 * screw_dia, LOW + 0.75 * bridge, 0.0, *foot))
    return drill(drill(body, screw_dia, *foot), jewel_dia, *LEVER)


# The clock: the same distances, straight up.
HEIGHTS = [-D1, 0.0, D2, D2 + D3, D2 + D3 + D4]
CORNER = 1.6 * WIDE
HALF_WIDE = 0.34 * (HEIGHTS[-1] - HEIGHTS[0])
LOWEST, HIGHEST = HEIGHTS[0] - 1.8 * WIDE - 0.18 * module * barrel_teeth, HEIGHTS[-1] + 0.5 * module * fourth_teeth


def clock_plate():
    body = (cq.Workplane("XY").rect(2.0 * HALF_WIDE, HIGHEST - LOWEST).extrude(thickness).edges("|Z").fillet(0.5 * CORNER)
            .translate((0, (HIGHEST + LOWEST) / 2.0, 0)))
    body = drill(body, 2.5 * pivot_dia, 0.0, HEIGHTS[0])
    body = drill(body, 1.6 * pivot_dia, 0.0, 0.0)
    body = pierced(body, [(0.0, y) for y in HEIGHTS[2:]], pivot_dia)
    for x in (-1.0, 1.0):
        for y in (LOWEST + 0.6 * CORNER, HIGHEST - 0.6 * CORNER):
            body = drill(body, screw_dia, x * (HALF_WIDE - 0.6 * CORNER), y)
    return body


def pillar():
    r = 1.15 * screw_dia
    waist = 0.72 * r
    ring = 0.06 * between
    body = turned([(0.0, 0.0), (r, 0.0), (r, 2.0 * ring), (waist, 3.0 * ring), (0.8 * r, 0.5 * between), (waist, between - 3.0 * ring), (r, between - 2.0 * ring), (r, between), (0.0, between)])
    return drill(body, 0.8 * screw_dia)


MAKERS = {"main_plate": main_plate, "train_bridge": train_bridge, "balance_cock": balance_cock, "lever_bridge": lever_bridge, "clock_plate": clock_plate, "pillar": pillar}
result = MAKERS.get(target_part, main_plate)()
