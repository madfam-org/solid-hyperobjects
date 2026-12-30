"""Bowl drum shell · Casco de tambor cerrado · CERN-OHL-W-2.0

A family of closed shells. End, lower belly, shoulder and bearing radii define the outer wall. The cavity stops above a solid foot.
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
depth = float(PARAM(lambda: depth, 278))
base_ratio = float(PARAM(lambda: base_ratio, 0.93))
belly_ratio = float(PARAM(lambda: belly_ratio, 1.15))
neck_ratio = float(PARAM(lambda: neck_ratio, 1.03))
wall = float(PARAM(lambda: wall, 14))
foot = float(PARAM(lambda: foot, 32))

r = diameter / 2
shoe = r * base_ratio
belly = r * belly_ratio
shoulder = r * neck_ratio
section = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, 0),
            (shoe, 0),
            (shoe, depth * 0.045),
            (shoe * 0.9 + belly * 0.1, depth * 0.08),
            (shoe * 0.48 + belly * 0.52, depth * 0.14),
            (shoe * 0.14 + belly * 0.86, depth * 0.245),
            (belly, depth * 0.365),
            (belly * 0.84 + shoulder * 0.16, depth * 0.49),
            (belly * 0.42 + shoulder * 0.58, depth * 0.65),
            (shoulder, depth * 0.79),
            (shoulder * 0.68 + r * 0.32, depth * 0.885),
            (r, depth * 0.965),
            (r, depth),
            (r - wall, depth),
            ((r) - wall, (depth * 0.965) + (1 - (depth * 0.965) / depth) * foot),
            (
                (shoulder * 0.68 + r * 0.32) - wall,
                (depth * 0.885) + (1 - (depth * 0.885) / depth) * foot,
            ),
            ((shoulder) - wall, (depth * 0.79) + (1 - (depth * 0.79) / depth) * foot),
            (
                (belly * 0.42 + shoulder * 0.58) - wall,
                (depth * 0.65) + (1 - (depth * 0.65) / depth) * foot,
            ),
            (
                (belly * 0.84 + shoulder * 0.16) - wall,
                (depth * 0.49) + (1 - (depth * 0.49) / depth) * foot,
            ),
            ((belly) - wall, (depth * 0.365) + (1 - (depth * 0.365) / depth) * foot),
            (
                (shoe * 0.14 + belly * 0.86) - wall,
                (depth * 0.245) + (1 - (depth * 0.245) / depth) * foot,
            ),
            (
                (shoe * 0.48 + belly * 0.52) - wall,
                (depth * 0.14) + (1 - (depth * 0.14) / depth) * foot,
            ),
            (
                (shoe * 0.9 + belly * 0.1) - wall,
                (depth * 0.08) + (1 - (depth * 0.08) / depth) * foot,
            ),
            ((shoe) - wall, (depth * 0.045) + (1 - (depth * 0.045) / depth) * foot),
            ((shoe) - wall, (0) + (1 - (0) / depth) * foot),
            (0, foot),
        )
    )
    .close()
)
body = section.revolve(360, (0, 0), (0, 1))
result = body
