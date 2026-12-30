"""Pitch aerial · Antena de tono · CERN-OHL-W-2.0

A conducting rod with a short collar and a tapered termination.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 452))
rod = float(PARAM(lambda: rod, 9))

r = rod / 2
profile = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (r + 0.62, 0),
            (r + 0.62, rod),
            (r, rod),
            (r, length - r * 0.34),
            (r * 0.66, length),
            (0, length),
        )
    )
    .close()
)
aerial = profile.revolve(360, (0, 0), (0, 1))
result = aerial
