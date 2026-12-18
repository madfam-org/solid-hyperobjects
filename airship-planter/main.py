"""Airship planter: a hanging (or standing) planter shaped as an airship. CadQuery.

The envelope is the pot: an ellipsoid of revolution, open on top over the middle
of its length, with a flat floor that lets it stand on a shelf and drains into
the gondola below. The gondola is the drip tray, and a second, shallow planter:
it snaps under the envelope on two pylons whose split heads click through the
envelope's floor. Two eyes on the nose and tail caps take the hanging cords.
Four stern fins, set as an X, keep the read of an airship.

Parts, in one shared frame (mm): the envelope's axis runs along X with the
nose towards -X; Z is up and the axis is at z = 0.
  * "envelope" one body: shell, floor, eyes, fins.
  * "gondola"  one body: tray, two pylons with split snap heads. It hangs
               `gondola_gap` below the envelope's floor, at z_flat.

The `stretch` animation walks envelope_len.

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


target_part = str(PARAM(lambda: target_part, "envelope"))  # envelope | gondola

envelope_len = float(PARAM(lambda: envelope_len, 180.0))
envelope_dia = float(PARAM(lambda: envelope_dia, 80.0))
wall = float(PARAM(lambda: wall, 2.4))
opening = float(PARAM(lambda: opening, 0.5))           # open fraction of the length
drain_dia = float(PARAM(lambda: drain_dia, 5.0))
gondola_len = float(PARAM(lambda: gondola_len, 70.0))
gondola_h = float(PARAM(lambda: gondola_h, 22.0))
gondola_gap = float(PARAM(lambda: gondola_gap, 14.0))
cord_hole = float(PARAM(lambda: cord_hole, 4.5))
fit = float(PARAM(lambda: fit, 0.3))                   # radial clearance at the snaps

envelope_len = max(120.0, min(envelope_len, 260.0))
envelope_dia = max(50.0, min(envelope_dia, min(110.0, 0.6 * envelope_len)))
wall = max(1.6, min(wall, 4.0))
opening = max(0.3, min(opening, 0.55))   # wider would notch the fins
drain_dia = max(3.0, min(drain_dia, 8.0))
gondola_len = max(40.0, min(gondola_len, 0.52 * envelope_len))
gondola_h = max(14.0, min(gondola_h, 40.0))
gondola_gap = max(8.0, min(gondola_gap, 30.0))
cord_hole = max(3.0, min(cord_hole, 8.0))
fit = max(0.1, min(fit, 0.6))

A = envelope_len / 2.0
B = envelope_dia / 2.0
Z_FLAT = -0.85 * B                  # the floor's underside
FLOOR = max(wall, 3.0)
Z_OPEN = 0.35 * B                   # the opening's rim
OPEN_HALF = opening * A
EYE_X = OPEN_HALF + 0.35 * (A - OPEN_HALF)
EYE_W = 12.0
EYE_T = 5.0
PIN_X = gondola_len / 2.0 - 8.0     # the two pylons
NECK = 6.0
HEAD_H = 4.0
GONDOLA_W = 0.42 * envelope_dia
Z_G_TOP = Z_FLAT - gondola_gap


def r_env(x):
    """Envelope radius at x."""
    return B * math.sqrt(max(0.0, 1.0 - (x / A) ** 2))


def ellipsoid(a, b):
    return (cq.Workplane("XY").moveTo(a, 0).ellipseArc(a, b, 0, 180).close()
            .revolve(360, (0, 0, 0), (1, 0, 0)))


def envelope():
    body = ellipsoid(A, B)

    # Stern fins as an X, roots inside the wall.
    x1, x2 = 0.55 * A, 0.92 * A
    fin_h = 0.35 * B
    root = [(x1 + (x2 - x1) * i / 7.0, r_env(x1 + (x2 - x1) * i / 7.0) - 0.6) for i in range(8)]
    outline = root + [(x2, r_env(x2) + 0.5 * fin_h), (x1 + 0.3 * (x2 - x1), r_env(x1) + fin_h)]
    for k in range(4):
        fin = (cq.Workplane("XY").polyline(outline).close().extrude(1.0, both=True)
               .rotate((0, 0, 0), (1, 0, 0), 45.0 + 90.0 * k))
        body = body.union(fin)

    # Cord eyes on the nose and tail caps.
    for x in (-EYE_X, EYE_X):
        z_low = r_env(x) - 0.6 * wall
        eye = (cq.Workplane("XZ", origin=(0, EYE_T / 2.0, 0))
               .center(x, z_low + 8.0).slot2D(16.0, EYE_W, 90).extrude(EYE_T))
        body = body.union(eye)

    # Flat floor: keep only what is above the floor's underside.
    keep = (cq.Workplane("XY", origin=(0, 0, Z_FLAT))
            .rect(envelope_len + 20.0, envelope_dia + 60.0).extrude(B + 40.0))
    body = body.intersect(keep)

    # The pot's cavity stops a floor's thickness above the flat.
    cavity = ellipsoid(A - wall, B - wall).intersect(
        cq.Workplane("XY", origin=(0, 0, Z_FLAT + FLOOR))
        .rect(envelope_len, envelope_dia).extrude(2.0 * B))
    body = body.cut(cavity)

    # A mooring nub at the nose and a tail boss, each reaching into the cavity:
    # they cover the four points where the shell's surfaces close on the axis
    # (an exposed pole tessellates into a degenerate triangle).
    for x0, x1 in ((-A - 3.0, -(A - wall) + 2.5), ((A - wall) - 2.5, A + 3.0)):
        plug = cq.Workplane("YZ", origin=(x0, 0, 0)).circle(3.5).extrude(x1 - x0)
        body = body.union(plug)

    # The opening over the middle of the length.
    top = (cq.Workplane("XY", origin=(0, 0, Z_OPEN))
           .rect(2.0 * OPEN_HALF, envelope_dia + 10.0).extrude(B + 10.0))
    body = body.cut(top)

    # Eye holes, drain holes, snap holes.
    for x in (-EYE_X, EYE_X):
        hole = (cq.Workplane("XZ", origin=(x, EYE_T, r_env(x) - 0.6 * wall + 10.0))
                .circle(cord_hole / 2.0).extrude(2.0 * EYE_T))
        body = body.cut(hole)
    for x in (-PIN_X / 2.0, 0.0, PIN_X / 2.0):
        drain = (cq.Workplane("XY", origin=(x, 0, Z_FLAT - 1.0))
                 .circle(drain_dia / 2.0).extrude(FLOOR + 2.0))
        body = body.cut(drain)
    for x in (-PIN_X, PIN_X):
        snap = (cq.Workplane("XY", origin=(x, 0, Z_FLAT - 1.0))
                .circle(NECK / 2.0 + fit).extrude(FLOOR + 2.0))
        body = body.cut(snap)
    return body


def gondola():
    w = max(wall, 2.0)
    z0 = Z_G_TOP - gondola_h
    r_end = min(GONDOLA_W / 2.0 - 0.5, 10.0)
    tray = (cq.Workplane("XY", origin=(0, 0, z0)).rect(gondola_len, GONDOLA_W)
            .extrude(gondola_h).edges("|Z").fillet(r_end))
    inside = (cq.Workplane("XY", origin=(0, 0, z0 + 2.0)).rect(gondola_len - 2 * w, GONDOLA_W - 2 * w)
              .extrude(gondola_h).edges("|Z").fillet(max(0.5, r_end - w)))
    body = tray.cut(inside)

    # Three windows a side, as shallow recesses.
    pane_w = (gondola_len - 2.0 * r_end) / 4.0
    for side in (1, -1):
        for i in range(3):
            x = -gondola_len / 2.0 + r_end + (i + 0.5) * (gondola_len - 2.0 * r_end) / 3.0
            pane = (cq.Workplane("XZ", origin=(x, side * (GONDOLA_W / 2.0 + 1.0) + (1.6 if side < 0 else 0.0), z0 + 0.6 * gondola_h))
                    .rect(pane_w, 0.3 * gondola_h).extrude(1.6))
            body = body.cut(pane)

    # Pylons with split snap heads.
    head_r0 = NECK / 2.0 + fit + 0.7
    z_head = Z_FLAT + FLOOR + 0.4
    for x in (-PIN_X, PIN_X):
        pylon = (cq.Workplane("XY", origin=(x, 0, z0 + 1.5)).circle(3.5)
                 .extrude(Z_FLAT - 0.2 - (z0 + 1.5)))
        neck = (cq.Workplane("XY", origin=(x, 0, Z_FLAT - 0.5)).circle(NECK / 2.0)
                .extrude(z_head - (Z_FLAT - 0.5) + 0.3))
        head = cq.Workplane("XY").add(cq.Solid.makeCone(
            head_r0, 2.0, HEAD_H, cq.Vector(x, 0, z_head), cq.Vector(0, 0, 1)))
        body = body.union(pylon).union(neck).union(head)
        split = (cq.Workplane("XY", origin=(x, 0, Z_FLAT - 2.0)).rect(2.0 * head_r0 + 2.0, 1.6)
                 .extrude(z_head + HEAD_H + 1.0 - (Z_FLAT - 2.0)))
        body = body.cut(split)
    return body


result = {"envelope": envelope, "gondola": gondola}[target_part]()
