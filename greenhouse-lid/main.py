"""Greenhouse lid: a gabled propagation lid for a standard 1020 tray. CadQuery.

A humidity dome built as a small greenhouse. Too big to print whole (a 1020
tray is about 273 x 540 mm), it is cut into pieces that each fit a 256 mm bed:
  * `bays` bays along the tray, each of two side pieces (a wall and half the
    roof) that meet at the ridge. Every side piece carries a lap at its +X end
    that the next bay slides under, and a ledge that rests on the tray's rim
    while its skirt hangs outside it.
  * a ridge cap per bay that clips over the two roof lips at the ridge;
  * four gable halves that close the ends, each with a flange that slips
    inside the end bay;
  * a vent flap per bay on the south slope, over a window in the roof, hinged
    near the ridge on a length of 1.75 mm filament through printed knuckles.
Lift one bay off to tend the seedlings; open the vents to let damp air out.

Parts, in one frame (mm; Z up; X along the tray; the vents are on -Y, the
south in the northern hemisphere; the origin is the centre of the tray's
underside):
  * "sides"  2 * bays bodies     * "ridges" bays bodies
  * "vents"  bays bodies         * "gables" 4 bodies
  * "tray"   1 body, reference only, not printed: the 1020 tray.
Every piece clears every other piece and the tray, so no two bodies touch.
The `vent` animation opens the vents from shut to 60 degrees.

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


target_part = str(PARAM(lambda: target_part, "sides"))

tray_w = float(PARAM(lambda: tray_w, 273.0))     # the tray's outside, at the rim
tray_l = float(PARAM(lambda: tray_l, 540.0))
tray_h = float(PARAM(lambda: tray_h, 63.0))
bays = int(PARAM(lambda: bays, 4))
wall_h = float(PARAM(lambda: wall_h, 60.0))      # side wall above the rim
pitch = float(PARAM(lambda: pitch, 35.0))        # roof pitch, degrees
wall = float(PARAM(lambda: wall, 1.6))
vent = float(PARAM(lambda: vent, 20.0))          # vent opening, degrees
vent_depth = float(PARAM(lambda: vent_depth, 50.0))
clear = float(PARAM(lambda: clear, 1.5))         # around the tray's rim
fit = float(PARAM(lambda: fit, 0.2))

tray_w = max(250.0, min(tray_w, 300.0))
tray_l = max(500.0, min(tray_l, 560.0))
tray_h = max(40.0, min(tray_h, 80.0))
bays = max(3, min(bays, 6))
wall_h = max(30.0, min(wall_h, 120.0))
pitch = max(25.0, min(pitch, 45.0))
wall = max(1.2, min(wall, 3.0))
vent = max(0.0, min(vent, 60.0))
clear = max(0.8, min(clear, 3.0))
fit = max(0.1, min(fit, 0.5))

GAP = 0.2                       # daylight between separate pieces
TANP = math.tan(math.radians(pitch))
COSP = math.cos(math.radians(pitch))
Y_IN = tray_w / 2.0 + clear     # the skirt's inside face
Y_OUT = Y_IN + wall
Z_RIM = tray_h + GAP            # the ledge's underside, just above the rim
SKIRT = 8.0                     # how far the skirt hangs below the rim
Z0 = Z_RIM - SKIRT
Z_EAVE = Z_RIM + wall_h
R_G = 0.3                       # half the gap between the two roof lips
Y_RO = R_G + wall               # outer face of a roof lip
LIP = 6.0
LEDGE = 4.0
LENGTH = tray_l + 2.0 * clear   # inside length of the lid
BAY = LENGTH / bays
LAP = 6.0
LAP_TOP = 8.0                   # a lap stops this far from the ridge
CAP_T = 1.6
RK = 3.5                        # knuckle radius
PIN = 2.0                       # hole for 1.75 mm filament
S_H = 10.0                      # hinge axis, down the slope from the lip
N_H = RK + 0.4                  # and above the roof
S0 = S_H + RK + 3.0             # the window's top edge
VENT_L = min(0.6 * BAY, 80.0)
SLOPE = (Y_OUT - Y_RO) / COSP   # roof length along the slope
vent_depth = max(30.0, min(vent_depth, 80.0, SLOPE - S0 - 15.0))


def z_o(y):
    """The roof's outer line."""
    return Z_EAVE + (Y_OUT - y) * TANP


def z_i(y):
    """The roof's inner line."""
    return z_o(y) - wall / COSP


Z_LT = z_o(Y_RO) + LIP          # top of the roof lips


def yz_prism(points, x0, length):
    """A closed (y, z) outline extruded along +X from x0."""
    return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(points).close().extrude(length)


def strip():
    """The side piece's section: skirt, ledge, wall, roof and lip (y >= 0)."""
    return [(Y_OUT, Z0), (Y_OUT, Z_EAVE), (Y_RO, z_o(Y_RO)), (Y_RO, Z_LT), (R_G, Z_LT),
            (R_G, z_i(R_G)), (Y_IN, z_i(Y_IN)), (Y_IN, Z_RIM + 2.0), (Y_IN - LEDGE, Z_RIM + 2.0),
            (Y_IN - LEDGE, Z_RIM), (Y_IN, Z_RIM), (Y_IN, Z0)]


def shell_over(inner_off, outer_off):
    """A band outside the side piece, between two offsets from its outer face."""
    def eave(d):
        return Z_EAVE - d * TANP + d / COSP
    return [(Y_OUT + outer_off, Z0), (Y_OUT + outer_off, eave(outer_off)),
            (LAP_TOP, z_o(LAP_TOP) + outer_off / COSP), (LAP_TOP, z_o(LAP_TOP) + inner_off / COSP),
            (Y_OUT + inner_off, eave(inner_off)), (Y_OUT + inner_off, Z0)]


def to_roof(shape):
    """From the roof's own frame (X along the ridge, Y down the slope from the
    lip's foot, Z out of the roof) to the +Y side piece's frame."""
    return shape.rotate((0, 0, 0), (1, 0, 0), -pitch).translate((0, Y_RO, z_o(Y_RO)))


def box(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY", origin=(0, 0, z0)).center((x0 + x1) / 2.0, (y0 + y1) / 2.0)
            .rect(x1 - x0, y1 - y0).extrude(z1 - z0))


def knuckle(x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(S_H, N_H).circle(RK).extrude(x1 - x0)


def pin_hole(x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(S_H, N_H).circle(PIN / 2.0).extrude(x1 - x0)


def side(k, vented):
    """Side piece of bay k on +Y; with the window and roof knuckles if vented."""
    x0 = -LENGTH / 2.0 + k * BAY + GAP / 2.0
    x1 = x0 + BAY - GAP
    body = yz_prism(strip(), x0, x1 - x0)
    collar = yz_prism(shell_over(-0.5, wall), x1 - 2.0, 2.0)
    lap = yz_prism(shell_over(GAP, GAP + wall), x1 - 1.0, LAP + 1.0)  # 1 mm into the collar
    body = body.union(collar).union(lap)
    if vented:
        xc = (x0 + x1) / 2.0
        a, b = xc - VENT_L / 2.0, xc + VENT_L / 2.0
        window = to_roof(box(a, b, S0, S0 + vent_depth, -wall - 1.0, 1.0))
        body = body.cut(window)
        for lo, hi in ((a - 9.0, a - 0.8), (b + 0.8, b + 9.0)):
            post = knuckle(lo, hi).union(box(lo, hi, S_H - RK, S_H + RK, -0.5, N_H))
            body = body.union(to_roof(post.cut(pin_hole(lo - 1.0, hi + 1.0))))
    return body


def vent_flap(k):
    x0 = -LENGTH / 2.0 + k * BAY + GAP / 2.0
    xc = x0 + (BAY - GAP) / 2.0
    a, b = xc - VENT_L / 2.0, xc + VENT_L / 2.0
    flap = (knuckle(a, b)
            .union(box(a, b, S_H, S_H + RK + 1.5, 0.4, N_H))
            .union(box(a - 3.0, b + 3.0, S_H + RK + 0.5, S0 + vent_depth + 3.0, 0.4, 0.4 + wall)))
    flap = flap.cut(pin_hole(a - 1.0, b + 1.0))
    flap = flap.rotate((0, S_H, N_H), (1, S_H, N_H), vent)
    return to_roof(flap).mirror("XZ")


def ridge(k):
    x0 = -LENGTH / 2.0 + k * BAY + 0.5
    inner = Y_RO + fit
    outer = inner + CAP_T
    bottom = Z_LT - LIP + 1.5
    top = Z_LT + GAP
    outline = [(-outer, bottom), (-outer, top + CAP_T), (outer, top + CAP_T), (outer, bottom),
               (inner, bottom), (inner, top), (-inner, top), (-inner, bottom)]
    return yz_prism(outline, x0, BAY - 1.0)


def gable(end, sign):
    """Half gable at the +X (end = 1) or -X (end = -1) end, on the +Y (sign = 1) or -Y side."""
    plate_pts = [(0.1, Z0), (Y_OUT, Z0), (Y_OUT, Z_EAVE), (Y_RO, z_o(Y_RO)), (Y_RO, Z_LT), (0.1, Z_LT)]
    x_face = LENGTH / 2.0 + GAP
    plate = yz_prism(plate_pts, x_face, wall)
    # The flange: a U band 1.6 mm thick that hugs the end bay's inside faces.
    ys, zb = Y_IN - GAP, Z_RIM + 2.4
    def roof_in(y, d):
        return z_i(y) - d / COSP
    outer = [(0.1, zb), (ys, zb), (ys, roof_in(ys, GAP)), (0.1, roof_in(0.1, GAP))]
    hole = [(-1.0, zb - 1.0), (ys - 1.6, zb - 1.0), (ys - 1.6, roof_in(ys - 1.6, GAP + 1.6)),
            (-1.0, roof_in(-1.0, GAP + 1.6))]
    flange = yz_prism(outer, x_face - 8.0, 8.5).cut(yz_prism(hole, x_face - 9.0, 10.0))
    half = plate.union(flange)
    if sign < 0:
        half = half.mirror("XZ")
    if end < 0:
        half = half.mirror("YZ")
    return half


def tray():
    outer = box(-tray_l / 2.0, tray_l / 2.0, -tray_w / 2.0, tray_w / 2.0, 0.0, tray_h)
    inner = box(-tray_l / 2.0 + 1.5, tray_l / 2.0 - 1.5, -tray_w / 2.0 + 1.5, tray_w / 2.0 - 1.5,
                1.5, tray_h + 1.0)
    return outer.cut(inner)


def many(shapes):
    return cq.Workplane("XY").newObject([s for sh in shapes for s in sh.solids().vals()])


def sides():
    north = [side(k, False) for k in range(bays)]
    south = [side(k, True).mirror("XZ") for k in range(bays)]
    return many(north + south)


result = {
    "sides": sides,
    "ridges": lambda: many([ridge(k) for k in range(bays)]),
    "vents": lambda: many([vent_flap(k) for k in range(bays)]),
    "gables": lambda: many([gable(e, s) for e in (1, -1) for s in (1, -1)]),
    "tray": tray,
}[target_part]()
