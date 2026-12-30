"""Folded valve loop · Bomba de válvula plegada · CERN-OHL-W-2.0

Constant bore. Two unequal quarter turns tip a parallel tuning slide through ninety degrees. The open ends stand in the same plane.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 19.2))
wall = float(PARAM(lambda: wall, 0.95))
radius = float(PARAM(lambda: radius, 25.9))
leg = float(PARAM(lambda: leg, 85))
offset = float(PARAM(lambda: offset, 38))
run = float(PARAM(lambda: run, 389))

r = bore / 2
outer = r + wall
s = offset + 2 * radius
a = -s - run
k = 0.7071067811865476
skin_circle = cq.Workplane("XY").center(0, 0).circle(outer)
skin_path = (
    cq.Workplane("XZ")
    .lineTo(0, leg)
    .threePointArc((s * (k - 1), leg + s * k), (-s, leg + s))
    .lineTo(a, leg + s)
    .threePointArc((a - radius, leg + offset + radius), (a, leg + offset))
    .lineTo(-s, leg + offset)
    .threePointArc((-s + k * offset, leg + k * offset), (-2 * radius, leg))
    .lineTo(-2 * radius, 0)
)
skin = (
    cq.Workplane(cq.Plane((0, 0, 0), (-1, 0, 0), (0, 0, 1)))
    .circle(outer)
    .sweep(skin_path, transition="right")
)
passage_circle = cq.Workplane("XY").center(0, 0).circle(r)
passage_path = (
    cq.Workplane("XZ")
    .lineTo(0, leg)
    .threePointArc((s * (k - 1), leg + s * k), (-s, leg + s))
    .lineTo(a, leg + s)
    .threePointArc((a - radius, leg + offset + radius), (a, leg + offset))
    .lineTo(-s, leg + offset)
    .threePointArc((-s + k * offset, leg + k * offset), (-2 * radius, leg))
    .lineTo(-2 * radius, 0)
)
passage = (
    cq.Workplane(cq.Plane((0, 0, 0), (-1, 0, 0), (0, 0, 1)))
    .circle(r)
    .sweep(passage_path, transition="right")
)
loop = skin.cut(passage)
result = loop
