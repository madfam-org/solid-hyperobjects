"""
Escape Wheel — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

The last wheel of a clock's train: the one the escapement lets past one tooth at a time.
This is the wheel of a dead-beat escapement: pointed teeth whose leading face is cut back,
so that nothing but the tip ever touches a pallet.

Model frame, shared with `escapement-pallets`: millimetres, the origin on the wheel's axis on
its lower face, +z toward the viewer. Tooth 0 has its leading corner on +x. Seen from +z the
wheel turns CLOCKWISE.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


teeth = int(PARAM(lambda: teeth, 30))
outer_dia = float(PARAM(lambda: outer_dia, 80.0))
tooth_height = float(PARAM(lambda: tooth_height, 8.0))
tip_width = float(PARAM(lambda: tip_width, 0.5))
undercut = float(PARAM(lambda: undercut, 1.6))
tooth_base = float(PARAM(lambda: tooth_base, 5.0))
rim_width = float(PARAM(lambda: rim_width, 4.0))
spokes = int(PARAM(lambda: spokes, 5))
spoke_width = float(PARAM(lambda: spoke_width, 4.0))
hub_dia = float(PARAM(lambda: hub_dia, 14.0))
bore = float(PARAM(lambda: bore, 3.0))
thickness = float(PARAM(lambda: thickness, 3.0))

SINK = 1.0  # each tooth and spoke runs this far into the rim, so a join is never a touch

r_tip = outer_dia / 2.0
r_rim = r_tip - tooth_height
r_inner = r_rim - rim_width


def disc(radius):
    return cq.Workplane("XY").circle(radius).extrude(thickness)


# One tooth. The leading corner is on +x at the full radius. The leading face falls back by
# `undercut` over the tooth's height, and by the same slope on into the rim.
heel = undercut * (tooth_height + SINK) / tooth_height
tooth = (
    cq.Workplane("XY")
    .polyline([
        (r_tip, 0.0),
        (r_tip - tip_width * tip_width / (2.0 * r_tip), tip_width),
        (r_rim - SINK, heel + tooth_base),
        (r_rim - SINK, heel),
    ])
    .close()
    .extrude(thickness)
)

result = disc(r_rim).cut(disc(r_inner))
for k in range(teeth):
    result = result.union(tooth.rotate((0, 0, 0), (0, 0, 1), k * 360.0 / teeth))
spoke = (
    cq.Workplane("XY")
    .box(r_inner + SINK, spoke_width, thickness, centered=(False, True, False))
)
for k in range(spokes):
    result = result.union(spoke.rotate((0, 0, 0), (0, 0, 1), k * 360.0 / spokes))
result = result.union(disc(hub_dia / 2.0)).cut(disc(bore / 2.0))
