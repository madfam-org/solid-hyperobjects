"""Hex tile set: hexagonal tiles joined by butterfly keys. CadQuery.

Every tile is a hexagonal prism with a dovetail pocket under each of its six
edges, open to the underside. A butterfly (bowtie) key pressed into two facing
pockets locks two tiles edge to edge: pulled apart, the key's wide ends catch
on the pockets' narrow necks. The top stays clean, with an optional recess for
a cork or felt inlay, so the tiles serve as coasters, a desk tray or wall
tiles. Tiles butt flush; a set grows from a centre tile ring by ring, like a
honeycomb.

Parts:
  * "set"  the tiles of `rings` rings (7 or 19) and the keys of every inner
           edge, spread by `explode` (0 is whole, 1 is exploded: the keys drop
           out of their pockets first, then the tiles move out). 12*rings^2 + 6*rings + 1 bodies. Tiles stand
           SEAM apart, keys sit clear of their pockets, so no two bodies touch.
  * "tile" one tile in its print frame: underside at z = 0, centred.
  * "key"  one key in its print frame: lying flat at z = 0, centred.

Frame: mm, Z up. A tile's vertices point along +-X; its edges face the
directions 30 + 60*i degrees.

The `assemble` animation walks explode from 1 to 0: exploded to whole.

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


target_part = str(PARAM(lambda: target_part, "set"))  # set | tile | key

tile_ff = float(PARAM(lambda: tile_ff, 90.0))        # across the flats
tile_t = float(PARAM(lambda: tile_t, 6.0))
key_depth = float(PARAM(lambda: key_depth, 3.0))     # pocket depth from the underside
inlay_depth = float(PARAM(lambda: inlay_depth, 1.0))  # top recess for cork or felt
fit = float(PARAM(lambda: fit, 0.15))                # key undersize, all round
rings = int(PARAM(lambda: rings, 1))
explode = float(PARAM(lambda: explode, 0.0))

tile_ff = max(40.0, min(tile_ff, 150.0))
tile_t = max(4.0, min(tile_t, 12.0))
key_depth = max(2.0, min(key_depth, tile_t - 1.5))
inlay_depth = max(0.0, min(inlay_depth, tile_t - key_depth - 1.2))
fit = max(0.08, min(fit, 0.4))
rings = max(1, min(rings, 2))
explode = max(0.0, min(explode, 1.0))

SEAM = 0.1                       # set view only: daylight between tiles
NECK = 0.12 * tile_ff            # the key's waist, at the seam
WIDE = 0.22 * tile_ff            # the key's ends
HALF = 0.12 * tile_ff            # seam to a key's end
SLOPE = (WIDE - NECK) / (2.0 * HALF)
KEY_T = key_depth - 0.4
INLAY_INSET = 5.0
SPREAD = 0.5                     # extra centre spacing at explode = 1, in tile pitches
DROP = 2.5 * tile_t              # how far keys fall, by explode = KEY_STAGE
KEY_STAGE = 0.3
CIRCUM = tile_ff / math.cos(math.radians(30))


def tile():
    body = (cq.Workplane("XY").polygon(6, CIRCUM).extrude(tile_t)
            .edges(">Z").fillet(min(0.8, tile_t / 6.0)))
    a = tile_ff / 2.0
    for i in range(6):
        pocket = (cq.Workplane("XY", origin=(0, 0, -1.0))
                  .polyline([(-(NECK / 2.0 - SLOPE), a + 1.0), (NECK / 2.0 - SLOPE, a + 1.0),
                             (WIDE / 2.0, a - HALF), (-WIDE / 2.0, a - HALF)])
                  .close().extrude(key_depth + 1.0)
                  .rotate((0, 0, 0), (0, 0, 1), -60.0 + 60.0 * i))
        body = body.cut(pocket)
    if inlay_depth > 0.0:
        inlay = (cq.Workplane("XY", origin=(0, 0, tile_t - inlay_depth))
                 .polygon(6, (tile_ff - 2.0 * INLAY_INSET) / math.cos(math.radians(30)))
                 .extrude(inlay_depth + 1.0))
        body = body.cut(inlay)
    return body


def key():
    """A bowtie centred on the origin, its waist along X, undersized by `fit`."""
    outline = [(-WIDE / 2.0, -HALF), (WIDE / 2.0, -HALF), (NECK / 2.0, 0.0),
               (WIDE / 2.0, HALF), (-WIDE / 2.0, HALF), (-NECK / 2.0, 0.0)]
    return (cq.Workplane("XY").polyline(outline).close()
            .offset2D(-fit, "intersection").extrude(KEY_T))


def cells():
    """Axial cells of a hexagonal patch of `rings` rings."""
    out = []
    for q in range(-rings, rings + 1):
        for r in range(-rings, rings + 1):
            if max(abs(q), abs(r), abs(q + r)) <= rings:
                out.append((q, r))
    return out


def centre(q, r):
    pitch = tile_ff + SEAM
    e1 = (pitch * math.cos(math.radians(30)), pitch * math.sin(math.radians(30)))
    return (q * e1[0], q * e1[1] + r * pitch)


def tile_set():
    # Two stages, so a key never shifts sideways while it is still in its
    # pockets: up to explode = KEY_STAGE the keys only drop; after it, the
    # tiles spread.
    key_out = min(1.0, explode / KEY_STAGE)
    grow = 1.0 + SPREAD * max(0.0, (explode - KEY_STAGE) / (1.0 - KEY_STAGE))
    one_tile = tile()
    one_key = key()
    solids = []
    patch = cells()
    for q, r in patch:
        x, y = centre(q, r)
        solids += one_tile.translate((x * grow, y * grow, 0)).solids().vals()
    members = set(patch)
    for q, r in patch:
        # Each inner edge once: towards the three neighbours ahead.
        for dq, dr in ((1, 0), (0, 1), (-1, 1)):
            if (q + dq, r + dr) not in members:
                continue
            x0, y0 = centre(q, r)
            x1, y1 = centre(q + dq, r + dr)
            angle = math.degrees(math.atan2(y1 - y0, x1 - x0))
            mx, my = (x0 + x1) / 2.0 * grow, (y0 + y1) / 2.0 * grow
            k = (one_key.rotate((0, 0, 0), (0, 0, 1), angle - 90.0)
                 .translate((mx, my, 0.2 - DROP * key_out)))
            solids += k.solids().vals()
    return cq.Workplane("XY").newObject(solids)


result = {"set": tile_set, "tile": tile, "key": key}[target_part]()
