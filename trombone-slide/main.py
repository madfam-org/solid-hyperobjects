"""Trombone slide · Vara de trombón · CERN-OHL-W-2.0

Two parallel legs joined by one semicircular return. Both cut faces are in the z = 0 plane.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 13.9))
wall = float(PARAM(lambda: wall, 0.84))
radius = float(PARAM(lambda: radius, 49))
leg = float(PARAM(lambda: leg, 646))
brace = float(PARAM(lambda: brace, 12))

r = bore / 2
outer = r + wall
other = -2 * radius
skin_circle = cq.Workplane("XY").center(0, 0).circle(outer)
skin_path = (
    cq.Workplane("XZ")
    .lineTo(0, leg)
    .threePointArc((-radius, leg + radius), (other, leg))
    .lineTo(other, 0)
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
    .threePointArc((-radius, leg + radius), (other, leg))
    .lineTo(other, 0)
)
passage = (
    cq.Workplane(cq.Plane((0, 0, 0), (-1, 0, 0), (0, 0, 1)))
    .circle(r)
    .sweep(passage_path, transition="right")
)
grip_blank = (
    cq.Workplane("XY")
    .rect(2 * radius, bore * 0.7)
    .extrude(brace)
    .translate((0, 0, -(brace) / 2))
)
grip = grip_blank.translate((-radius, 0, (brace) * (0.5)))
braced = skin.union(grip)
bow = braced.cut(passage)
result = bow
