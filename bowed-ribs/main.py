"""Bowed string ribs · Aros de arco · CERN-OHL-W-2.0

Blocks at neck and tail are integral to the garland. The inner contour shares the stations of the plates. A narrow flat lining runs along each edge.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 355))
neck = float(PARAM(lambda: neck, 37))
upper = float(PARAM(lambda: upper, 166))
middle = float(PARAM(lambda: middle, 111))
lower = float(PARAM(lambda: lower, 205))
tail = float(PARAM(lambda: tail, 35))
depth = float(PARAM(lambda: depth, 31))
wall = float(PARAM(lambda: wall, 1.28))
lining = float(PARAM(lambda: lining, 3.8))
band = float(PARAM(lambda: band, 6.3))

stock_outline = (
    cq.Workplane("XY")
    .polyline(
        (
            (0, neck * 1 * 0.5),
            (0.024 * length, upper * 0.514 * 0.5),
            (0.046 * length, upper * 0.687 * 0.5),
            (0.075 * length, upper * 0.811 * 0.5),
            (0.111 * length, upper * 0.903 * 0.5),
            (0.152 * length, upper * 0.972 * 0.5),
            (0.206 * length, upper * 1 * 0.5),
            (0.247 * length, upper * 0.975 * 0.5),
            (0.286 * length, upper * 0.923 * 0.5),
            (0.318 * length, upper * 0.877 * 0.5),
            (0.342 * length, upper * 0.87 * 0.5),
            (0.357 * length, upper * 0.904 * 0.5),
            (0.369 * length, upper * 0.865 * 0.5),
            (0.38 * length, middle * 1.144 * 0.5),
            (0.405 * length, middle * 1.047 * 0.5),
            (0.443 * length, middle * 1 * 0.5),
            (0.485 * length, middle * 1.008 * 0.5),
            (0.515 * length, middle * 1.064 * 0.5),
            (0.54 * length, middle * 1.181 * 0.5),
            (0.555 * length, lower * 0.751 * 0.5),
            (0.565 * length, lower * 0.806 * 0.5),
            (0.58 * length, lower * 0.773 * 0.5),
            (0.603 * length, lower * 0.786 * 0.5),
            (0.637 * length, lower * 0.837 * 0.5),
            (0.671 * length, lower * 0.902 * 0.5),
            (0.71 * length, lower * 0.956 * 0.5),
            (0.758 * length, lower * 0.995 * 0.5),
            (0.801 * length, lower * 1 * 0.5),
            (0.836 * length, lower * 0.98 * 0.5),
            (0.879 * length, lower * 0.925 * 0.5),
            (0.918 * length, lower * 0.831 * 0.5),
            (0.948 * length, lower * 0.699 * 0.5),
            (0.969 * length, lower * 0.55 * 0.5),
            (0.984 * length, lower * 0.383 * 0.5),
            (1 * length, tail * 1 * 0.5),
            (1 * length, -(tail * 1 * 0.5)),
            (0.984 * length, -(lower * 0.383 * 0.5)),
            (0.969 * length, -(lower * 0.55 * 0.5)),
            (0.948 * length, -(lower * 0.699 * 0.5)),
            (0.918 * length, -(lower * 0.831 * 0.5)),
            (0.879 * length, -(lower * 0.925 * 0.5)),
            (0.836 * length, -(lower * 0.98 * 0.5)),
            (0.801 * length, -(lower * 1 * 0.5)),
            (0.758 * length, -(lower * 0.995 * 0.5)),
            (0.71 * length, -(lower * 0.956 * 0.5)),
            (0.671 * length, -(lower * 0.902 * 0.5)),
            (0.637 * length, -(lower * 0.837 * 0.5)),
            (0.603 * length, -(lower * 0.786 * 0.5)),
            (0.58 * length, -(lower * 0.773 * 0.5)),
            (0.565 * length, -(lower * 0.806 * 0.5)),
            (0.555 * length, -(lower * 0.751 * 0.5)),
            (0.54 * length, -(middle * 1.181 * 0.5)),
            (0.515 * length, -(middle * 1.064 * 0.5)),
            (0.485 * length, -(middle * 1.008 * 0.5)),
            (0.443 * length, -(middle * 1 * 0.5)),
            (0.405 * length, -(middle * 1.047 * 0.5)),
            (0.38 * length, -(middle * 1.144 * 0.5)),
            (0.369 * length, -(upper * 0.865 * 0.5)),
            (0.357 * length, -(upper * 0.904 * 0.5)),
            (0.342 * length, -(upper * 0.87 * 0.5)),
            (0.318 * length, -(upper * 0.877 * 0.5)),
            (0.286 * length, -(upper * 0.923 * 0.5)),
            (0.247 * length, -(upper * 0.975 * 0.5)),
            (0.206 * length, -(upper * 1 * 0.5)),
            (0.152 * length, -(upper * 0.972 * 0.5)),
            (0.111 * length, -(upper * 0.903 * 0.5)),
            (0.075 * length, -(upper * 0.811 * 0.5)),
            (0.046 * length, -(upper * 0.687 * 0.5)),
            (0.024 * length, -(upper * 0.514 * 0.5)),
            (0, -(neck * 1 * 0.5)),
        )
    )
    .close()
)
stock_blank = stock_outline.extrude(depth)
stock = stock_blank.translate((0, 0, -depth))
blocks_outline = (
    cq.Workplane("XY")
    .polyline(
        (
            (0.046 * length, upper * 0.687 * 0.5 - wall - lining),
            (0.075 * length, upper * 0.811 * 0.5 - wall - lining),
            (0.111 * length, upper * 0.903 * 0.5 - wall - lining),
            (0.152 * length, upper * 0.972 * 0.5 - wall - lining),
            (0.206 * length, upper * 1 * 0.5 - wall - lining),
            (0.247 * length, upper * 0.975 * 0.5 - wall - lining),
            (0.286 * length, upper * 0.923 * 0.5 - wall - lining),
            (0.318 * length, upper * 0.877 * 0.5 - wall - lining),
            (0.342 * length, upper * 0.87 * 0.5 - wall - lining),
            (0.357 * length, upper * 0.904 * 0.5 - wall - lining),
            (0.369 * length, upper * 0.865 * 0.5 - wall - lining),
            (0.38 * length, middle * 1.144 * 0.5 - wall - lining),
            (0.405 * length, middle * 1.047 * 0.5 - wall - lining),
            (0.443 * length, middle * 1 * 0.5 - wall - lining),
            (0.485 * length, middle * 1.008 * 0.5 - wall - lining),
            (0.515 * length, middle * 1.064 * 0.5 - wall - lining),
            (0.54 * length, middle * 1.181 * 0.5 - wall - lining),
            (0.555 * length, lower * 0.751 * 0.5 - wall - lining),
            (0.565 * length, lower * 0.806 * 0.5 - wall - lining),
            (0.58 * length, lower * 0.773 * 0.5 - wall - lining),
            (0.603 * length, lower * 0.786 * 0.5 - wall - lining),
            (0.637 * length, lower * 0.837 * 0.5 - wall - lining),
            (0.671 * length, lower * 0.902 * 0.5 - wall - lining),
            (0.71 * length, lower * 0.956 * 0.5 - wall - lining),
            (0.758 * length, lower * 0.995 * 0.5 - wall - lining),
            (0.801 * length, lower * 1 * 0.5 - wall - lining),
            (0.836 * length, lower * 0.98 * 0.5 - wall - lining),
            (0.879 * length, lower * 0.925 * 0.5 - wall - lining),
            (0.918 * length, lower * 0.831 * 0.5 - wall - lining),
            (0.948 * length, lower * 0.699 * 0.5 - wall - lining),
            (0.948 * length, -(lower * 0.699 * 0.5 - wall - lining)),
            (0.918 * length, -(lower * 0.831 * 0.5 - wall - lining)),
            (0.879 * length, -(lower * 0.925 * 0.5 - wall - lining)),
            (0.836 * length, -(lower * 0.98 * 0.5 - wall - lining)),
            (0.801 * length, -(lower * 1 * 0.5 - wall - lining)),
            (0.758 * length, -(lower * 0.995 * 0.5 - wall - lining)),
            (0.71 * length, -(lower * 0.956 * 0.5 - wall - lining)),
            (0.671 * length, -(lower * 0.902 * 0.5 - wall - lining)),
            (0.637 * length, -(lower * 0.837 * 0.5 - wall - lining)),
            (0.603 * length, -(lower * 0.786 * 0.5 - wall - lining)),
            (0.58 * length, -(lower * 0.773 * 0.5 - wall - lining)),
            (0.565 * length, -(lower * 0.806 * 0.5 - wall - lining)),
            (0.555 * length, -(lower * 0.751 * 0.5 - wall - lining)),
            (0.54 * length, -(middle * 1.181 * 0.5 - wall - lining)),
            (0.515 * length, -(middle * 1.064 * 0.5 - wall - lining)),
            (0.485 * length, -(middle * 1.008 * 0.5 - wall - lining)),
            (0.443 * length, -(middle * 1 * 0.5 - wall - lining)),
            (0.405 * length, -(middle * 1.047 * 0.5 - wall - lining)),
            (0.38 * length, -(middle * 1.144 * 0.5 - wall - lining)),
            (0.369 * length, -(upper * 0.865 * 0.5 - wall - lining)),
            (0.357 * length, -(upper * 0.904 * 0.5 - wall - lining)),
            (0.342 * length, -(upper * 0.87 * 0.5 - wall - lining)),
            (0.318 * length, -(upper * 0.877 * 0.5 - wall - lining)),
            (0.286 * length, -(upper * 0.923 * 0.5 - wall - lining)),
            (0.247 * length, -(upper * 0.975 * 0.5 - wall - lining)),
            (0.206 * length, -(upper * 1 * 0.5 - wall - lining)),
            (0.152 * length, -(upper * 0.972 * 0.5 - wall - lining)),
            (0.111 * length, -(upper * 0.903 * 0.5 - wall - lining)),
            (0.075 * length, -(upper * 0.811 * 0.5 - wall - lining)),
            (0.046 * length, -(upper * 0.687 * 0.5 - wall - lining)),
        )
    )
    .close()
)
blocks_blank = blocks_outline.extrude(depth + 2)
blocks = blocks_blank.translate((0, 0, -depth - 1))
lower_rib_outline = (
    cq.Workplane("XY")
    .polyline(
        (
            (0.046 * length, upper * 0.687 * 0.5 - wall),
            (0.075 * length, upper * 0.811 * 0.5 - wall),
            (0.111 * length, upper * 0.903 * 0.5 - wall),
            (0.152 * length, upper * 0.972 * 0.5 - wall),
            (0.206 * length, upper * 1 * 0.5 - wall),
            (0.247 * length, upper * 0.975 * 0.5 - wall),
            (0.286 * length, upper * 0.923 * 0.5 - wall),
            (0.318 * length, upper * 0.877 * 0.5 - wall),
            (0.342 * length, upper * 0.87 * 0.5 - wall),
            (0.357 * length, upper * 0.904 * 0.5 - wall),
            (0.369 * length, upper * 0.865 * 0.5 - wall),
            (0.38 * length, middle * 1.144 * 0.5 - wall),
            (0.405 * length, middle * 1.047 * 0.5 - wall),
            (0.443 * length, middle * 1 * 0.5 - wall),
            (0.485 * length, middle * 1.008 * 0.5 - wall),
            (0.515 * length, middle * 1.064 * 0.5 - wall),
            (0.54 * length, middle * 1.181 * 0.5 - wall),
            (0.555 * length, lower * 0.751 * 0.5 - wall),
            (0.565 * length, lower * 0.806 * 0.5 - wall),
            (0.58 * length, lower * 0.773 * 0.5 - wall),
            (0.603 * length, lower * 0.786 * 0.5 - wall),
            (0.637 * length, lower * 0.837 * 0.5 - wall),
            (0.671 * length, lower * 0.902 * 0.5 - wall),
            (0.71 * length, lower * 0.956 * 0.5 - wall),
            (0.758 * length, lower * 0.995 * 0.5 - wall),
            (0.801 * length, lower * 1 * 0.5 - wall),
            (0.836 * length, lower * 0.98 * 0.5 - wall),
            (0.879 * length, lower * 0.925 * 0.5 - wall),
            (0.918 * length, lower * 0.831 * 0.5 - wall),
            (0.948 * length, lower * 0.699 * 0.5 - wall),
            (0.948 * length, -(lower * 0.699 * 0.5 - wall)),
            (0.918 * length, -(lower * 0.831 * 0.5 - wall)),
            (0.879 * length, -(lower * 0.925 * 0.5 - wall)),
            (0.836 * length, -(lower * 0.98 * 0.5 - wall)),
            (0.801 * length, -(lower * 1 * 0.5 - wall)),
            (0.758 * length, -(lower * 0.995 * 0.5 - wall)),
            (0.71 * length, -(lower * 0.956 * 0.5 - wall)),
            (0.671 * length, -(lower * 0.902 * 0.5 - wall)),
            (0.637 * length, -(lower * 0.837 * 0.5 - wall)),
            (0.603 * length, -(lower * 0.786 * 0.5 - wall)),
            (0.58 * length, -(lower * 0.773 * 0.5 - wall)),
            (0.565 * length, -(lower * 0.806 * 0.5 - wall)),
            (0.555 * length, -(lower * 0.751 * 0.5 - wall)),
            (0.54 * length, -(middle * 1.181 * 0.5 - wall)),
            (0.515 * length, -(middle * 1.064 * 0.5 - wall)),
            (0.485 * length, -(middle * 1.008 * 0.5 - wall)),
            (0.443 * length, -(middle * 1 * 0.5 - wall)),
            (0.405 * length, -(middle * 1.047 * 0.5 - wall)),
            (0.38 * length, -(middle * 1.144 * 0.5 - wall)),
            (0.369 * length, -(upper * 0.865 * 0.5 - wall)),
            (0.357 * length, -(upper * 0.904 * 0.5 - wall)),
            (0.342 * length, -(upper * 0.87 * 0.5 - wall)),
            (0.318 * length, -(upper * 0.877 * 0.5 - wall)),
            (0.286 * length, -(upper * 0.923 * 0.5 - wall)),
            (0.247 * length, -(upper * 0.975 * 0.5 - wall)),
            (0.206 * length, -(upper * 1 * 0.5 - wall)),
            (0.152 * length, -(upper * 0.972 * 0.5 - wall)),
            (0.111 * length, -(upper * 0.903 * 0.5 - wall)),
            (0.075 * length, -(upper * 0.811 * 0.5 - wall)),
            (0.046 * length, -(upper * 0.687 * 0.5 - wall)),
        )
    )
    .close()
)
lower_rib_blank = lower_rib_outline.extrude(depth - 2 * band)
lower_rib = lower_rib_blank.translate((0, 0, -depth + band))
liner = stock.cut(blocks)
garland = liner.cut(lower_rib)
result = garland
