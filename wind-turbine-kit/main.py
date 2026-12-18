"""Wind turbine kit: a classroom micro wind turbine on a small DC motor. CadQuery.

The lesson the kit is built for is the classic one: change the blade pitch and
the blade count, and read what the motor (used as a generator) gives on a
multimeter. So the rotor is a hub with radial sockets and separate blades: each
blade's round peg turns in its socket to set the pitch, and a 1/4 in (6.35 mm)
dowel fits the same socket for blades cut from card. The hub presses onto the
2 mm shaft of a 130-size or RF-300 DC motor, which sits in the nacelle. The
nacelle yaws on a 1/2 in PVC pipe (Ø21.3 mm) and a tail vane keeps it facing the
wind; the motor's leads run down through the pipe. A printed mast with a foot,
of the pipe's diameter, makes a desk model; outdoors, use the PVC pipe itself.

Parts, in one frame (mm; Z up; the origin is the centre of the mast's foot):
  * "rotor"   the hub and its blades, set at `pitch`, as `blades + 1` bodies.
  * "nacelle" one body: motor pocket, pipe socket, tail boom and vane.
  * "mast"    one body: a tube of the pipe's diameter on a flared foot.
  * "hub"     one body, in its print frame: the hub alone.
  * "blade"   one body, in its print frame: one blade lying flat, peg along +Y.

The rotor's axis runs along X at height z_hub; the wind comes from -X.
The `pitch` animation walks the blade pitch; `blades` walks the blade count.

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


target_part = str(PARAM(lambda: target_part, "rotor"))  # rotor|nacelle|mast|hub|blade

rotor_dia = float(PARAM(lambda: rotor_dia, 200.0))
blades = int(PARAM(lambda: blades, 3))
pitch = float(PARAM(lambda: pitch, 20.0))          # degrees from the plane of rotation
chord_root = float(PARAM(lambda: chord_root, 22.0))
chord_tip = float(PARAM(lambda: chord_tip, 14.0))
peg_d = float(PARAM(lambda: peg_d, 6.35))          # blade peg, and the dowel it stands for
fit = float(PARAM(lambda: fit, 0.1))               # radial clearance of a peg in its socket
motor = str(PARAM(lambda: motor, "130"))           # 130 | rf300
shaft_d = float(PARAM(lambda: shaft_d, 2.0))
pipe_od = float(PARAM(lambda: pipe_od, 21.3))
mast_len = float(PARAM(lambda: mast_len, 180.0))
tail_len = float(PARAM(lambda: tail_len, 70.0))

rotor_dia = max(120.0, min(rotor_dia, 240.0))
blades = max(2, min(blades, 6))
pitch = max(0.0, min(pitch, 45.0))
chord_tip = max(6.0, min(chord_tip, 24.0))
peg_d = max(5.0, min(peg_d, 8.0))
fit = max(0.05, min(fit, 0.4))
shaft_d = max(1.5, min(shaft_d, 3.2))
pipe_od = max(16.0, min(pipe_od, 34.0))
mast_len = max(60.0, min(mast_len, 240.0))
tail_len = max(40.0, min(tail_len, 120.0))

# Motor cans: diameter, width across the flats, body length.
MOTORS = {"130": (20.4, 15.1, 25.2), "rf300": (24.4, 24.4, 12.4)}
CAN_D, CAN_FLAT, CAN_L = MOTORS.get(motor, MOTORS["130"])

WALL = 2.4
PRESS = 0.1                         # the shaft bore's interference
HUB_D = 36.0
HUB_R = HUB_D / 2.0
HUB_T = 14.0
SOCKET_DEPTH = 10.0
PEG_LEN = SOCKET_DEPTH - 0.5        # the peg stops short of the socket's end
PLATE_Y0 = SOCKET_DEPTH + 1.5       # the blade's plate starts clear of the hub
SPAR = 10.0                         # the peg runs on under the plate's root
BLADE_T = 2.0
R_PEG = HUB_R - SOCKET_DEPTH + 0.5  # radius of a peg's end in the assembly
BLADE_LEN = rotor_dia / 2.0 - R_PEG
# Adjacent blade roots must not meet in the plane of rotation.
r_root = R_PEG + PLATE_Y0
chord_root = max(12.0, min(chord_root, 28.0, 1.8 * r_root * math.tan(math.pi / blades)))
chord_tip = min(chord_tip, chord_root)

POCKET_W = CAN_FLAT + 2.0 * 0.2
POCKET_H = CAN_D + 2.0 * 0.2
NAC_W = POCKET_W + 2.0 * WALL
NAC_H = POCKET_H + 2.0 * WALL
SOCK_DEPTH = 30.0
SOCK_OD = pipe_od + 2.0 * WALL
Z_HUB = mast_len + 0.5 + 2.0 + WALL + POCKET_H / 2.0
# The nacelle's open front. The yaw axis is x = 0; the motor sits ahead of it,
# far enough that a blade at 45 degrees of pitch still clears the socket by 5 mm.
X_FRONT = min(3.0 - CAN_L,
              -SOCK_OD / 2.0 - 5.0 + 3.0 + HUB_T / 2.0 - peg_d / 2.0
              - math.sin(math.radians(45.0)) * chord_root / 2.0)
X_REAR = max(X_FRONT + CAN_L + 10.0, SOCK_OD / 2.0 + 2.0)
X_SOCK = 0.0                         # yaw axis
SHAFT_OUT = 9.0                      # shaft and bushing beyond the can
X_HUB_BACK = X_FRONT - 3.0
X_HUB = X_HUB_BACK - HUB_T / 2.0     # hub centre


def hub_local():
    """The hub about the origin, its axis along X, its back face at +HUB_T/2."""
    hub = cq.Workplane("YZ", origin=(-HUB_T / 2.0, 0, 0)).circle(HUB_R).extrude(HUB_T)
    spinner = cq.Workplane("XY").add(cq.Solid.makeCone(
        HUB_R - 1.0, 3.0, 0.8 * HUB_R, cq.Vector(-HUB_T / 2.0 + 0.3, 0, 0), cq.Vector(-1, 0, 0)))
    hub = hub.union(spinner)
    bore = (cq.Workplane("YZ", origin=(HUB_T / 2.0 - (HUB_T - 2.0), 0, 0))
            .circle((shaft_d - PRESS) / 2.0).extrude(HUB_T))
    hub = hub.cut(bore)
    for k in range(blades):
        socket = (cq.Workplane("XZ", origin=(0, HUB_R + 1.0, 0))
                  .circle(peg_d / 2.0 + fit).extrude(SOCKET_DEPTH + 1.0)
                  .rotate((0, 0, 0), (1, 0, 0), 360.0 * k / blades))
        hub = hub.cut(socket)
    return hub


def blade_local():
    """One blade lying flat: plate on z = 0..BLADE_T, peg along +Y from y = 0."""
    peg = (cq.Workplane("XZ", origin=(0, 0, peg_d / 2.0)).circle(peg_d / 2.0)
           .extrude(-(PLATE_Y0 + SPAR)))
    plate = (cq.Workplane("XY")
             .polyline([(-chord_root / 2.0, PLATE_Y0), (chord_root / 2.0, PLATE_Y0),
                        (chord_tip / 2.0, BLADE_LEN), (-chord_tip / 2.0, BLADE_LEN)])
             .close().extrude(BLADE_T))
    return peg.union(plate)


def rotor():
    parts = [hub_local().translate((X_HUB, 0, Z_HUB))]
    blade = blade_local().translate((0, 0, -peg_d / 2.0))       # peg axis on Y
    blade = blade.rotate((0, 0, 0), (0, 1, 0), -(90.0 - pitch))  # chord off the plane by pitch
    blade = blade.translate((0, R_PEG, 0))
    for k in range(blades):
        b = blade.rotate((0, 0, 0), (1, 0, 0), 360.0 * k / blades).translate((X_HUB, 0, Z_HUB))
        parts.append(b)
    return cq.Workplane("XY").newObject([s for p in parts for s in p.solids().vals()])


def nacelle():
    body = (cq.Workplane("YZ", origin=(X_FRONT, 0, Z_HUB)).rect(NAC_W, NAC_H)
            .extrude(X_REAR - X_FRONT).edges("|X").fillet(min(NAC_W, NAC_H) / 2.0 - 0.6))
    # The pipe socket, a sleeve under the nacelle.
    z_sock0 = mast_len - SOCK_DEPTH
    z_nac_bottom = Z_HUB - NAC_H / 2.0
    sleeve = (cq.Workplane("XY", origin=(X_SOCK, 0, z_sock0)).circle(SOCK_OD / 2.0)
              .extrude(z_nac_bottom + 1.0 - z_sock0))
    # Tail boom and vane.
    boom = (cq.Workplane("YZ", origin=(X_REAR - 2.0, 0, Z_HUB)).rect(5.0, 8.0)
            .extrude(tail_len + 2.0))
    vane_len = 0.55 * tail_len
    x1 = X_REAR + tail_len
    x0 = x1 - vane_len
    vane_h = 0.9 * vane_len
    vane = (cq.Workplane("XZ", origin=(0, 1.0, 0))
            .polyline([(x0, Z_HUB - 0.3 * vane_h), (x1, Z_HUB - 0.3 * vane_h),
                       (x1, Z_HUB + 0.7 * vane_h), (x0 + 0.5 * vane_len, Z_HUB + 0.7 * vane_h)])
            .close().extrude(2.0))
    body = body.union(sleeve).union(boom).union(vane)

    pocket = (cq.Workplane("YZ", origin=(X_FRONT - 1.0, 0, Z_HUB)).circle(POCKET_H / 2.0)
              .extrude(CAN_L + 1.5))
    if CAN_FLAT < CAN_D:  # a 130 can has two flats; seat them
        pocket = pocket.intersect(cq.Workplane("YZ", origin=(X_FRONT - 2.0, 0, Z_HUB))
                                  .rect(POCKET_W, POCKET_H + 2.0).extrude(CAN_L + 3.0))
    bore = (cq.Workplane("XY", origin=(X_SOCK, 0, z_sock0 - 1.0)).circle(pipe_od / 2.0 + 0.3)
            .extrude(SOCK_DEPTH + 1.5))
    # The leads: from the back of the motor, along the axis to above the yaw
    # axis, then down into the pipe.
    can_back = X_FRONT + CAN_L
    if can_back < X_SOCK + 3.0:
        lead = (cq.Workplane("YZ", origin=(can_back - 0.5, 0, Z_HUB)).circle(4.0)
                .extrude(X_SOCK + 3.0 - can_back + 0.5))
        body = body.cut(lead)
    wires = (cq.Workplane("XY", origin=(X_SOCK, 0, mast_len)).circle(2.5)
             .extrude(Z_HUB - mast_len))
    return body.cut(pocket).cut(bore).cut(wires)


def mast():
    foot_r = max(45.0, 2.0 * pipe_od)
    foot = cq.Workplane("XY").circle(foot_r).extrude(5.0)
    flare = cq.Workplane("XY").add(cq.Solid.makeCone(
        pipe_od, pipe_od / 2.0, 16.0, cq.Vector(0, 0, 4.5), cq.Vector(0, 0, 1)))
    tube = cq.Workplane("XY").circle(pipe_od / 2.0).extrude(mast_len)
    body = foot.union(flare).union(tube)
    bore = cq.Workplane("XY", origin=(0, 0, -1.0)).circle(pipe_od / 2.0 - WALL).extrude(mast_len + 2.0)
    slot = cq.Workplane("XY", origin=(0, 0, -1.0)).center(foot_r / 2.0, 0).rect(foot_r + 2.0, 6.0).extrude(3.5)
    return body.cut(bore).cut(slot)


def hub_print():
    """The hub standing on its back face, spinner up."""
    return hub_local().rotate((0, 0, 0), (0, 1, 0), 90.0).translate((0, 0, HUB_T / 2.0))


result = {"rotor": rotor, "nacelle": nacelle, "mast": mast, "hub": hub_print,
          "blade": blade_local}[target_part]()
