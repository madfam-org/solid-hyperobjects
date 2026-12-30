"""Tapered cymbal · Platillo de espesor variable · CERN-OHL-W-2.0

Thin plate of revolution. A central uncut crown seats on the mount. Cup, bow and edge have distinct slopes. The underside tracks the face with a tapered thickness.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 406.4))
cup = float(PARAM(lambda: cup, 54))
dome = float(PARAM(lambda: dome, 35))
stock = float(PARAM(lambda: stock, 1.74))
taper = float(PARAM(lambda: taper, 0.42))

r = diameter / 2
bow = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (cup * 0.38, 0),
            (cup * 0.58, -dome * 0.052),
            (cup * 0.74, -dome * 0.16),
            (cup * 0.88, -dome * 0.344),
            (cup, -dome * 0.568),
            (cup * 1.11, -dome * 0.618),
            (cup * 1.11 + (r - cup * 1.11) * 1 / 8, -dome * 0.64730536),
            (cup * 1.11 + (r - cup * 1.11) * 2 / 8, -dome * 0.68220061),
            (cup * 1.11 + (r - cup * 1.11) * 3 / 8, -dome * 0.72242623),
            (cup * 1.11 + (r - cup * 1.11) * 4 / 8, -dome * 0.76784997),
            (cup * 1.11 + (r - cup * 1.11) * 5 / 8, -dome * 0.81838149),
            (cup * 1.11 + (r - cup * 1.11) * 6 / 8, -dome * 0.87395226),
            (cup * 1.11 + (r - cup * 1.11) * 7 / 8, -dome * 0.93450712),
            (cup * 1.11 + (r - cup * 1.11) * 8 / 8, -dome * 1.0),
            (
                cup * 1.11 + (r - cup * 1.11) * 8 / 8,
                (-dome * 1.0)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 8 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 7 / 8,
                (-dome * 0.93450712)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 7 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 6 / 8,
                (-dome * 0.87395226)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 6 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 5 / 8,
                (-dome * 0.81838149)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 5 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 4 / 8,
                (-dome * 0.76784997)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 4 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 3 / 8,
                (-dome * 0.72242623)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 3 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 2 / 8,
                (-dome * 0.68220061)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 2 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11 + (r - cup * 1.11) * 1 / 8,
                (-dome * 0.64730536)
                - stock
                * (
                    1
                    - taper
                    * ((cup * 1.11 + (r - cup * 1.11) * 1 / 8) - 0.38 * cup)
                    / (r - 0.38 * cup)
                ),
            ),
            (
                cup * 1.11,
                (-dome * 0.618)
                - stock * (1 - taper * ((cup * 1.11) - 0.38 * cup) / (r - 0.38 * cup)),
            ),
            (
                cup,
                (-dome * 0.568)
                - stock * (1 - taper * ((cup) - 0.38 * cup) / (r - 0.38 * cup)),
            ),
            (
                cup * 0.88,
                (-dome * 0.344)
                - stock * (1 - taper * ((cup * 0.88) - 0.38 * cup) / (r - 0.38 * cup)),
            ),
            (
                cup * 0.74,
                (-dome * 0.16)
                - stock * (1 - taper * ((cup * 0.74) - 0.38 * cup) / (r - 0.38 * cup)),
            ),
            (
                cup * 0.58,
                (-dome * 0.052)
                - stock * (1 - taper * ((cup * 0.58) - 0.38 * cup) / (r - 0.38 * cup)),
            ),
            (cup * 0.38, -stock),
            (0, -stock),
        )
    )
    .close()
)
disc = bow.revolve(360, (0, 0), (0, 1))
result = disc
