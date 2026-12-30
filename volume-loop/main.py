"""Volume loop · Aro de volumen · CERN-OHL-W-2.0

A single circular loop. Local y points up in the instrument. Local z points out toward the volume hand.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


radius = float(PARAM(lambda: radius, 84))
wire = float(PARAM(lambda: wire, 7))
arm = float(PARAM(lambda: arm, 43))

at = arm + radius
torus_blank = cq.Workplane("XY").newObject([cq.Solid.makeTorus(radius, wire / 2)])
upright = torus_blank.rotate((0, 0, 0), (1, 0, 0), 90)
hoop = upright.translate((0, 0, at))
stalk_blank = (
    cq.Workplane("XY")
    .circle(wire * 0.34)
    .extrude(arm + wire * 0.08)
    .translate((0, 0, -(arm + wire * 0.08) / 2))
)
stalk = stalk_blank.translate((0, 0, (arm + wire * 0.08) * (0.5)))
seat_blank = (
    cq.Workplane("XY")
    .circle(wire / 2 + 0.5)
    .extrude(wire * 0.8)
    .translate((0, 0, -(wire * 0.8) / 2))
)
seat = seat_blank.translate((0, 0, (wire * 0.8) * (0.5)))
bracket = stalk.union(seat)
aerial = bracket.union(hoop)
result = aerial
