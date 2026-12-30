"""Bossed gong · Gong de mamelón · CERN-OHL-W-2.0

A shallow raised boss in a flexible web, an annular shoulder and a turned-down rim with a rear return. The front points along local z.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 508))
depth = float(PARAM(lambda: depth, 54))
boss = float(PARAM(lambda: boss, 14))
boss_ratio = float(PARAM(lambda: boss_ratio, 0.201))
stock = float(PARAM(lambda: stock, 1.76))

r = diameter / 2
top = depth + boss
s = r * boss_ratio
meridian = (
    cq.Workplane("XZ")
    .polyline(
        (
            (0, top),
            (s * 0.26, top),
            (s * 0.52, top - 0.094 * boss),
            (s * 0.73, top - 0.29 * boss),
            (s * 0.89, top - 0.66 * boss),
            (s, depth + 0.09 * boss),
            (s * 1.09, depth),
            (r * 0.38, depth * 0.992),
            (r * 0.54, depth * 0.964),
            (r * 0.74, depth * 0.922),
            (r * 0.83, depth * 0.88),
            (r * 0.895, depth * 0.802),
            (r * 0.948, depth * 0.665),
            (r * 0.982, depth * 0.524),
            (r, depth * 0.425),
            (r, 0),
            (r * 0.934, 0),
            (r * 0.934, stock),
            (r - stock, stock),
            (r - stock, depth * 0.425 - stock),
            (r * 0.982, depth * 0.524 - stock),
            (r * 0.948, depth * 0.665 - stock),
            (r * 0.895, depth * 0.802 - stock),
            (r * 0.83, depth * 0.88 - stock),
            (r * 0.74, depth * 0.922 - stock),
            (r * 0.54, depth * 0.964 - stock),
            (r * 0.38, depth * 0.992 - stock),
            (s * 1.09, depth - stock),
            (s, depth + 0.09 * boss - stock),
            (s * 0.89, top - 0.66 * boss - stock),
            (s * 0.73, top - 0.29 * boss - stock),
            (s * 0.52, top - 0.094 * boss - stock),
            (s * 0.26, top - stock),
            (0, top - stock),
        )
    )
    .close()
)
gong = meridian.revolve(360, (0, 0), (0, 1))
result = gong
