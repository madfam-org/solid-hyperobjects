"""Individual nut · Cejuela individual · CERN-OHL-W-2.0

A replaceable witness with a short full-width foot. The inclined cap terminates the string on one edge. The string centre sits half a diameter above that edge.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


base = float(PARAM(lambda: base, 3.6))
width = float(PARAM(lambda: width, 4.6))
height = float(PARAM(lambda: height, 5.8))

slope = (
    cq.Workplane("XZ")
    .polyline(
        (
            (-base, 0),
            (0, 0),
            (0, height),
            (-base * 0.21, height * 0.91),
            (-base, height * 0.61),
        )
    )
    .close()
)
witness_blank = slope.extrude(width)
witness = witness_blank.translate((0, width / 2, 0))
result = witness
