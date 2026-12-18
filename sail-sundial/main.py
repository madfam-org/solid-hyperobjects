"""Sail sundial: an equatorial sundial whose dial is a square sail. CadQuery.

An equatorial (equinoctial) sundial is the plainest true sundial: a rod parallel
to the Earth's axis, and a dial plate square to the rod, so the dial lies in the
plane of the equator and the hours fall every 15 degrees. Here the plate is a
square sail on its mast. The stand holds the mast at the latitude's angle, so
each latitude is one member of the family, and the `latitude` animation raises
the sail from the equator to 60 degrees. The hour lines (06:00 to 18:00, with
half hours) are cut into both faces: the north face reads from the spring to the
autumn equinox, the south face through the winter.

Parts, in one frame (mm; Z up; +Y is true north; the origin is the centre of the
stand's foot, under the mast's pivot P):
  * "stand" base plate with a north arrow, a pedestal and the mast's socket,
            set at the latitude.
  * "sail"  the square dial plate, square to the mast, `MAST_GAP` above P.
  * "mast"  the gnomon rod; a printed rod or a dowel of `mast_d`.
One body each; the mast passes both the socket and the sail with clearance, so
no two parts touch.

Southern hemisphere: point the arrow south; the geometry is the same.

Sandbox contract: `cq` and `math` are injected; parameters arrive as bare
globals, read through PARAM; the solid is assigned to `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """An injected global if present, else the default."""
    try:
        value = getter()
        return default if value is None else value
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "stand"))  # stand | sail | mast

latitude = float(PARAM(lambda: latitude, 20.0))    # degrees, either hemisphere
sail = float(PARAM(lambda: sail, 100.0))           # side of the square dial
sail_t = float(PARAM(lambda: sail_t, 4.0))
mast_d = float(PARAM(lambda: mast_d, 5.0))
fit = float(PARAM(lambda: fit, 0.15))              # radial clearance on the mast
half_hours = bool(PARAM(lambda: half_hours, True))

latitude = max(0.0, min(abs(latitude), 66.0))
sail = max(60.0, min(sail, 160.0))
sail_t = max(3.0, min(sail_t, 6.0))
mast_d = max(3.0, min(mast_d, 8.0))
fit = max(0.05, min(fit, 0.4))

PHI = math.radians(latitude)
A = (0.0, math.cos(PHI), math.sin(PHI))       # the mast, towards the celestial pole
W = (0.0, math.sin(PHI), -math.cos(PHI))      # in the dial: where the noon shadow falls
BASE_T = 6.0
H = sail / 2.0 + BASE_T + 14.0               # pivot height: the dial clears the base at 0 deg
MAST_GAP = 30.0                               # pivot to the dial's centre, along the mast
BOSS_L = 24.0
BOSS_R = mast_d / 2.0 + fit + 4.0
GNOMON = 0.45 * sail                          # mast beyond the dial
TAIL = BOSS_L / 2.0 - 1.0                     # mast behind the pivot, ending inside the socket
CUT = 0.6                                     # depth of the hour lines


def along(p, d, t):
    return (p[0] + d[0] * t, p[1] + d[1] * t, p[2] + d[2] * t)


P = (0.0, 0.0, H)
C = along(P, A, MAST_GAP)


def rod(start, direction, length, radius):
    return cq.Workplane("XY").add(cq.Solid.makeCylinder(
        radius, length, cq.Vector(*start), cq.Vector(*direction)))


def stand():
    north = C[1] + 0.5 * sail * max(math.sin(PHI), 0.2) + 12.0
    south = -45.0
    half_w = sail / 2.0 + 10.0
    base = (cq.Workplane("XY").center(0, (north + south) / 2.0)
            .rect(2.0 * half_w, north - south).extrude(BASE_T)
            .edges("|Z").fillet(8.0))
    post = cq.Workplane("XY", origin=(0, 0, BASE_T - 0.5)).circle(8.0).extrude(H - BASE_T + 0.5)
    flare = cq.Workplane("XY").add(cq.Solid.makeCone(
        16.0, 8.0, 14.0, cq.Vector(0, 0, BASE_T - 0.5), cq.Vector(0, 0, 1)))
    boss = rod(along(P, A, -BOSS_L / 2.0), A, BOSS_L, BOSS_R)
    body = base.union(post).union(flare).union(boss)
    # Through the socket only, so at steep latitudes it never breaks out of the pedestal.
    bore = rod(along(P, A, -BOSS_L / 2.0 - 1.0), A, BOSS_L + 2.0, mast_d / 2.0 + fit)
    # A north arrow, cut 1 mm into the base, ahead of the pedestal.
    y0 = south + 8.0
    arrow = (cq.Workplane("XY", origin=(0, 0, BASE_T - 1.0))
             .polyline([(-6.0, y0), (6.0, y0), (0.0, y0 + 16.0)]).close().extrude(2.0))
    return body.cut(bore).cut(arrow)


def hour_cuts(z_start):
    """Hour lines in the dial's own frame (x east, y towards the noon shadow),
    cut CUT deep upwards from z_start. The shadow of the hour angle h points
    along (sin h, cos h) in this frame, on either face."""
    cuts = None
    r0 = mast_d / 2.0 + fit + 6.0
    steps = range(0, 25) if half_hours else range(0, 25, 2)
    for i in steps:
        hour = 6.0 + i / 2.0
        angle = math.radians(15.0 * (hour - 12.0))
        whole = i % 2 == 0
        r1 = (0.5 * sail - 4.0) if whole else (0.5 * sail - 12.0)
        width = 1.6 if hour == 12.0 else (1.0 if whole else 0.7)
        line = (cq.Workplane("XY", origin=(0, 0, z_start))
                .center(0, (r0 + r1) / 2.0).rect(width, r1 - r0).extrude(CUT + 0.01)
                .rotate((0, 0, 0), (0, 0, 1), -math.degrees(angle)))
        cuts = line if cuts is None else cuts.union(line)
    return cuts


def sail_part():
    plate = (cq.Workplane("XY", origin=(0, 0, -sail_t / 2.0)).rect(sail, sail).extrude(sail_t)
             .edges("|Z").fillet(4.0))
    hole = cq.Workplane("XY", origin=(0, 0, -sail_t)).circle(mast_d / 2.0 + fit).extrude(2.0 * sail_t)
    plate = plate.cut(hole)
    plate = plate.cut(hour_cuts(sail_t / 2.0 - CUT)).cut(hour_cuts(-sail_t / 2.0 - 0.01))
    # Into the world: local z to A, local y to W, local x stays east.
    return plate.rotate((0, 0, 0), (1, 0, 0), latitude - 90.0).translate(C)


def mast():
    return rod(along(P, A, -TAIL), A, TAIL + MAST_GAP + GNOMON, mast_d / 2.0)


result = {"stand": stand, "sail": sail_part, "mast": mast}[target_part]()
