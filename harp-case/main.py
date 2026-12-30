"""Harp soundbox · Caja de arpa · CERN-OHL-W-2.0

A tapered acoustic chamber with five circular rear ports. Both edges follow the tilted board and the depth decreases along the bank.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


datum = float(PARAM(lambda: datum, 1380))
slope = float(PARAM(lambda: slope, 0.965))
pitch = float(PARAM(lambda: pitch, 15.75))
width = float(PARAM(lambda: width, 354))
tip = float(PARAM(lambda: tip, 122))
skin = float(PARAM(lambda: skin, 6.2))
wall = float(PARAM(lambda: wall, 7))
bass_depth = float(PARAM(lambda: bass_depth, 287))
treble_depth = float(PARAM(lambda: treble_depth, 116))
port = float(PARAM(lambda: port, 94))

back_end_0 = (
    cq.Workplane("XY")
    .polyline(
        (
            (
                (datum - slope * ((0) - 70) + skin),
                -((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
            (
                ((datum - slope * ((0) - 70) + skin) + bass_depth),
                -((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
            (
                ((datum - slope * ((0) - 70) + skin) + bass_depth),
                ((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
            (
                (datum - slope * ((0) - 70) + skin),
                ((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
        )
    )
    .close()
)
back_end_1 = (
    cq.Workplane("XY")
    .polyline(
        (
            (
                (datum - slope * ((46 * pitch + 132 - 0) - 70) + skin),
                -(
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - 0) / (46 * pitch + 132)
                    )
                    / 2
                    - 0
                ),
            ),
            (
                ((datum - slope * ((46 * pitch + 132 - 0) - 70) + skin) + treble_depth),
                -(
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - 0) / (46 * pitch + 132)
                    )
                    / 2
                    - 0
                ),
            ),
            (
                ((datum - slope * ((46 * pitch + 132 - 0) - 70) + skin) + treble_depth),
                (
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - 0) / (46 * pitch + 132)
                    )
                    / 2
                    - 0
                ),
            ),
            (
                (datum - slope * ((46 * pitch + 132 - 0) - 70) + skin),
                (
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - 0) / (46 * pitch + 132)
                    )
                    / 2
                    - 0
                ),
            ),
        )
    )
    .close()
)
back_web_station_1 = back_end_1.val().translate((0, 0, 46 * pitch + 132 - 2 * (0)))
back_web = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([back_end_0.val(), back_web_station_1], True)]
)
back_upright = back_web.rotate((0, 0, 0), (1, 0, 0), -90)
back = back_upright.translate((0, -70 + 0, 0))
air_end_0 = (
    cq.Workplane("XY")
    .polyline(
        (
            (
                (datum - slope * ((wall) - 70) + skin - 2),
                -((width + (tip - width) * (wall) / (46 * pitch + 132)) / 2 - wall),
            ),
            (
                (
                    (datum - slope * ((wall) - 70) + skin - 2)
                    + bass_depth
                    + (treble_depth - bass_depth) * (wall) / (46 * pitch + 132)
                    - wall
                    + 2
                ),
                -((width + (tip - width) * (wall) / (46 * pitch + 132)) / 2 - wall),
            ),
            (
                (
                    (datum - slope * ((wall) - 70) + skin - 2)
                    + bass_depth
                    + (treble_depth - bass_depth) * (wall) / (46 * pitch + 132)
                    - wall
                    + 2
                ),
                ((width + (tip - width) * (wall) / (46 * pitch + 132)) / 2 - wall),
            ),
            (
                (datum - slope * ((wall) - 70) + skin - 2),
                ((width + (tip - width) * (wall) / (46 * pitch + 132)) / 2 - wall),
            ),
        )
    )
    .close()
)
air_end_1 = (
    cq.Workplane("XY")
    .polyline(
        (
            (
                (datum - slope * ((46 * pitch + 132 - wall) - 70) + skin - 2),
                -(
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - wall) / (46 * pitch + 132)
                    )
                    / 2
                    - wall
                ),
            ),
            (
                (
                    (datum - slope * ((46 * pitch + 132 - wall) - 70) + skin - 2)
                    + bass_depth
                    + (treble_depth - bass_depth)
                    * (46 * pitch + 132 - wall)
                    / (46 * pitch + 132)
                    - wall
                    + 2
                ),
                -(
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - wall) / (46 * pitch + 132)
                    )
                    / 2
                    - wall
                ),
            ),
            (
                (
                    (datum - slope * ((46 * pitch + 132 - wall) - 70) + skin - 2)
                    + bass_depth
                    + (treble_depth - bass_depth)
                    * (46 * pitch + 132 - wall)
                    / (46 * pitch + 132)
                    - wall
                    + 2
                ),
                (
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - wall) / (46 * pitch + 132)
                    )
                    / 2
                    - wall
                ),
            ),
            (
                (datum - slope * ((46 * pitch + 132 - wall) - 70) + skin - 2),
                (
                    (
                        width
                        + (tip - width) * (46 * pitch + 132 - wall) / (46 * pitch + 132)
                    )
                    / 2
                    - wall
                ),
            ),
        )
    )
    .close()
)
air_web_station_1 = air_end_1.val().translate((0, 0, 46 * pitch + 132 - 2 * (wall)))
air_web = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([air_end_0.val(), air_web_station_1], True)]
)
air_upright = air_web.rotate((0, 0, 0), (1, 0, 0), -90)
air = air_upright.translate((0, -70 + wall, 0))
chamber = back.cut(air)
drill_0_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(port * 0.5, bass_depth, cq.Vector(0, 0, -(bass_depth) / 2))]
)
drill_0 = drill_0_blank.translate((0, 0, (bass_depth) * (0.5)))
bore_0 = drill_0.rotate((0, 0, 0), (0, 1, 0), 90)
opening_0 = bore_0.translate(
    (
        datum
        - slope * ((46 * pitch + 132) * 0.16666666666666666 - 70)
        + skin
        + (bass_depth * (1 - 0.16666666666666666) + treble_depth * 0.16666666666666666)
        * 0.5,
        ((46 * pitch + 132) * 0.16666666666666666 - 70),
        0,
    )
)
shell_0 = chamber.cut(opening_0)
drill_1_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            port * 0.449, bass_depth, cq.Vector(0, 0, -(bass_depth) / 2)
        )
    ]
)
drill_1 = drill_1_blank.translate((0, 0, (bass_depth) * (0.5)))
bore_1 = drill_1.rotate((0, 0, 0), (0, 1, 0), 90)
opening_1 = bore_1.translate(
    (
        datum
        - slope * ((46 * pitch + 132) * 0.3333333333333333 - 70)
        + skin
        + (bass_depth * (1 - 0.3333333333333333) + treble_depth * 0.3333333333333333)
        * 0.5,
        ((46 * pitch + 132) * 0.3333333333333333 - 70),
        0,
    )
)
shell_1 = shell_0.cut(opening_1)
drill_2_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            port * 0.398, bass_depth, cq.Vector(0, 0, -(bass_depth) / 2)
        )
    ]
)
drill_2 = drill_2_blank.translate((0, 0, (bass_depth) * (0.5)))
bore_2 = drill_2.rotate((0, 0, 0), (0, 1, 0), 90)
opening_2 = bore_2.translate(
    (
        datum
        - slope * ((46 * pitch + 132) * 0.5 - 70)
        + skin
        + (bass_depth * (1 - 0.5) + treble_depth * 0.5) * 0.5,
        ((46 * pitch + 132) * 0.5 - 70),
        0,
    )
)
shell_2 = shell_1.cut(opening_2)
drill_3_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            port * 0.347, bass_depth, cq.Vector(0, 0, -(bass_depth) / 2)
        )
    ]
)
drill_3 = drill_3_blank.translate((0, 0, (bass_depth) * (0.5)))
bore_3 = drill_3.rotate((0, 0, 0), (0, 1, 0), 90)
opening_3 = bore_3.translate(
    (
        datum
        - slope * ((46 * pitch + 132) * 0.6666666666666666 - 70)
        + skin
        + (bass_depth * (1 - 0.6666666666666666) + treble_depth * 0.6666666666666666)
        * 0.5,
        ((46 * pitch + 132) * 0.6666666666666666 - 70),
        0,
    )
)
shell_3 = shell_2.cut(opening_3)
drill_4_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            port * 0.29600000000000004, bass_depth, cq.Vector(0, 0, -(bass_depth) / 2)
        )
    ]
)
drill_4 = drill_4_blank.translate((0, 0, (bass_depth) * (0.5)))
bore_4 = drill_4.rotate((0, 0, 0), (0, 1, 0), 90)
opening_4 = bore_4.translate(
    (
        datum
        - slope * ((46 * pitch + 132) * 0.8333333333333334 - 70)
        + skin
        + (bass_depth * (1 - 0.8333333333333334) + treble_depth * 0.8333333333333334)
        * 0.5,
        ((46 * pitch + 132) * 0.8333333333333334 - 70),
        0,
    )
)
shell_4 = shell_3.cut(opening_4)
result = shell_4
