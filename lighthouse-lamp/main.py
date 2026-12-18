"""Lighthouse lamp: a table lamp whose body is a lighthouse. CadQuery (B-Rep).

A stock E26/E27 lamp holder and a certified cord set do all the electrical work.
The printed tower carries the holder on a standard lamp nipple (M10x1 in Europe,
1/8 IPS lamp pipe in the Americas: both about 10.3 mm across) through the
gallery deck, and the cord leaves through a notch in the plinth. The lantern is
a translucent shade that sits in a locating ring on the deck and lifts off to
change the bulb. Use LED bulbs only.

Parts, in one shared frame (mm; Z up; the origin is the centre of the plinth's
underside):
  * "tower"   the plinth, the tapered tower with its raised bands, the corbel,
              the gallery deck with its parapet and the lantern's locating ring.
              One body.
  * "lantern" the glazing with its prism rings ("lens rings") and mullions, the
              eave, the roof with vents, and the finial. One body. It stands on
              the deck at z = tower_h + DECK_T + LIFT.

Every solid is a revolved profile plus a few cuts and unions with real overlap,
so it stays watertight. The `rise` animation walks tower_h and the `lens`
animation walks lens_rings.

Sandbox contract: `cq` and `math` are injected; parameters arrive as bare
globals, read through PARAM so the script also runs standalone; the solid is
assigned to `result`.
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


target_part = str(PARAM(lambda: target_part, "tower"))  # tower | lantern

tower_h = float(PARAM(lambda: tower_h, 180.0))        # plinth underside to deck underside
base_dia = float(PARAM(lambda: base_dia, 130.0))      # tower diameter above the plinth
top_dia = float(PARAM(lambda: top_dia, 76.0))         # tower diameter under the corbel
wall = float(PARAM(lambda: wall, 2.4))                # shell wall
bands = int(PARAM(lambda: bands, 3))                  # raised bands on the tower
bulb_dia = float(PARAM(lambda: bulb_dia, 45.0))       # bulb diameter (G45 by default)
bulb_len = float(PARAM(lambda: bulb_len, 78.0))       # bulb length, base included
lens_rings = int(PARAM(lambda: lens_rings, 6))        # prism rings on the lantern
nipple_dia = float(PARAM(lambda: nipple_dia, 10.6))   # hole for the lamp nipple
cord_notch = float(PARAM(lambda: cord_notch, 7.0))    # cord exit in the plinth
fit = float(PARAM(lambda: fit, 0.4))                  # radial clearance, lantern to ring

# Clamp to the manifest's ranges so any slider position builds.
tower_h = max(120.0, min(tower_h, 260.0))
base_dia = max(90.0, min(base_dia, 180.0))
top_dia = max(56.0, min(top_dia, base_dia - 10.0))
wall = max(1.6, min(wall, 4.0))
bands = max(0, min(bands, 8))
bulb_dia = max(35.0, min(bulb_dia, 70.0))
bulb_len = max(55.0, min(bulb_len, 120.0))
lens_rings = max(0, min(lens_rings, 12))
nipple_dia = max(9.8, min(nipple_dia, 13.0))
cord_notch = max(5.0, min(cord_notch, 10.0))
fit = max(0.2, min(fit, 0.8))

# Fixed facts and proportions.
HOLDER_DIA = 40.0      # body of a common E26/E27 holder with its shade ring
HOLDER_H = 38.0        # holder height above the deck
BASE_IN_HOLDER = 20.0  # how far the bulb's base sits inside the holder
CLEAR = 8.0            # radial air gap around holder and bulb
PLINTH_H = 10.0
PLINTH_OUT = 4.0       # plinth step beyond the tower foot
DECK_T = 4.0
PARAPET_H = 9.0
PARAPET_T = 2.0
RING_H = 4.0
RING_T = 2.0
WALKWAY = 9.0
BAND_RISE = 1.2        # how far a band stands proud of the tower
LIFT = 0.2             # gap between deck and lantern, so the parts never touch
EAVE = 4.0
EAVE_T = 2.0

# The lantern is sized from the holder and the bulb.
lantern_ri = max(HOLDER_DIA, bulb_dia) / 2.0 + CLEAR
lantern_ro = lantern_ri + wall
glaze_h = HOLDER_H + bulb_len - BASE_IN_HOLDER + 12.0
roof_h = 0.45 * 2.0 * lantern_ro
finial_r = 0.09 * 2.0 * lantern_ro

# The deck is sized from the lantern and always overhangs the tower top.
ring_ri = lantern_ro + fit
ring_ro = ring_ri + RING_T
r_foot = base_dia / 2.0
r_top = top_dia / 2.0
r_deck = max(r_top + 4.0, ring_ro + WALKWAY + PARAPET_T)
corbel = r_deck - r_top          # a 45 degree corbel under the deck
z_cone_top = tower_h - corbel     # the tapered tower stops here
deck_top = tower_h + DECK_T


def r_cone(z):
    """Tower radius at height z, between the plinth and the corbel."""
    t = (z - PLINTH_H) / (z_cone_top - PLINTH_H)
    return r_foot + (r_top - r_foot) * t


def band_spans():
    """(z_low, z_high) of each raised band, evenly spread up the tower."""
    if bands == 0:
        return []
    span = (z_cone_top - PLINTH_H) / bands
    height = min(12.0, 0.35 * span)
    return [(PLINTH_H + (i + 0.5) * span - height / 2.0,
             PLINTH_H + (i + 0.5) * span + height / 2.0) for i in range(bands)]


def revolve(points):
    """Revolve a closed (r, z) polyline about the Z axis."""
    return cq.Workplane("XZ").polyline(points).close().revolve(360, (0, 0, 0), (0, 1, 0))


def tower():
    outer = [(0.0, 0.0), (r_foot + PLINTH_OUT, 0.0), (r_foot + PLINTH_OUT, PLINTH_H),
             (r_foot, PLINTH_H)]
    for z1, z2 in band_spans():
        outer += [(r_cone(z1), z1), (r_cone(z1) + BAND_RISE, z1),
                  (r_cone(z2) + BAND_RISE, z2), (r_cone(z2), z2)]
    outer += [(r_top, z_cone_top), (r_deck, tower_h),
              (r_deck, deck_top + PARAPET_H), (r_deck - PARAPET_T, deck_top + PARAPET_H),
              (r_deck - PARAPET_T, deck_top), (ring_ro, deck_top),
              (ring_ro, deck_top + RING_H), (ring_ri, deck_top + RING_H),
              (ring_ri, deck_top), (0.0, deck_top)]
    body = revolve(outer)

    # Hollow: the cavity follows the tower one wall in, and stops under the deck.
    cavity = revolve([(0.0, -1.0), (r_foot - wall, -1.0), (r_foot - wall, PLINTH_H),
                      (r_top - wall, z_cone_top), (r_top - wall, tower_h),
                      (0.0, tower_h)])
    body = body.cut(cavity)

    # The lamp nipple passes through the deck.
    nipple = (cq.Workplane("XY", origin=(0, 0, tower_h - 1.0))
              .circle(nipple_dia / 2.0).extrude(DECK_T + 2.0))
    # The cord leaves through the plinth on +X, its top rounded.
    notch_len = PLINTH_OUT + wall + 4.0
    notch = (cq.Workplane("YZ", origin=(r_foot - wall - 2.0, 0, 0))
             .center(0, (cord_notch - 1.0) / 2.0 - 0.5)
             .slot2D(cord_notch * 2.0, cord_notch, 90).extrude(notch_len))
    # The parapet is read as a railing: sixteen openings around it.
    slot_h = PARAPET_H - 4.0
    slots = None
    for i in range(16):
        s = (cq.Workplane("XY", origin=(0, 0, deck_top + 2.0))
             .center(r_deck - PARAPET_T / 2.0, 0)
             .rect(PARAPET_T + 2.0, 3.0).extrude(slot_h)
             .rotate((0, 0, 0), (0, 0, 1), i * 22.5))
        slots = s if slots is None else slots.union(s)
    return body.cut(nipple).cut(notch).cut(slots)


def lantern():
    z0 = deck_top + LIFT
    z_eave = z0 + glaze_h
    z_apex = z_eave + EAVE_T + roof_h

    # The glazing: a wall section, up the outside (with its prism rings) and
    # back down the inside.
    section = [(lantern_ri, z0), (lantern_ro, z0)]
    if lens_rings > 0:
        low, high = z0 + 0.15 * glaze_h, z0 + 0.85 * glaze_h
        pitch = (high - low) / lens_rings
        ridge_h = min(6.0, 0.8 * pitch)
        for i in range(lens_rings):
            zc = low + (i + 0.5) * pitch
            section += [(lantern_ro, zc - ridge_h / 2.0), (lantern_ro + 1.6, zc),
                        (lantern_ro, zc + ridge_h / 2.0)]
    section += [(lantern_ro, z_eave), (lantern_ri, z_eave)]
    glazing = revolve(section)

    # The roof: an eave disc and a truncated cone, hollowed by a smaller cone
    # that leaves a 1 mm lip inside the glazing. Primitives, not a revolved
    # profile, so no surface closes on the axis (an exposed pole tessellates
    # into a degenerate triangle).
    tip = finial_r * 0.8
    eave = (cq.Workplane("XY", origin=(0, 0, z_eave - 0.5))
            .circle(lantern_ro + EAVE).extrude(EAVE_T + 0.5))
    cone = cq.Workplane("XY").add(cq.Solid.makeCone(
        lantern_ro + EAVE, tip, z_apex - (z_eave + EAVE_T - 0.3),
        cq.Vector(0, 0, z_eave + EAVE_T - 0.3), cq.Vector(0, 0, 1)))
    void_top = z_apex - 1.6 * wall
    void = cq.Workplane("XY").add(cq.Solid.makeCone(
        lantern_ri - 1.0, max(1.0, tip - 0.4 * wall), void_top - (z_eave - 1.0),
        cq.Vector(0, 0, z_eave - 1.0), cq.Vector(0, 0, 1)))
    body = glazing.union(eave.union(cone).cut(void))

    # Eight mullions over the glazing, overlapping it.
    for i in range(8):
        m = (cq.Workplane("XY", origin=(0, 0, z0))
             .center(lantern_ro + 0.5, 0).rect(3.0, 2.4).extrude(glaze_h + 0.5)
             .rotate((0, 0, 0), (0, 0, 1), i * 45.0 + 22.5))
        body = body.union(m)

    # Six vents through the roof, low on its slope.
    z_vent = z_eave + EAVE_T + 0.25 * roof_h
    for i in range(6):
        v = (cq.Workplane("YZ", origin=(lantern_ri * 0.4, 0, 0))
             .center(0, z_vent).circle(2.5).extrude(lantern_ro + EAVE + 4.0)
             .rotate((0, 0, 0), (0, 0, 1), i * 60.0))
        body = body.cut(v)

    # The finial: a short post with a rounded top, sunk into the apex.
    knob = (cq.Workplane("XY", origin=(0, 0, z_apex - 1.0)).circle(finial_r)
            .extrude(1.0 + 1.4 * finial_r).faces(">Z").edges().fillet(0.6 * finial_r))
    return body.union(knob)


result = {"tower": tower, "lantern": lantern}[target_part]()
