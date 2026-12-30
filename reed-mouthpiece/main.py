"""Single reed mouthpiece · Boquilla de lengüeta simple · CERN-OHL-W-2.0

An eccentric aperture leaves a thin reed side and a thicker beak above it. The flexible side joins a circular bore at the chamber.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 14.7))
lip = float(PARAM(lambda: lip, 13.5))
gap = float(PARAM(lambda: gap, 1.31))
wall = float(PARAM(lambda: wall, 3.5))
stock = float(PARAM(lambda: stock, 0.67))
length = float(PARAM(lambda: length, 76))

r = bore / 2
s = r + wall
chamber = length * 0.57
table = -r * 0.42
outline = (
    cq.Workplane("XY")
    .center(0, table)
    .ellipse(lip / 2 + wall * 0.5, gap / 2 + stock + wall * 0.36)
)
outside = cq.Workplane("XY").center(0, 0).circle(s)
socket = cq.Workplane("XY").center(0, 0).circle(s)
housing_station_1 = outside.val().translate((0, 0, chamber))
housing_station_2 = socket.val().translate((0, 0, length))
housing = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([outline.val(), housing_station_1, housing_station_2], True)]
)
entrance = (
    cq.Workplane("XY").center(0, table - wall * 0.36).ellipse(lip * 0.41, gap / 2)
)
through = cq.Workplane("XY").center(0, 0).circle(r)
duct = cq.Workplane("XY").center(0, 0).circle(r)
transition_station_1 = through.val().translate((0, 0, chamber))
transition_station_2 = duct.val().translate((0, 0, length))
transition = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeLoft(
            [entrance.val(), transition_station_1, transition_station_2], True
        )
    ]
)
open = housing.cut(transition)
strap_profile = (
    cq.Workplane("XZ")
    .polyline(
        (
            (s - 0.6, length * 0.67),
            (s + 1.17, length * 0.67),
            (s + 1.17, length * 0.76),
            (s - 0.6, length * 0.76),
        )
    )
    .close()
)
strap = strap_profile.revolve(360, (0, 0), (0, 1))
mouthpiece = open.union(strap)
result = mouthpiece
