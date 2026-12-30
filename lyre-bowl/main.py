"""Lyre bowl · Cuenco de lira · CERN-OHL-W-2.0

A separate bowl supports a stretched head. Two lugs on the exterior receive the arms. A straight lip above the shoulder takes the turned edge of the skin.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 201))
depth = float(PARAM(lambda: depth, 82))
wall = float(PARAM(lambda: wall, 4.3))
neck = float(PARAM(lambda: neck, 26))

r = diameter / 2
d = depth - neck
cross_section = (
    cq.Workplane("XZ")
    .polyline(
        (
            (r, 0),
            (r * 1.0, -neck - d * 0.0),
            (r * 0.991444861, -neck - d * 0.130526192),
            (r * 0.965925826, -neck - d * 0.258819045),
            (r * 0.923879533, -neck - d * 0.382683432),
            (r * 0.866025404, -neck - d * 0.5),
            (r * 0.79335334, -neck - d * 0.608761429),
            (r * 0.707106781, -neck - d * 0.707106781),
            (r * 0.608761429, -neck - d * 0.79335334),
            (r * 0.5, -neck - d * 0.866025404),
            (r * 0.382683432, -neck - d * 0.923879533),
            (r * 0.258819045, -neck - d * 0.965925826),
            (r * 0.130526192, -neck - d * 0.991444861),
            (r * 0.0, -neck - d * 0.991444861),
            ((r - wall) * 0.0, -neck - (d - wall) * 0.991444861),
            ((r - wall) * 0.130526192, -neck - (d - wall) * 0.991444861),
            ((r - wall) * 0.258819045, -neck - (d - wall) * 0.965925826),
            ((r - wall) * 0.382683432, -neck - (d - wall) * 0.923879533),
            ((r - wall) * 0.5, -neck - (d - wall) * 0.866025404),
            ((r - wall) * 0.608761429, -neck - (d - wall) * 0.79335334),
            ((r - wall) * 0.707106781, -neck - (d - wall) * 0.707106781),
            ((r - wall) * 0.79335334, -neck - (d - wall) * 0.608761429),
            ((r - wall) * 0.866025404, -neck - (d - wall) * 0.5),
            ((r - wall) * 0.923879533, -neck - (d - wall) * 0.382683432),
            ((r - wall) * 0.965925826, -neck - (d - wall) * 0.258819045),
            ((r - wall) * 0.991444861, -neck - (d - wall) * 0.130526192),
            ((r - wall) * 1.0, -neck - (d - wall) * 0.0),
            (r - wall, 0),
        )
    )
    .close()
)
bowl = cross_section.revolve(360, (0, 0), (0, 1))
ear_0_blank = cq.Workplane("XY").rect(29, 26).extrude(9).translate((0, 0, -(9) / 2))
ear_0 = ear_0_blank.translate((0, r + 11, (-neck - 2) + (4.5)))
bearing_0 = bowl.union(ear_0)
ear_1_blank = cq.Workplane("XY").rect(29, 26).extrude(9).translate((0, 0, -(9) / 2))
ear_1 = ear_1_blank.translate((0, -r - 11, (-neck - 2) + (4.5)))
bearing_1 = bearing_0.union(ear_1)
result = bearing_1
