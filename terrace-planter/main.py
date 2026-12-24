"""Terrace planter: stacking planters that step back into terraces. CadQuery.

Each tier is a square planter, `step` narrower on every side than the one below.
Four posts inside a tier carry the tier above on pins that pass through holes
in its floor, so the upper tier sits inside the lower one's rim and its
drainage falls onto the soil beneath: water once at the top and it cascades
down the terraces. The top tier has no posts. Every tier prints flat on its
floor, pins up, without supports.

Parts:
  * "stack" the whole stack, `tiers` bodies, tier k standing at
            z = k * (tier_h + GAP), so no two tiers touch. Frame: mm, Z up, the
            origin at the centre of the bottom tier's underside.
  * "tier"  one tier, `tier_index` (0 is the bottom), in its print frame: the
            same frame with its own underside at z = 0.

The `rise` animation walks the number of tiers.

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


target_part = str(PARAM(lambda: target_part, "stack"))  # stack | tier

base = float(PARAM(lambda: base, 220.0))         # bottom tier's outer side
step = float(PARAM(lambda: step, 25.0))          # inset per side, per tier
tiers = int(PARAM(lambda: tiers, 3))
tier_h = float(PARAM(lambda: tier_h, 60.0))
wall = float(PARAM(lambda: wall, 2.4))
drain_dia = float(PARAM(lambda: drain_dia, 6.0))
fit = float(PARAM(lambda: fit, 0.3))             # radial clearance, pin in hole
tier_index = int(PARAM(lambda: tier_index, 0))

base = max(120.0, min(base, 250.0))
step = max(15.0, min(step, 45.0))
tier_h = max(35.0, min(tier_h, 100.0))
wall = max(1.6, min(wall, 4.0))
drain_dia = max(3.0, min(drain_dia, 10.0))
fit = max(0.1, min(fit, 0.6))
MIN_SIDE = 60.0
# As many tiers as the base and step allow, never fewer than one.
tiers = max(1, min(tiers, 5, 1 + int((base - MIN_SIDE) // (2.0 * step))))
tier_index = max(0, min(tier_index, tiers - 1))

FLOOR = max(wall, 3.0)
POST_R = 8.0
PIN_D = 8.0
PIN_LEN = FLOOR + 3.0           # through the floor above and 3 mm into its soil
INSET = POST_R + wall + 2.0     # a post's centre, in from the next tier's corner
GAP = 0.2                       # stack view only: daylight between tiers


def side(k):
    return base - 2.0 * k * step


def tier(k):
    s = side(k)
    r = min(8.0, s / 4.0)
    body = (cq.Workplane("XY").rect(s, s).extrude(tier_h)
            .edges("|Z").fillet(r))
    cavity = (cq.Workplane("XY", origin=(0, 0, FLOOR)).rect(s - 2.0 * wall, s - 2.0 * wall)
              .extrude(tier_h).edges("|Z").fillet(max(0.5, r - wall)))
    body = body.cut(cavity)

    # Drainage on the axes, clear of every post and pin on the diagonals.
    holes = [(0.0, 0.0), (s / 4.0, 0.0), (-s / 4.0, 0.0), (0.0, s / 4.0), (0.0, -s / 4.0)]
    for x, y in holes:
        drain = (cq.Workplane("XY", origin=(x, y, -1.0)).circle(drain_dia / 2.0)
                 .extrude(FLOOR + 2.0))
        body = body.cut(drain)

    # Holes for the pins of the tier below.
    if k > 0:
        p = s / 2.0 - INSET
        for sx in (1, -1):
            for sy in (1, -1):
                hole = (cq.Workplane("XY", origin=(sx * p, sy * p, -1.0))
                        .circle(PIN_D / 2.0 + fit).extrude(FLOOR + 2.0))
                body = body.cut(hole)

    # Posts and pins for the tier above.
    if k < tiers - 1:
        q = side(k + 1) / 2.0 - INSET
        for sx in (1, -1):
            for sy in (1, -1):
                post = (cq.Workplane("XY", origin=(sx * q, sy * q, FLOOR - 0.5))
                        .circle(POST_R).extrude(tier_h - FLOOR + 0.5))
                pin = (cq.Workplane("XY", origin=(sx * q, sy * q, tier_h - 0.5))
                       .circle(PIN_D / 2.0).extrude(PIN_LEN + 0.5))
                body = body.union(post).union(pin)
    return body


def stack():
    solids = []
    for k in range(tiers):
        solids += tier(k).translate((0, 0, k * (tier_h + GAP))).solids().vals()
    return cq.Workplane("XY").newObject(solids)


result = stack() if target_part == "stack" else tier(tier_index)
