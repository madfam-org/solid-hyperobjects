"""Hi-hat sleeve · Manguito de contratiempos · CERN-OHL-W-2.0

A narrow connector sets plate separation at rest. The two mounting faces coincide with the undersides of opposed cymbals.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


radius = float(PARAM(lambda: radius, 6))
height = float(PARAM(lambda: height, 56))

sleeve_blank = (
    cq.Workplane("XY").circle(radius).extrude(height).translate((0, 0, -(height) / 2))
)
sleeve = sleeve_blank.translate((0, 0, (height) * (0.5)))
result = sleeve
