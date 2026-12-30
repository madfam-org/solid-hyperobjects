"""Double reed · Lengüeta doble · CERN-OHL-W-2.0

A reed and chamber represented by matched concentric transitions. The tip aspect ratio, gap and elastic span affect the pressure law.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 5.9))
lip = float(PARAM(lambda: lip, 12))
gap = float(PARAM(lambda: gap, 1.14))
skin = float(PARAM(lambda: skin, 0.62))
length = float(PARAM(lambda: length, 39))

outer_tip = (
    cq.Workplane("XY").center(0, 0).ellipse((lip / 2) + (skin), (gap / 2) + (skin))
)
outer_root = cq.Workplane("XY").center(0, 0).circle((bore / 2) + (skin))
outer_station_1 = outer_root.val().translate((0, 0, length))
outer = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([outer_tip.val(), outer_station_1], True)]
)
inner_tip = cq.Workplane("XY").center(0, 0).ellipse((lip / 2) + (0), (gap / 2) + (0))
inner_root = cq.Workplane("XY").center(0, 0).circle((bore / 2) + (0))
inner_station_1 = inner_root.val().translate((0, 0, length))
inner = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([inner_tip.val(), inner_station_1], True)]
)
head = outer.cut(inner)
result = head
