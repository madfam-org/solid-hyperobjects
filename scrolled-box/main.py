"""Pegbox and scroll · Clavijero y voluta · CERN-OHL-W-2.0

A hollow pegbox with stepped side walls, turned end scroll and four cross-bored seats. The cheek at x zero meets the end of the neck.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 25))
height = float(PARAM(lambda: height, 22))
wall = float(PARAM(lambda: wall, 4.2))
spacing = float(PARAM(lambda: spacing, 14))
bore = float(PARAM(lambda: bore, 7.2))
sink = float(PARAM(lambda: sink, 19))
curl = float(PARAM(lambda: curl, 13))

back = spacing * 5
h = height / 2
dx = -back - 1.18 * curl
crest = h - sink
scroll = (
    cq.Workplane("XZ")
    .moveTo(*(-back, -h - sink))
    .lineTo(*(0, -h))
    .lineTo(*(0, h))
    .lineTo(*(-back, crest))
    .threePointArc((dx, crest + 0.79 * curl), (dx - curl, crest - 0.15 * curl))
    .threePointArc((dx, crest - 1.31 * curl), (dx + 0.54 * curl, crest - 0.98 * curl))
    .lineTo(*(-back, -h - sink))
    .close()
)
plank_blank = scroll.extrude(width)
plank = plank_blank.translate((0, width / 2, 0))
recess = (
    cq.Workplane("XZ")
    .polyline(
        (
            (-wall, -h + wall),
            (-back + wall, -sink - h + wall),
            (-back + wall, h + 3),
            (-wall, h + 3),
        )
    )
    .close()
)
channel_blank = recess.extrude(width - 2 * wall)
channel = channel_blank.translate((0, width / 2 - wall, 0))
cheeks = plank.cut(channel)
hub_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            curl * 0.515, width + wall, cq.Vector(0, 0, -(width + wall) / 2)
        )
    ]
)
hub = hub_blank.translate(
    (dx, crest - 0.177 * curl, (-width / 2 - wall / 2) + ((width + wall) * (0.5)))
)
boss = hub.rotate((0, 0, 0), (1, 0, 0), 90)
volute = cheeks.union(boss)
tool_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(bore / 2, width + 2, cq.Vector(0, 0, -(width + 2) / 2))]
)
tool = tool_blank.translate((0, 0, (width + 2) * (0.5)))
through = tool.rotate((0, 0, 0), (1, 0, 0), -90)
pass_1 = through.translate((-spacing * 1, -width / 2 - 1, -sink * 1 / 5))
peg_1 = volute.cut(pass_1)
pass_2 = through.translate((-spacing * 2, -width / 2 - 1, -sink * 2 / 5))
peg_2 = peg_1.cut(pass_2)
pass_3 = through.translate((-spacing * 3, -width / 2 - 1, -sink * 3 / 5))
peg_3 = peg_2.cut(pass_3)
pass_4 = through.translate((-spacing * 4, -width / 2 - 1, -sink * 4 / 5))
peg_4 = peg_3.cut(pass_4)
result = peg_4
