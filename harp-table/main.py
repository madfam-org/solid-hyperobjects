"""Harp soundboard · Tabla armónica de arpa · CERN-OHL-W-2.0

A sloping trapezoid carries the string eyes along its centreline. The plate tapers across the string plane, with equal thickness measured along the string.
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

board_end_0 = (
    cq.Workplane("XY")
    .polyline(
        (
            (
                (datum - slope * ((0) - 70) + 0),
                -((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
            (
                ((datum - slope * ((0) - 70) + 0) + skin),
                -((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
            (
                ((datum - slope * ((0) - 70) + 0) + skin),
                ((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
            (
                (datum - slope * ((0) - 70) + 0),
                ((width + (tip - width) * (0) / (46 * pitch + 132)) / 2 - 0),
            ),
        )
    )
    .close()
)
board_end_1 = (
    cq.Workplane("XY")
    .polyline(
        (
            (
                (datum - slope * ((46 * pitch + 132 - 0) - 70) + 0),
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
                ((datum - slope * ((46 * pitch + 132 - 0) - 70) + 0) + skin),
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
                ((datum - slope * ((46 * pitch + 132 - 0) - 70) + 0) + skin),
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
                (datum - slope * ((46 * pitch + 132 - 0) - 70) + 0),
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
board_web_station_1 = board_end_1.val().translate((0, 0, 46 * pitch + 132 - 2 * (0)))
board_web = cq.Workplane("XY").newObject(
    [cq.Solid.makeLoft([board_end_0.val(), board_web_station_1], True)]
)
board_upright = board_web.rotate((0, 0, 0), (1, 0, 0), -90)
board = board_upright.translate((0, -70 + 0, 0))
result = board
