"""Auxiliary gourd · Calabaza auxiliar · CERN-OHL-W-2.0

A hollow secondary resonator is attached to the underside of the beam by a short cylindrical neck. The small side opening remains below the neck joint.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 219))
wall = float(PARAM(lambda: wall, 4.2))
neck = float(PARAM(lambda: neck, 22))
mouth = float(PARAM(lambda: mouth, 29))
port = float(PARAM(lambda: port, 14))

r = diameter / 2
c = -r - neck
section = (
    cq.Workplane("XZ")
    .moveTo(*(mouth * 0.5, 0))
    .lineTo(*(mouth * 0.82, 0))
    .lineTo(*(mouth * 0.82, -neck))
    .threePointArc((r, c), (r * 0.153, c - r))
    .lineTo(*(0, c - r))
    .lineTo(*(0, c - r + wall))
    .lineTo(*(r * 0.146, c - r + wall))
    .threePointArc((r - wall, c), (mouth * 0.5, -neck - wall))
    .lineTo(*(mouth * 0.5, 0))
    .close()
)
hollow = section.revolve(360, (0, 0), (0, 1))
port_blank_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(port / 2, r, cq.Vector(0, 0, -(r) / 2))]
)
port_blank = port_blank_blank.translate((0, 0, (r) * (0.5)))
boring = port_blank.rotate((0, 0, 0), (1, 0, 0), -90)
drill = boring.translate((0, r * 0.34, c))
vent = hollow.cut(drill)
result = vent
