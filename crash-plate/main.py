"""Hand cymbal · Platillo de choque · CERN-OHL-W-2.0

Revolved meridian about the z axis. Each side has a flat hub, a rounded cup and a tapered skirt. The thickness is axial. A real eye accepts a folded strap.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 381))
cup = float(PARAM(lambda: cup, 53))
eye = float(PARAM(lambda: eye, 6.1))
dome = float(PARAM(lambda: dome, 36))
stock = float(PARAM(lambda: stock, 1.91))
taper = float(PARAM(lambda: taper, 0.367))

r = diameter / 2
meridian = (
    cq.Workplane("XZ")
    .polyline(
        (
            (eye, 0),
            (cup * 0.285, 0),
            (cup * 0.32968750, -dome * 0.00685059),
            (cup * 0.37437500, -dome * 0.02621094),
            (cup * 0.41906250, -dome * 0.05629395),
            (cup * 0.46375000, -dome * 0.09531250),
            (cup * 0.50843750, -dome * 0.14147949),
            (cup * 0.55312500, -dome * 0.19300781),
            (cup * 0.59781250, -dome * 0.24811035),
            (cup * 0.64250000, -dome * 0.30500000),
            (cup * 0.68718750, -dome * 0.36188965),
            (cup * 0.73187500, -dome * 0.41699219),
            (cup * 0.77656250, -dome * 0.46852051),
            (cup * 0.82125000, -dome * 0.51468750),
            (cup * 0.86593750, -dome * 0.55370605),
            (cup * 0.91062500, -dome * 0.58378906),
            (cup * 0.95531250, -dome * 0.60314941),
            (cup * 1.00000000, -dome * 0.61000000),
            (cup + (r - cup) * 1 / 18, -dome * 0.62123056),
            (cup + (r - cup) * 2 / 18, -dome * 0.63368889),
            (cup + (r - cup) * 3 / 18, -dome * 0.64737500),
            (cup + (r - cup) * 4 / 18, -dome * 0.66228889),
            (cup + (r - cup) * 5 / 18, -dome * 0.67843056),
            (cup + (r - cup) * 6 / 18, -dome * 0.69580000),
            (cup + (r - cup) * 7 / 18, -dome * 0.71439722),
            (cup + (r - cup) * 8 / 18, -dome * 0.73422222),
            (cup + (r - cup) * 9 / 18, -dome * 0.75527500),
            (cup + (r - cup) * 10 / 18, -dome * 0.77755556),
            (cup + (r - cup) * 11 / 18, -dome * 0.80106389),
            (cup + (r - cup) * 12 / 18, -dome * 0.82580000),
            (cup + (r - cup) * 13 / 18, -dome * 0.85176389),
            (cup + (r - cup) * 14 / 18, -dome * 0.87895556),
            (cup + (r - cup) * 15 / 18, -dome * 0.90737500),
            (cup + (r - cup) * 16 / 18, -dome * 0.93702222),
            (cup + (r - cup) * 17 / 18, -dome * 0.96789722),
            (cup + (r - cup) * 18 / 18, -dome * 1.00000000),
            (
                cup + (r - cup) * 18 / 18,
                (-dome * 1.00000000)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 18 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 17 / 18,
                (-dome * 0.96789722)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 17 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 16 / 18,
                (-dome * 0.93702222)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 16 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 15 / 18,
                (-dome * 0.90737500)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 15 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 14 / 18,
                (-dome * 0.87895556)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 14 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 13 / 18,
                (-dome * 0.85176389)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 13 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 12 / 18,
                (-dome * 0.82580000)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 12 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 11 / 18,
                (-dome * 0.80106389)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 11 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 10 / 18,
                (-dome * 0.77755556)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 10 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 9 / 18,
                (-dome * 0.75527500)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 9 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 8 / 18,
                (-dome * 0.73422222)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 8 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 7 / 18,
                (-dome * 0.71439722)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 7 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 6 / 18,
                (-dome * 0.69580000)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 6 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 5 / 18,
                (-dome * 0.67843056)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 5 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 4 / 18,
                (-dome * 0.66228889)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 4 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 3 / 18,
                (-dome * 0.64737500)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 3 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 2 / 18,
                (-dome * 0.63368889)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 2 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup + (r - cup) * 1 / 18,
                (-dome * 0.62123056)
                - stock
                * (
                    1
                    - taper
                    * ((cup + (r - cup) * 1 / 18) - 0.285 * cup)
                    / (r - 0.285 * cup)
                ),
            ),
            (
                cup * 1.00000000,
                (-dome * 0.61000000)
                - stock
                * (1 - taper * ((cup * 1.00000000) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.95531250,
                (-dome * 0.60314941)
                - stock
                * (1 - taper * ((cup * 0.95531250) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.91062500,
                (-dome * 0.58378906)
                - stock
                * (1 - taper * ((cup * 0.91062500) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.86593750,
                (-dome * 0.55370605)
                - stock
                * (1 - taper * ((cup * 0.86593750) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.82125000,
                (-dome * 0.51468750)
                - stock
                * (1 - taper * ((cup * 0.82125000) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.77656250,
                (-dome * 0.46852051)
                - stock
                * (1 - taper * ((cup * 0.77656250) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.73187500,
                (-dome * 0.41699219)
                - stock
                * (1 - taper * ((cup * 0.73187500) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.68718750,
                (-dome * 0.36188965)
                - stock
                * (1 - taper * ((cup * 0.68718750) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.64250000,
                (-dome * 0.30500000)
                - stock
                * (1 - taper * ((cup * 0.64250000) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.59781250,
                (-dome * 0.24811035)
                - stock
                * (1 - taper * ((cup * 0.59781250) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.55312500,
                (-dome * 0.19300781)
                - stock
                * (1 - taper * ((cup * 0.55312500) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.50843750,
                (-dome * 0.14147949)
                - stock
                * (1 - taper * ((cup * 0.50843750) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.46375000,
                (-dome * 0.09531250)
                - stock
                * (1 - taper * ((cup * 0.46375000) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.41906250,
                (-dome * 0.05629395)
                - stock
                * (1 - taper * ((cup * 0.41906250) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.37437500,
                (-dome * 0.02621094)
                - stock
                * (1 - taper * ((cup * 0.37437500) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (
                cup * 0.32968750,
                (-dome * 0.00685059)
                - stock
                * (1 - taper * ((cup * 0.32968750) - 0.285 * cup) / (r - 0.285 * cup)),
            ),
            (cup * 0.285, -stock),
            (eye, -stock),
        )
    )
    .close()
)
plate = meridian.revolve(360, (0, 0), (0, 1))
result = plate
