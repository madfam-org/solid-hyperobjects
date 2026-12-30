"""Tabla load · Carga de tabla · CERN-OHL-W-2.0

Tapered circular mass layer. The profile distinguishes a central plateau, a graded shoulder and a thin edge.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


spot = float(PARAM(lambda: spot, 29))
paste = float(PARAM(lambda: paste, 1.91))

layers = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (spot, 0),
            (spot, paste * 0.21),
            (spot * 0.943, paste * 0.68),
            (spot * 0.81, paste),
            (0, paste),
        )
    )
    .close()
)
patch = layers.revolve(360, (0, 0), (0, 1))
result = patch
