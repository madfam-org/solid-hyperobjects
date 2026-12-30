"""Twin blade pickup · Pastilla de doble cuchilla · CERN-OHL-W-2.0

Two long pole blades over a common coil envelope. The blade width and separation set the spatial sampling of the moving strings.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


depth = float(PARAM(lambda: depth, 22))
width = float(PARAM(lambda: width, 77))
height = float(PARAM(lambda: height, 20.5))
lift = float(PARAM(lambda: lift, 1.25))
pitch = float(PARAM(lambda: pitch, 11.8))
blade = float(PARAM(lambda: blade, 3.2))
span = float(PARAM(lambda: span, 63))

coil_blank = (
    cq.Workplane("XY")
    .rect(depth, width)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
coil = coil_blank.translate((0, 0, (height) * (0.5)))
pole_0_blank = (
    cq.Workplane("XY").rect(blade, span).extrude(lift).translate((0, 0, -(lift) / 2))
)
pole_0 = pole_0_blank.translate((-pitch / 2, 0, (height) + ((lift) * (0.5))))
rail_0 = coil.union(pole_0)
pole_1_blank = (
    cq.Workplane("XY").rect(blade, span).extrude(lift).translate((0, 0, -(lift) / 2))
)
pole_1 = pole_1_blank.translate((pitch / 2, 0, (height) + ((lift) * (0.5))))
rail_1 = rail_0.union(pole_1)
result = rail_1
