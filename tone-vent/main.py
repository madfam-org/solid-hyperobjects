"""Tone hole and chimney · Orificio y chimenea · CERN-OHL-W-2.0

Radial vent opening toward the player. A short cylindrical chimney joins the outer wall at the midpoint of the taper.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 33))
bore = float(PARAM(lambda: bore, 17))
exit_diameter = float(PARAM(lambda: exit_diameter, 17.6))
wall = float(PARAM(lambda: wall, 2))
hole = float(PARAM(lambda: hole, 7.4))
chimney = float(PARAM(lambda: chimney, 2))
land = float(PARAM(lambda: land, 1))

r = bore / 2
s = exit_diameter / 2
extent = (r + s) / 2 + wall + chimney
rim = hole / 2 + land
blank_profile = (
    cq.Workplane("XZ")
    .polyline(((0, 0), (r + wall, 0), (s + wall, length), (0, length)))
    .close()
)
sleeve = blank_profile.revolve(360, (0, 0), (0, 1))
socket_blank_y_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(rim, extent, cq.Vector(0, 0, -(extent) / 2))]
)
socket_blank_y = socket_blank_y_blank.translate((0, 0, (extent) * (0.5)))
socket_across = socket_blank_y.rotate((0, 0, 0), (1, 0, 0), 90)
socket = socket_across.translate((0, 0, length / 2))
full = sleeve.union(socket)
air_profile = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, -0.5),
            (r - (s - r) * 0.5 / length, -0.5),
            (s + (s - r) * 0.5 / length, length + 0.5),
            (0, length + 0.5),
        )
    )
    .close()
)
core = air_profile.revolve(360, (0, 0), (0, 1))
bored = full.cut(core)
aperture_blank_y_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(hole / 2, extent + 1, cq.Vector(0, 0, -(extent + 1) / 2))]
)
aperture_blank_y = aperture_blank_y_blank.translate((0, 0, (extent + 1) * (0.5)))
aperture_across = aperture_blank_y.rotate((0, 0, 0), (1, 0, 0), 90)
aperture = aperture_across.translate((0, 0, length / 2))
open = bored.cut(aperture)
result = open
