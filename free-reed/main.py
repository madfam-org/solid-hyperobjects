"""Free reed · Lengüeta libre · CERN-OHL-W-2.0

Thin strip in its resting set. The root is flat. The free segment slopes gently up from the plate.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 14.5))
grip = float(PARAM(lambda: grip, 2))
width = float(PARAM(lambda: width, 2))
stock = float(PARAM(lambda: stock, 0.155))
lift = float(PARAM(lambda: lift, 0.38))

front = grip / 2
tip = front + length
edge = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-front, 0),
            (front, 0),
            (tip, lift),
            (tip, lift + stock),
            (front, stock),
            (-front, stock),
        )
    )
    .close()
)
strip_blank = edge.extrude(width)
strip = strip_blank.translate((-width / 2, 0, 0))
result = strip
