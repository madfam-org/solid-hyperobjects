"""Tuning stop · Tapón de afinación · CERN-OHL-W-2.0

The thin flange closes against the cut end of the cane. The wax protrudes into the bore. Increasing this height raises the pitch.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 14))
land = float(PARAM(lambda: land, 0.7))
heel = float(PARAM(lambda: heel, 1.4))
rise = float(PARAM(lambda: rise, 7))

shoulder_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(bore * 0.5 + land, heel, cq.Vector(0, 0, -(heel) / 2))]
)
shoulder = shoulder_blank.translate((0, 0, (-heel) + ((heel) * (0.5))))
wax_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(bore * 0.5, rise, cq.Vector(0, 0, -(rise) / 2))]
)
wax = wax_blank.translate((0, 0, (rise) * (0.5)))
stop = shoulder.union(wax)
result = stop
