"""Individual nut · Cejuela individual · CERN-OHL-W-2.0

The nominal endpoint lies at (0, 0, height + gauge/2). An optional horizontal
land meets the lower rim of the cut end of a rising string.
"""

import math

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
fit_strings = bool(PARAM(lambda: fit_strings, False))
gauge = float(PARAM(lambda: gauge, 0.72))
scale_length = float(PARAM(lambda: scale_length, 325))
rise = float(PARAM(lambda: rise, 48))
splay = float(PARAM(lambda: splay, -6.7))

profile = [(-base, 0), (0, 0)]
if fit_strings and rise > 0:
    # Project the downward vertical onto the end plane perpendicular to the
    # string axis. Use the rationalised lift for shallow inclinations.
    planar = math.sqrt(scale_length**2 + splay**2)
    length = math.sqrt(planar**2 + rise**2)
    reach = gauge * rise * scale_length / (2 * planar * length)
    top = height + gauge * rise**2 / (2 * length * (length + planar))
    # Keep the foot flush. Bevel only the underside of the new land at 45°.
    profile.extend([(0, top - reach), (reach, top), (0, top)])
else:
    profile.append((0, height))
profile.extend([(-base * 0.21, height * 0.91), (-base, height * 0.61)])
slope = cq.Workplane("XZ").polyline(profile).close()
witness_blank = slope.extrude(width)
witness = witness_blank.translate((0, width / 2, 0))
result = witness
