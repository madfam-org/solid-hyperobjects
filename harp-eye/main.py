"""String eye seat · Asiento de cuerda de arpa · CERN-OHL-W-2.0

The end face follows the deck slope. A short bearing spreads the load across the face of the board. The string meets the smaller face at x minus ten.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


slope = float(PARAM(lambda: slope, 0.965))
width = float(PARAM(lambda: width, 8))
height = float(PARAM(lambda: height, 10))

end = (
    cq.Workplane("XY")
    .polyline(
        (
            (-10, -width / 2),
            (slope * width / 2, -width / 2),
            (-slope * width / 2, width / 2),
            (-10, width / 2),
        )
    )
    .close()
)
button_blank = end.extrude(height)
button = button_blank.translate((0, 0, -height * 0.5))
result = button
