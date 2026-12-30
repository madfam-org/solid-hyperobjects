"""Bore bend · Codo acústico · CERN-OHL-W-2.0

An arc swept by a circular annulus. The centre of curvature is on the negative x axis. The first tangent is positive z.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 16))
wall = float(PARAM(lambda: wall, 1))
radius = float(PARAM(lambda: radius, 47))
turn = float(PARAM(lambda: turn, 115))

r = bore / 2
outside_section = cq.Workplane("XZ").center(radius, 0).circle(r + wall)
outside = outside_section.revolve(turn, (-(radius), 0), (-(radius), 1))
inner_section = cq.Workplane("XZ").center(radius, 0).circle(r)
inner = inner_section.revolve(turn, (-(radius), 0), (-(radius), 1))
bend = outside.cut(inner)
upright = bend.rotate((0, 0, 0), (1, 0, 0), 90)
elbow = upright.translate((-radius, 0, 0))
result = elbow
