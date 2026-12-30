"""Paired jingles · Par de sonajas · CERN-OHL-W-2.0

Opposed dished stampings on a captive centre pin. The lower dish rises at the edge. The faces remain separated by a small clearance at rest.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 44))
height = float(PARAM(lambda: height, 21))
pin = float(PARAM(lambda: pin, 1.4))
rise = float(PARAM(lambda: rise, 3.4))
gap = float(PARAM(lambda: gap, 1.14))
stock = float(PARAM(lambda: stock, 0.324))

r = diameter / 2
mid = height / 2
z0 = mid - gap / 2 - rise - stock
z1 = mid - gap / 2 - stock
dishes = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (pin, 0),
            (pin, z0),
            (r * 0.43, z0),
            (r * 0.72, z0 + rise * 0.69),
            (r * 0.89, z1),
            (r, z1),
            (r, z1 + stock),
            (r * 0.89, z1 + stock),
            (r * 0.72, z0 + rise * 0.69 + stock),
            (r * 0.43, z0 + stock),
            (pin, z0 + stock),
            (pin, height - (z0 + stock)),
            (r * 0.43, height - (z0 + stock)),
            (r * 0.72, height - (z0 + rise * 0.69 + stock)),
            (r * 0.89, height - (z1 + stock)),
            (r, height - (z1 + stock)),
            (r, height - (z1)),
            (r * 0.89, height - (z1)),
            (r * 0.72, height - (z0 + rise * 0.69)),
            (r * 0.43, height - (z0)),
            (pin, height - (z0)),
            (pin, height),
            (0, height),
        )
    )
    .close()
)
stack = dishes.revolve(360, (0, 0), (0, 1))
result = stack
