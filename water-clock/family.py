"""
Water clock — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The two old ways to tell time by water. A bowl that empties through a small hole, its wall curved
so that the level sinks evenly past the marks. And a tank kept always full, whose thin jet raises
a float in a jar, with a pointer that climbs an hour scale.

Parts:
  - bowl: empties through its jet; the marks are inside
  - bowl_jet: its bore sets how long the bowl lasts
  - tank: an overflow pipe keeps its level
  - tank_jet: its bore sets how fast the float rises
  - pedestal: holds the tank and takes the overflow
  - jar: collects the hours
  - jar_lid: guides the rod and holds the scale
  - water_float: hollow, closed by the rod's foot
  - float_rod: rises with the water
  - hour_scale: one figure for each hour

Model frame: millimetres, +y up and +z toward the viewer. The bowl stands on y = 0 with its axis
at the origin and its jet in front. The float clock has its own origin: the jar stands on y = 0
with its axis there and its float on the floor; the tank on its pedestal stands behind, with the
jet over the jar

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write water-clock`.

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


target_part = str(PARAM(lambda: target_part, "bowl"))
bowl_dia = float(PARAM(lambda: bowl_dia, 150))
bowl_high = float(PARAM(lambda: bowl_high, 100))
hours = float(PARAM(lambda: hours, 1))
marks = int(PARAM(lambda: marks, 6))
jar_dia = float(PARAM(lambda: jar_dia, 100))
jar_high = float(PARAM(lambda: jar_high, 190))
rise = float(PARAM(lambda: rise, 40))
head = float(PARAM(lambda: head, 60))
wall = float(PARAM(lambda: wall, 4))
jet_dia = float(PARAM(lambda: jet_dia, 8))
rod_dia = float(PARAM(lambda: rod_dia, 6))
play = float(PARAM(lambda: play, 0.4))

# inline-parts: clock_teeth clock_wheels clock_marks clock_cases

# Everything is built standing, with z up and the front toward -y, and turned at the end.
FLOW = 0.62                                   # share of the ideal flow that a small hole lets through
G = 9810.0                                    # mm/s2
STUB = 0.8 * jet_dia                          # radius of the bosses that hold the jets

BOWL = bowl_dia / 2.0 - wall                  # inner radius at the full level
BASE = 1.4 * STUB + wall                      # height of the bowl's floor over the table
BOWL_BORE = 2.0 * math.sqrt(BOWL ** 2 * bowl_high / (hours * 3600.0 * FLOW * math.sqrt(2.0 * G * bowl_high)))

JAR = jar_dia / 2.0 - wall
FLOAT_HIGH = 0.3 * jar_dia
TANK = 0.8 * JAR                              # inner radius of the tank
TANK_BORE = 2.0 * math.sqrt(JAR ** 2 * rise / (3600.0 * FLOW * math.sqrt(2.0 * G * head)))

FLOOR = wall                                  # the jar's floor over the table
LID = FLOOR + jar_high                        # the lid lies here
COVER = LID + wall                            # and this is its upper face
TRAVEL = jar_high - FLOAT_HIGH - 2.0          # the float's way up
HOURS = int(TRAVEL / rise)
POINTER = COVER + 2.0 * play + 0.5 * rod_dia  # height of the pointer at the start
TOP = COVER + 1.4 * rod_dia + TRAVEL + 0.06 * jar_dia     # top of the scale
PLINTH = COVER + 1.2 * STUB                   # the tank stands at this height
BEHIND = JAR + 2.0 * wall + 3.0 * play + TANK + wall     # its axis behind the jar's
ARM = PLINTH + wall + STUB + 1.0              # height of the arm that reaches over the jar
MOUTH = ARM - STUB - 0.25 * jet_dia           # its jet points down and ends here
SPOT = (1.4 * JAR - wall - 1.0) / 2.0         # over the opening in the lid
BRIM = MOUTH + head                           # the overflow keeps the water here
PIPE = 0.28 * TANK                            # outer radius of the overflow pipe


def stand(body):
    """From z up to y up, the front toward +z."""
    return body.rotate((0, 0, 0), (1, 0, 0), -90.0)


def round_y(diameter, length, y, z):
    """A bar along y, from `y` toward the viewer."""
    return cq.Workplane("XZ").circle(diameter / 2.0).extrude(length).translate((0, y, z))


def bowl_radius(share):
    """Inner radius at a share of the full depth over the jet's axis: the level then sinks evenly."""
    return BOWL * max(share, 0.02) ** 0.25


def bowl():
    floor, zero = BASE, BASE + STUB + 0.5      # the jet's axis is the end of the scale
    inner = [(0.0, floor), (bowl_radius(0.0), floor), (bowl_radius(0.02), zero + 0.02 * bowl_high)]
    cut = 0.25 * wall
    for k in range(1, 25):
        share = k / 24.0
        inner.append((bowl_radius(share), zero + share * bowl_high))
    out = []
    for k in range(1, marks):                  # a groove at every mark
        z = zero + bowl_high * k / marks
        out.append((z, bowl_radius(k / marks)))
    full = zero + bowl_high
    rim = full + 0.08 * bowl_high
    wall_ = inner[1:] + [(BOWL + 0.35 * wall, full), (BOWL + 0.35 * wall, rim)]
    outside = [(BOWL + wall, rim)] + [(r + wall, z) for r, z in reversed(inner[2:])] + [(bowl_radius(0.0) + wall, floor - 0.4 * wall)]
    body = turned([(0.0, floor)] + wall_ + outside + [(0.72 * BOWL, 0.0), (0.72 * BOWL - 1.5 * wall, 0.0), (0.3 * BOWL, floor - wall), (0.0, floor - wall)])
    for z, r in out:
        body = body.cut(tube(2.0 * (r + cut), 2.0 * (r - 2.0 * wall), 0.35 * wall, z - 0.175 * wall))
    y = -bowl_radius(0.0) - wall
    body = body.union(round_y(2.0 * STUB, bowl_radius(0.0) + 0.6 * jet_dia, -0.5 * bowl_radius(0.0) + 0.0, zero).cut(turned([(0.0, floor - 1.0)] + [(r, z) for r, z in [(bowl_radius(0.0), floor - 1.0)] + inner[2:14]] + [(0.0, inner[13][1])])))
    return stand(body.cut(round_y(jet_dia, 3.0 * BOWL, 0.0, zero)))


BOWL_JET = -1.5 * bowl_radius(0.0) - 0.6 * jet_dia     # front of the bowl's boss


def jet(bore, long):
    """A plug that points down: its flange lies under z = 0, its stem goes up. The hole is fine only through the flange."""
    body = disc(jet_dia - 0.1, long, 0.0).union(disc(1.5 * jet_dia, 0.25 * jet_dia, -0.25 * jet_dia))
    return drill(body.cut(disc(0.55 * jet_dia, long + 1.0, 0.0)), bore)


def bowl_jet():
    plug = jet(BOWL_BORE, wall + 0.9 * jet_dia).rotate((0, 0, 0), (1, 0, 0), -90.0)
    return stand(plug.translate((0, BOWL_JET, BASE + STUB + 0.5)))


def tank():
    low, high = PLINTH, BRIM + 0.35 * TANK
    body = turned([(0.0, low), (TANK + wall, low), (TANK + wall, high), (TANK, high), (TANK, low + wall), (0.0, low + wall)])
    body = body.union(disc(2.0 * PIPE, BRIM - low + wall, low - wall))
    spot = SPOT - BEHIND
    body = body.union(slab((-STUB, STUB), (spot - STUB, -TANK - 0.3 * wall), (ARM - STUB, ARM + STUB)).cut(disc(2.0 * TANK + wall, 4.0 * STUB, ARM - 2.0 * STUB)))
    body = body.cut(round_y(0.6 * jet_dia, -TANK + 0.5 * wall - spot + 0.3 * jet_dia, -TANK + 0.5 * wall, ARM)).cut(disc(jet_dia, STUB, ARM - STUB - 0.001, 0.0, spot))
    return stand(drill(body, 2.0 * PIPE - 1.2 * wall if PIPE > 1.1 * wall else PIPE).translate((0, BEHIND, 0)))


def tank_jet():
    return stand(jet(TANK_BORE, 0.9 * STUB).translate((0, SPOT, ARM - STUB)))


def pedestal():
    r = TANK + wall
    body = turned([(r - 1.6 * wall, 0.0), (r, 0.0), (r, 1.5 * wall), (r - 0.6 * wall, 2.5 * wall), (r - 0.6 * wall, PLINTH - 2.0 * wall), (r, PLINTH - wall), (r, PLINTH), (PIPE + play, PLINTH), (PIPE + play, PLINTH - wall), (r - 1.6 * wall, PLINTH - 2.5 * wall)])
    arch = min(r, 0.35 * PLINTH)
    door = cq.Workplane("XZ").rect(0.8 * r, 2.0 * arch).extrude(-2.0 * r).union(cq.Workplane("XZ").center(0.0, arch).circle(0.4 * r).extrude(-2.0 * r))
    return stand(body.cut(door).translate((0, BEHIND, 0)))


def jar():
    return stand(turned([(0.0, 0.0), (JAR + wall, 0.0), (JAR + wall, LID), (JAR, LID), (JAR, FLOOR), (0.0, FLOOR)]))


SLOT = -0.55 * JAR                            # where the scale stands, before the rod
SCALE = 0.7 * JAR                             # its width


def jar_lid():
    body = disc(2.0 * (JAR + wall), wall, LID).union(tube(2.0 * (JAR - play), 2.0 * (JAR - wall), wall + 0.5, LID - wall))
    body = drill(body, rod_dia + 2.0 * play).union(tube(rod_dia + 2.0 * play + 2.0 * wall, rod_dia + 2.0 * play, 2.0 * wall, LID - wall))
    body = body.cut(slab((-0.25 * JAR, 0.25 * JAR), (0.45 * JAR, 0.95 * JAR - wall - 1.0), (LID - 2.0 * wall, COVER + 1.0)))
    a, t = SCALE / 2.0, 0.6 * wall
    return stand(body.cut(slab((-a + wall - play, a - wall + play), (SLOT - t / 2.0 - 0.5 * play, SLOT + t / 2.0 + 0.5 * play), (LID - 1.0, COVER + 1.0))))


FLOAT = JAR - 0.05 * jar_dia


def water_float():
    r, z, t = FLOAT, FLOOR, 0.5 * wall
    return stand(turned([(0.0, z), (0.7 * r, z), (r, z + 0.3 * r), (r, z + FLOAT_HIGH), (0.45 * r, z + FLOAT_HIGH), (0.45 * r, z + FLOAT_HIGH - t), (r - t, z + FLOAT_HIGH - t), (r - t, z + 0.3 * r + 0.4 * t), (0.7 * r - 0.4 * t, z + t), (0.0, z + t)]))


def float_rod():
    """Its foot closes the float; the pointer reaches forward past the scale."""
    low = FLOOR + FLOAT_HIGH
    body = disc(rod_dia, POINTER + 0.5 * rod_dia - low, low).union(disc(0.9 * FLOAT - 0.2, 0.5 * wall, low - 0.5 * wall)).union(disc(1.1 * FLOAT, 0.25 * wall, low))
    a = SCALE / 2.0 + 0.6 * rod_dia
    z, t = (POINTER - 0.35 * rod_dia, POINTER + 0.35 * rod_dia), 0.6 * wall
    before = SLOT - t / 2.0 - 2.0 * play - 0.6 * rod_dia
    body = body.union(slab((-0.35 * rod_dia, a + 0.7 * rod_dia), (-0.35 * rod_dia, 0.35 * rod_dia), z)).union(slab((a, a + 0.7 * rod_dia), (before, 0.35 * rod_dia), z))
    tip = cq.Workplane("XY").polyline([(a + 0.5 * rod_dia, before), (a + 0.5 * rod_dia, before + 0.6 * rod_dia), (0.0, before + 0.35 * rod_dia), (0.0, before + 0.25 * rod_dia)]).close().extrude(z[1] - z[0]).translate((0, 0, z[0]))
    return stand(body.union(tip))


def hour_scale():
    """The pointer starts at the lowest line."""
    a, t = SCALE / 2.0, 0.6 * wall
    body = slab((-a, a), (SLOT - t / 2.0, SLOT + t / 2.0), (COVER, TOP)).union(slab((-a + wall, a - wall), (SLOT - t / 2.0, SLOT + t / 2.0), (LID + 0.2, COVER + 0.5)))
    size = min((0.36 if HOURS < 10 else 0.26) * SCALE, 0.6 * rise)
    cut = None
    for k in range(HOURS + 1):
        z = POINTER + k * rise
        line = slab((-0.05 * SCALE, a - 0.06 * SCALE), (SLOT - t, SLOT - 0.2 * t), (z - 0.25, z + 0.25))
        cut = line if cut is None else cut.add(line)
        if k:
            cut = cut.add(cq.Workplane("XZ").text(str(k), size, 0.8 * t, font=DIAL_FONT, kind="bold", combine=False).translate((-0.28 * SCALE, SLOT - 0.2 * t, z)))
    return stand(body.cut(cut))


MAKERS = {"bowl": bowl, "bowl_jet": bowl_jet, "tank": tank, "tank_jet": tank_jet, "pedestal": pedestal, "jar": jar, "jar_lid": jar_lid, "water_float": water_float, "float_rod": float_rod, "hour_scale": hour_scale}
result = MAKERS.get(target_part, bowl)()
