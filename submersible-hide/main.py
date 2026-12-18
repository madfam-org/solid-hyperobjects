"""Submersible hide: an aquarium cave and bubbler in a submersible's form. CadQuery.

A hollow hull, open underneath, sits on the substrate as a cave for small fish
and shrimp; its portholes are the doors. The conning tower ("sail") is a sealed
air chamber: standard 4/6 mm airline tubing pushes into a socket at its rear,
and the air leaves through a row of small holes on its top as a stream of
bubbles. Two vents on the hull's crown let trapped air out so it sinks.

One part, "hull" (one body), in its own frame (mm): the hull's axis runs along
X, the bow towards -X; Z is up and z = 0 is the flat keel, the plane it stands
on. The hull's axis is at z = 0.75 * R, so a quarter of its radius is cut away
to make the keel and open the cave to the substrate.

The `ports-open` animation walks port_dia: the doors open.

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


target_part = str(PARAM(lambda: target_part, "hull"))

length = float(PARAM(lambda: length, 140.0))          # bow to stern
hull_dia = float(PARAM(lambda: hull_dia, 56.0))       # hull diameter
wall = float(PARAM(lambda: wall, 2.4))
port_count = int(PARAM(lambda: port_count, 3))        # portholes per side
port_dia = float(PARAM(lambda: port_dia, 20.0))       # porthole (door) diameter
airline_od = float(PARAM(lambda: airline_od, 6.0))    # airline tubing outside diameter
grip = float(PARAM(lambda: grip, 0.3))                # socket undersize that grips the tube
bubble_holes = int(PARAM(lambda: bubble_holes, 5))    # diffuser holes on the sail

length = max(80.0, min(length, 220.0))
hull_dia = max(36.0, min(hull_dia, min(90.0, length * 0.5)))
wall = max(1.6, min(wall, 4.0))
port_count = max(1, min(port_count, 5))
grip = max(0.0, min(grip, 0.8))
airline_od = max(4.0, min(airline_od, 7.0))
bubble_holes = max(0, min(bubble_holes, 10))

R = hull_dia / 2.0
ZC = 0.75 * R                     # height of the hull's axis above the keel
TAIL = 0.22 * length              # length of the tapered stern
TAIL_R = 0.35 * R                 # stern radius where the propeller sits
X_BOW = -length / 2.0
X_STERN = length / 2.0
X_PORTS_A = X_BOW + R             # ports stay on the straight part of the hull
X_PORTS_B = X_STERN - TAIL
PORT_PITCH = (X_PORTS_B - X_PORTS_A) / port_count
port_dia = max(6.0, min(port_dia, PORT_PITCH - 3.0, 2.0 * ZC - 4.0, 2.0 * (R - wall) - 4.0))

# The sail is narrow enough that its floor sits inside the hull's wall.
SAIL_W = min(0.6 * R, 1.8 * math.sqrt(max(1.0, R * R - (R - wall + 0.6) ** 2)))
SAIL_L = 0.25 * length
SAIL_H = 0.55 * R
SAIL_X0 = -0.05 * length - SAIL_L / 2.0
SAIL_X1 = SAIL_X0 + SAIL_L
SAIL_BOTTOM = R - wall + 0.3      # relative to the axis
SAIL_TOP = R + SAIL_H
SIDE = 1.6                        # sail wall
ROOF = 2.0                        # sail roof
CHAMBER_FLOOR = SAIL_BOTTOM + 1.2
SAIL_FILLET = min(SAIL_W / 2.0 - 0.5, 6.0)
BUBBLE_D = 1.0


def taper_r(x):
    """Outer radius along the tapered stern."""
    t = (x - (X_STERN - TAIL)) / TAIL
    return R + (TAIL_R - R) * t


def profile_solid(radius, x_bow, x_tail, r_end, x_end):
    """A hull of revolution about X: a hemispherical bow, a straight body and
    a conical stern."""
    c = math.cos(math.radians(45))
    return (cq.Workplane("XY")
            .moveTo(x_bow, 0)
            .threePointArc((x_bow + radius - radius * c, radius * c), (x_bow + radius, radius))
            .lineTo(x_tail, radius)
            .lineTo(x_end, r_end)
            .lineTo(x_end, 0)
            .close()
            .revolve(360, (0, 0, 0), (1, 0, 0)))


def hull():
    outer = profile_solid(R, X_BOW, X_STERN - TAIL, TAIL_R, X_STERN)
    inner_end = X_STERN - 1.5 * wall
    inner = profile_solid(R - wall, X_BOW + wall, X_STERN - TAIL,
                          max(1.5, TAIL_R - wall), inner_end)
    body = outer.cut(inner)

    # The sail, its floor inside the hull's wall.
    sail = (cq.Workplane("XY", origin=(0, 0, SAIL_BOTTOM))
            .center((SAIL_X0 + SAIL_X1) / 2.0, 0)
            .rect(SAIL_L, SAIL_W).extrude(SAIL_TOP - SAIL_BOTTOM)
            .edges("|Z").fillet(SAIL_FILLET))
    body = body.union(sail)

    # The airline socket on the sail's rear face, half-way up the chamber.
    z_air = (CHAMBER_FLOOR + SAIL_TOP - ROOF) / 2.0
    boss_d = airline_od + 4.0
    boss = (cq.Workplane("YZ", origin=(SAIL_X1 - 1.0, 0, 0)).center(0, z_air)
            .circle(boss_d / 2.0).extrude(9.0))
    body = body.union(boss)

    # Stern planes: four fins on the taper, their roots inside the wall.
    x1, x2 = X_STERN - 0.7 * TAIL, X_STERN - 1.0
    r_fin = taper_r(x1) + 0.25 * R
    fin_outline = [(x1, taper_r(x1) - 0.8), (x2, taper_r(x2) - 0.8), (x2, r_fin),
                   (x1 + 0.3 * (x2 - x1), r_fin)]
    for k in range(4):
        fin = (cq.Workplane("XY").polyline(fin_outline).close()
               .extrude(1.0, both=True)
               .rotate((0, 0, 0), (1, 0, 0), 45.0 + 90.0 * k))
        body = body.union(fin)

    # Propeller: a hub on the stern face and three twisted blades.
    hub = cq.Workplane("YZ", origin=(X_STERN - 1.0, 0, 0)).circle(TAIL_R * 0.7).extrude(5.0)
    body = body.union(hub)
    for k in range(3):
        blade = (cq.Workplane("XY", origin=(X_STERN + 2.5, 0, 0))
                 .center(0, TAIL_R * 0.4 + 0.3 * R)
                 .rect(2.0, 0.6 * R).extrude(0.2 * R, both=True)
                 .rotate((X_STERN + 2.5, 0, 0), (X_STERN + 2.5, 1, 0), 30.0)
                 .rotate((0, 0, 0), (1, 0, 0), 120.0 * k))
        body = body.union(blade)

    # Lift the hull onto its keel.
    body = body.translate((0, 0, ZC))

    # Cuts, all in the keel frame.
    z_axis = ZC
    chamber = (cq.Workplane("XY", origin=(0, 0, z_axis + CHAMBER_FLOOR))
               .center((SAIL_X0 + SAIL_X1) / 2.0, 0)
               .rect(SAIL_L - 2.0 * SIDE, SAIL_W - 2.0 * SIDE)
               .extrude(SAIL_TOP - ROOF - CHAMBER_FLOOR)
               .edges("|Z").fillet(max(0.5, SAIL_FILLET - SIDE)))
    body = body.cut(chamber)

    bore = (cq.Workplane("YZ", origin=(SAIL_X1 + 1.0, 0, 0)).center(0, z_axis + z_air)
            .circle((airline_od - grip) / 2.0).extrude(8.0))
    passage = (cq.Workplane("YZ", origin=(SAIL_X1 - SIDE - 1.0, 0, 0)).center(0, z_axis + z_air)
               .circle(1.25).extrude(SIDE + 3.0))
    body = body.cut(bore).cut(passage)

    if bubble_holes > 0:
        span = SAIL_L - 2.0 * SIDE - 6.0
        for i in range(bubble_holes):
            x = SAIL_X0 + SIDE + 3.0 + (i + 0.5) * span / bubble_holes
            hole = (cq.Workplane("XY", origin=(x, 0, z_axis + SAIL_TOP - ROOF - 0.5))
                    .circle(BUBBLE_D / 2.0).extrude(ROOF + 1.5))
            body = body.cut(hole)

    # Portholes through both sides.
    for i in range(port_count):
        x = X_PORTS_A + (i + 0.5) * PORT_PITCH
        port = (cq.Workplane("XZ", origin=(x, R + 2.0, z_axis))
                .circle(port_dia / 2.0).extrude(2.0 * R + 4.0))
        body = body.cut(port)

    # Two vents on the crown, clear of the sail, so trapped air escapes.
    for x in (X_BOW + 0.6 * R, X_STERN - TAIL - 0.2 * R):
        vent = (cq.Workplane("XY", origin=(x, 0, z_axis + 0.3 * R))
                .circle(1.5).extrude(R))
        body = body.cut(vent)

    # Plugs over the two points where the hull's surfaces close on the axis:
    # a bow light through the nose, and a stern plug inside the cave's tail.
    # An exposed pole tessellates into a degenerate triangle.
    bow = (cq.Workplane("YZ", origin=(X_BOW - 2.0, 0, 0)).center(0, z_axis)
           .circle(3.0).extrude(wall + 4.0))
    plug_x0 = X_STERN - 1.5 * wall - 2.0
    stern = (cq.Workplane("YZ", origin=(plug_x0, 0, 0)).center(0, z_axis)
             .circle(min(2.5, max(1.0, TAIL_R - wall - 0.5))).extrude(X_STERN - 0.5 - plug_x0))
    body = body.union(bow).union(stern)

    # The keel: everything below z = 0 goes, which also opens the cave.
    keel = (cq.Workplane("XY", origin=(0, 0, -R - 10.0))
            .rect(length + 40.0, 2.0 * R + 40.0).extrude(R + 10.0))
    return body.cut(keel)


result = hull()
