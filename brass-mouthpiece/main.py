"""Cup mouthpiece · Boquilla de copa · CERN-OHL-W-2.0

Radial section from the lip seat through a constricted throat and an expanding backbore. Positive z points into the instrument.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 68))
depth = float(PARAM(lambda: depth, 15.8))
bore = float(PARAM(lambda: bore, 10.8))
throat = float(PARAM(lambda: throat, 3.8))
cup = float(PARAM(lambda: cup, 16.7))
rim = float(PARAM(lambda: rim, 4.2))
shank = float(PARAM(lambda: shank, 1.75))

edge = cup / 2
s = edge + rim
r = throat / 2
stem = bore / 2 + shank
k = edge - r
u = depth + length * 0.08
cup_profile = (
    cq.Workplane("XZ")
    .polyline(
        (
            (edge, 0),
            (edge - 0.025 * k, depth * 0.19),
            (edge - 0.12 * k, depth * 0.4),
            (edge - 0.29 * k, depth * 0.60),
            (edge - 0.58 * k, depth * 0.82),
            (edge - 0.89 * k, depth * 0.943),
            (r, depth),
            (r, u),
            (r + 0.22 * (bore / 2 - r), u + (length - u) * 0.48),
            (bore / 2, length),
            (stem, length),
            (stem + 1.05, u),
            (s * 0.87, depth * 0.88),
            (s - 0.6, depth * 0.48),
            (s, depth * 0.22),
            (s, rim * 0.18),
            (s - rim * 0.2, 0),
        )
    )
    .close()
)
mouthpiece = cup_profile.revolve(360, (0, 0), (0, 1))
result = mouthpiece
