"""Bent side and rim · Aro y costado curvo · CERN-OHL-W-2.0

The inner and outer loops share the graduation. The wall setting is exact at the front. It describes the contraction of an outline elsewhere.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 1304))
depth = float(PARAM(lambda: depth, 2110))
wall = float(PARAM(lambda: wall, 22))
height = float(PARAM(lambda: height, 126))

outline = (
    cq.Workplane("XY")
    .polyline(
        (
            (-0.5000000 * width, 0.0000000 * depth),
            (0.5000000 * width, 0.0000000 * depth),
            (0.5000000 * width, 0.0810000 * depth),
            (0.4978465 * width, 0.0970689 * depth),
            (0.4915967 * width, 0.1115648 * depth),
            (0.4818626 * width, 0.1230689 * depth),
            (0.4695967 * width, 0.1304549 * depth),
            (0.4560000 * width, 0.1330000 * depth),
            (0.4130000 * width, 0.1598257 * depth),
            (0.3810000 * width, 0.1666359 * depth),
            (0.3490000 * width, 0.1743351 * depth),
            (0.3170000 * width, 0.1830369 * depth),
            (0.2850000 * width, 0.1928678 * depth),
            (0.2530000 * width, 0.2039691 * depth),
            (0.2210000 * width, 0.2164970 * depth),
            (0.1890000 * width, 0.2306234 * depth),
            (0.1570000 * width, 0.2465362 * depth),
            (0.1250000 * width, 0.2644379 * depth),
            (0.0930000 * width, 0.2845439 * depth),
            (0.0610000 * width, 0.3070785 * depth),
            (0.0290000 * width, 0.3322683 * depth),
            (-0.0030000 * width, 0.3603324 * depth),
            (-0.0350000 * width, 0.3989578 * depth),
            (-0.0670000 * width, 0.4492159 * depth),
            (-0.0990000 * width, 0.5052236 * depth),
            (-0.1310000 * width, 0.5660921 * depth),
            (-0.1630000 * width, 0.6301936 * depth),
            (-0.1950000 * width, 0.6951921 * depth),
            (-0.2270000 * width, 0.7583056 * depth),
            (-0.2590000 * width, 0.8167841 * depth),
            (-0.2910000 * width, 0.8684453 * depth),
            (-0.3230000 * width, 0.9120495 * depth),
            (-0.3550000 * width, 0.9473705 * depth),
            (-0.3870000 * width, 0.9749946 * depth),
            (-0.4190000 * width, 0.9959890 * depth),
            (-0.4510000 * width, 1.0115902 * depth),
            (-0.4700000 * width, 1.0100000 * depth),
            (-0.4850000 * width, 1.0060000 * depth),
            (-0.4970000 * width, 0.9920000 * depth),
            (-0.5000000 * width, 0.9670000 * depth),
        )
    )
    .close()
)
shell = outline.extrude(height)
return_path = (
    cq.Workplane("XY")
    .polyline(
        (
            ((-0.5000000 * (width - 1.85 * wall) - 0.21 * wall), wall),
            ((0.5000000 * (width - 1.85 * wall) - 0.21 * wall), wall),
            (
                (0.5000000 * (width - 1.85 * wall) - 0.21 * wall),
                0.0810000 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.4978465 * (width - 1.85 * wall) - 0.21 * wall),
                0.0970689 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.4915967 * (width - 1.85 * wall) - 0.21 * wall),
                0.1115648 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.4818626 * (width - 1.85 * wall) - 0.21 * wall),
                0.1230689 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.4695967 * (width - 1.85 * wall) - 0.21 * wall),
                0.1304549 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.4560000 * (width - 1.85 * wall) - 0.21 * wall),
                0.1330000 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.4130000 * (width - 1.85 * wall) - 0.21 * wall),
                0.1598257 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.3810000 * (width - 1.85 * wall) - 0.21 * wall),
                0.1666359 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.3490000 * (width - 1.85 * wall) - 0.21 * wall),
                0.1743351 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.3170000 * (width - 1.85 * wall) - 0.21 * wall),
                0.1830369 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.2850000 * (width - 1.85 * wall) - 0.21 * wall),
                0.1928678 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.2530000 * (width - 1.85 * wall) - 0.21 * wall),
                0.2039691 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.2210000 * (width - 1.85 * wall) - 0.21 * wall),
                0.2164970 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.1890000 * (width - 1.85 * wall) - 0.21 * wall),
                0.2306234 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.1570000 * (width - 1.85 * wall) - 0.21 * wall),
                0.2465362 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.1250000 * (width - 1.85 * wall) - 0.21 * wall),
                0.2644379 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.0930000 * (width - 1.85 * wall) - 0.21 * wall),
                0.2845439 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.0610000 * (width - 1.85 * wall) - 0.21 * wall),
                0.3070785 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (0.0290000 * (width - 1.85 * wall) - 0.21 * wall),
                0.3322683 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.0030000 * (width - 1.85 * wall) - 0.21 * wall),
                0.3603324 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.0350000 * (width - 1.85 * wall) - 0.21 * wall),
                0.3989578 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.0670000 * (width - 1.85 * wall) - 0.21 * wall),
                0.4492159 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.0990000 * (width - 1.85 * wall) - 0.21 * wall),
                0.5052236 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.1310000 * (width - 1.85 * wall) - 0.21 * wall),
                0.5660921 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.1630000 * (width - 1.85 * wall) - 0.21 * wall),
                0.6301936 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.1950000 * (width - 1.85 * wall) - 0.21 * wall),
                0.6951921 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.2270000 * (width - 1.85 * wall) - 0.21 * wall),
                0.7583056 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.2590000 * (width - 1.85 * wall) - 0.21 * wall),
                0.8167841 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.2910000 * (width - 1.85 * wall) - 0.21 * wall),
                0.8684453 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.3230000 * (width - 1.85 * wall) - 0.21 * wall),
                0.9120495 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.3550000 * (width - 1.85 * wall) - 0.21 * wall),
                0.9473705 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.3870000 * (width - 1.85 * wall) - 0.21 * wall),
                0.9749946 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.4190000 * (width - 1.85 * wall) - 0.21 * wall),
                0.9959890 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.4510000 * (width - 1.85 * wall) - 0.21 * wall),
                1.0115902 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.4700000 * (width - 1.85 * wall) - 0.21 * wall),
                1.0100000 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.4850000 * (width - 1.85 * wall) - 0.21 * wall),
                1.0060000 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.4970000 * (width - 1.85 * wall) - 0.21 * wall),
                0.9920000 * depth * (1 - 1.85 * wall / width),
            ),
            (
                (-0.5000000 * (width - 1.85 * wall) - 0.21 * wall),
                0.9670000 * depth * (1 - 1.85 * wall / width),
            ),
        )
    )
    .close()
)
inside_blank = return_path.extrude(height + 2)
inside = inside_blank.translate((0, 0, -1))
rim = shell.cut(inside)
result = rim
