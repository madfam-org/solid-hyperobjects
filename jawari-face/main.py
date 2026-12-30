"""Curved string bearing · Apoyo curvo de cuerda · CERN-OHL-W-2.0

The string crosses an extended curved face before reaching the anchor. The clearances follow a quadratic relief sampled at twelve intervals. Set the string axis half a gauge above x zero.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 6))
run = float(PARAM(lambda: run, 22))
height = float(PARAM(lambda: height, 9))
tail = float(PARAM(lambda: tail, 4))
approach = float(PARAM(lambda: approach, 0.025))
relief = float(PARAM(lambda: relief, 0.57))

curve = (
    cq.Workplane("XZ")
    .polyline(
        (
            (-run, 0),
            (tail, 0),
            (tail, height * 0.68),
            (0, height),
            (-run * 1 / 12, height - run * 1 / 12 * approach - relief * 1 / 144),
            (-run * 2 / 12, height - run * 2 / 12 * approach - relief * 4 / 144),
            (-run * 3 / 12, height - run * 3 / 12 * approach - relief * 9 / 144),
            (-run * 4 / 12, height - run * 4 / 12 * approach - relief * 16 / 144),
            (-run * 5 / 12, height - run * 5 / 12 * approach - relief * 25 / 144),
            (-run * 6 / 12, height - run * 6 / 12 * approach - relief * 36 / 144),
            (-run * 7 / 12, height - run * 7 / 12 * approach - relief * 49 / 144),
            (-run * 8 / 12, height - run * 8 / 12 * approach - relief * 64 / 144),
            (-run * 9 / 12, height - run * 9 / 12 * approach - relief * 81 / 144),
            (-run * 10 / 12, height - run * 10 / 12 * approach - relief * 100 / 144),
            (-run * 11 / 12, height - run * 11 / 12 * approach - relief * 121 / 144),
            (-run * 12 / 12, height - run * 12 / 12 * approach - relief * 144 / 144),
        )
    )
    .close()
)
cap_blank = curve.extrude(width)
cap = cap_blank.translate((0, width / 2, 0))
result = cap
