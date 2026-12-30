"""Bell casting · Vaso de campana · CERN-OHL-W-2.0

A thick sound bow near the lip tapers into a light waist. A turned shoulder closes the crown. Radius and height change independently.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 171))
height = float(PARAM(lambda: height, 133))
wall = float(PARAM(lambda: wall, 5.1))
waist = float(PARAM(lambda: waist, 0.536))

r = diameter / 2
w = r * waist
k = wall
meridian = (
    cq.Workplane("XZ")
    .polyline(
        (
            (r, height * 0),
            (r, height * 0.035),
            (r * 0.948, height * 0.082),
            (r * 0.861, height * 0.149),
            (r * 0.775, height * 0.232),
            (w * 0.34 + r * 0.491, height * 0.339),
            (w * 0.68 + r * 0.232, height * 0.477),
            (w * 0.92 + r * 0.059, height * 0.632),
            (w, height * 0.791),
            (w * 0.975, height * 0.863),
            (w * 0.923, height * 0.907),
            (w * 0.827, height * 0.941),
            (w * 0.698, height * 0.966),
            (w * 0.414, height),
            (0, height),
            (0, height - 2 * k),
            (w * 0.395, height - 2 * k),
            (w * 0.698 - 1.28 * k, height * 0.966 - k * 1.476),
            (w * 0.827 - 1.2 * k, height * 0.941 - k * 1.326),
            (w * 0.923 - 1.08 * k, height * 0.907 - k * 1.122),
            (w * 0.975 - 1.01 * k, height * 0.863 - k * 0.858),
            (w - 0.97 * k, height * 0.791 - k * 0.426),
            (w * 0.92 + r * 0.059 - 0.94 * k, height * 0.632 - k * 0),
            (w * 0.68 + r * 0.232 - 1 * k, height * 0.477 - k * 0),
            (w * 0.34 + r * 0.491 - 1.24 * k, height * 0.339 - k * 0),
            (r * 0.775 - 1.53 * k, height * 0.232 - k * 0),
            (r * 0.861 - 1.88 * k, height * 0.149 - k * 0),
            (r * 0.948 - 1.99 * k, height * 0.082 - k * 0),
            (r - 1.54 * k, height * 0.035 - k * 0),
            (r - 1.18 * k, height * 0 - k * 0),
        )
    )
    .close()
)
casting = meridian.revolve(360, (0, 0), (0, 1))
result = casting
