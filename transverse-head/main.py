"""Transverse flute head · Cabeza de flauta travesera · CERN-OHL-W-2.0

Side-blown flute. A closed crown precedes the embouchure. The blowing edge is in the upper lip of an oval opening.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 211))
bore = float(PARAM(lambda: bore, 19))
wall = float(PARAM(lambda: wall, 0.75))
plug = float(PARAM(lambda: plug, 21))
setback = float(PARAM(lambda: setback, 17.1))
across = float(PARAM(lambda: across, 11.8))
span = float(PARAM(lambda: span, 10.2))
lift = float(PARAM(lambda: lift, 3.1))

r = bore / 2
outer = r + wall
rise = outer + lift
center = plug + setback
sleeve_blank = (
    cq.Workplane("XY").circle(outer).extrude(length).translate((0, 0, -(length) / 2))
)
sleeve = sleeve_blank.translate((0, 0, (length) * (0.5)))
crown_blank = (
    cq.Workplane("XY")
    .circle(outer + 1.3)
    .extrude(wall * 1.5)
    .translate((0, 0, -(wall * 1.5) / 2))
)
crown = crown_blank.translate((0, 0, (wall * 1.5) * (0.5)))
head = crown.union(sleeve)
outline = cq.Workplane("XZ").center(0, center).ellipse(across * 0.91, span * 1.28)
lip = outline.extrude(rise)
padded = head.union(lip)
duct_blank = (
    cq.Workplane("XY")
    .circle(r)
    .extrude(length - plug + 1)
    .translate((0, 0, -(length - plug + 1) / 2))
)
duct = duct_blank.translate((0, 0, (plug) + ((length - plug + 1) * (0.5))))
airway = padded.cut(duct)
window = cq.Workplane("XZ").center(0, center).ellipse(across / 2, span / 2)
hole = window.extrude(rise + 1)
head_joint = airway.cut(hole)
result = head_joint
