"""Pedal harp frame · Bastidor de arpa · CERN-OHL-W-2.0

The string plane is z zero. A tapered sequence of stations follows the bass to treble scaling law. End cheeks meet the sloping deck. The lower arm acts as the pillar.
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
bass = float(PARAM(lambda: bass, 1362))
treble = float(PARAM(lambda: treble, 84))
girth = float(PARAM(lambda: girth, 56))
clearance = float(PARAM(lambda: clearance, 11))

outline = (
    cq.Workplane("XY")
    .polyline(
        (
            (datum + slope * 23, -23),
            (
                datum - slope * 0 * pitch - 10 - treble - (bass - treble) * 1.0 + 27,
                0 * pitch,
            ),
            (
                datum
                - slope * 2 * pitch
                - 10
                - treble
                - (bass - treble) * 0.9180266377
                + 27,
                2 * pitch,
            ),
            (
                datum
                - slope * 4 * pitch
                - 10
                - treble
                - (bass - treble) * 0.8389727887
                + 27,
                4 * pitch,
            ),
            (
                datum
                - slope * 6 * pitch
                - 10
                - treble
                - (bass - treble) * 0.7631696435
                + 27,
                6 * pitch,
            ),
            (
                datum
                - slope * 8 * pitch
                - 10
                - treble
                - (bass - treble) * 0.6908863973
                + 27,
                8 * pitch,
            ),
            (
                datum
                - slope * 10 * pitch
                - 10
                - treble
                - (bass - treble) * 0.6223315982
                + 27,
                10 * pitch,
            ),
            (
                datum
                - slope * 12 * pitch
                - 10
                - treble
                - (bass - treble) * 0.5576554594
                + 27,
                12 * pitch,
            ),
            (
                datum
                - slope * 14 * pitch
                - 10
                - treble
                - (bass - treble) * 0.4969530031
                + 27,
                14 * pitch,
            ),
            (
                datum
                - slope * 16 * pitch
                - 10
                - treble
                - (bass - treble) * 0.4402678943
                + 27,
                16 * pitch,
            ),
            (
                datum
                - slope * 18 * pitch
                - 10
                - treble
                - (bass - treble) * 0.3875968172
                + 27,
                18 * pitch,
            ),
            (
                datum
                - slope * 20 * pitch
                - 10
                - treble
                - (bass - treble) * 0.3388942495
                + 27,
                20 * pitch,
            ),
            (
                datum
                - slope * 22 * pitch
                - 10
                - treble
                - (bass - treble) * 0.2940774928
                + 27,
                22 * pitch,
            ),
            (
                datum
                - slope * 24 * pitch
                - 10
                - treble
                - (bass - treble) * 0.2530318271
                + 27,
                24 * pitch,
            ),
            (
                datum
                - slope * 26 * pitch
                - 10
                - treble
                - (bass - treble) * 0.215615666
                + 27,
                26 * pitch,
            ),
            (
                datum
                - slope * 28 * pitch
                - 10
                - treble
                - (bass - treble) * 0.181665605
                + 27,
                28 * pitch,
            ),
            (
                datum
                - slope * 30 * pitch
                - 10
                - treble
                - (bass - treble) * 0.1510012686
                + 27,
                30 * pitch,
            ),
            (
                datum
                - slope * 32 * pitch
                - 10
                - treble
                - (bass - treble) * 0.1234298778
                + 27,
                32 * pitch,
            ),
            (
                datum
                - slope * 34 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0987504765
                + 27,
                34 * pitch,
            ),
            (
                datum
                - slope * 36 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0767577699
                + 27,
                36 * pitch,
            ),
            (
                datum
                - slope * 38 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0572455451
                + 27,
                38 * pitch,
            ),
            (
                datum
                - slope * 40 * pitch
                - 10
                - treble
                - (bass - treble) * 0.040009656
                + 27,
                40 * pitch,
            ),
            (
                datum
                - slope * 42 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0248505692
                + 27,
                42 * pitch,
            ),
            (
                datum
                - slope * 44 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0115754778
                + 27,
                44 * pitch,
            ),
            (
                datum - slope * 46 * pitch - 10 - treble - (bass - treble) * 0.0 + 27,
                46 * pitch,
            ),
            (datum - slope * (46 * pitch + 22), 46 * pitch + 22),
            (datum - slope * (46 * pitch + 49), 46 * pitch + 49),
            (
                datum - slope * 46 * pitch - 10 - treble - (bass - treble) * 0.0 - 53,
                46 * pitch + 49,
            ),
            (
                datum - slope * 46 * pitch - 10 - treble - (bass - treble) * 0.0 - 53,
                46 * pitch,
            ),
            (
                datum
                - slope * 44 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0115754778
                - 53,
                44 * pitch,
            ),
            (
                datum
                - slope * 42 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0248505692
                - 53,
                42 * pitch,
            ),
            (
                datum
                - slope * 40 * pitch
                - 10
                - treble
                - (bass - treble) * 0.040009656
                - 53,
                40 * pitch,
            ),
            (
                datum
                - slope * 38 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0572455451
                - 53,
                38 * pitch,
            ),
            (
                datum
                - slope * 36 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0767577699
                - 53,
                36 * pitch,
            ),
            (
                datum
                - slope * 34 * pitch
                - 10
                - treble
                - (bass - treble) * 0.0987504765
                - 53,
                34 * pitch,
            ),
            (
                datum
                - slope * 32 * pitch
                - 10
                - treble
                - (bass - treble) * 0.1234298778
                - 53,
                32 * pitch,
            ),
            (
                datum
                - slope * 30 * pitch
                - 10
                - treble
                - (bass - treble) * 0.1510012686
                - 53,
                30 * pitch,
            ),
            (
                datum
                - slope * 28 * pitch
                - 10
                - treble
                - (bass - treble) * 0.181665605
                - 53,
                28 * pitch,
            ),
            (
                datum
                - slope * 26 * pitch
                - 10
                - treble
                - (bass - treble) * 0.215615666
                - 53,
                26 * pitch,
            ),
            (
                datum
                - slope * 24 * pitch
                - 10
                - treble
                - (bass - treble) * 0.2530318271
                - 53,
                24 * pitch,
            ),
            (
                datum
                - slope * 22 * pitch
                - 10
                - treble
                - (bass - treble) * 0.2940774928
                - 53,
                22 * pitch,
            ),
            (
                datum
                - slope * 20 * pitch
                - 10
                - treble
                - (bass - treble) * 0.3388942495
                - 53,
                20 * pitch,
            ),
            (
                datum
                - slope * 18 * pitch
                - 10
                - treble
                - (bass - treble) * 0.3875968172
                - 53,
                18 * pitch,
            ),
            (
                datum
                - slope * 16 * pitch
                - 10
                - treble
                - (bass - treble) * 0.4402678943
                - 53,
                16 * pitch,
            ),
            (
                datum
                - slope * 14 * pitch
                - 10
                - treble
                - (bass - treble) * 0.4969530031
                - 53,
                14 * pitch,
            ),
            (
                datum
                - slope * 12 * pitch
                - 10
                - treble
                - (bass - treble) * 0.5576554594
                - 53,
                12 * pitch,
            ),
            (
                datum
                - slope * 10 * pitch
                - 10
                - treble
                - (bass - treble) * 0.6223315982
                - 53,
                10 * pitch,
            ),
            (
                datum
                - slope * 8 * pitch
                - 10
                - treble
                - (bass - treble) * 0.6908863973
                - 53,
                8 * pitch,
            ),
            (
                datum
                - slope * 6 * pitch
                - 10
                - treble
                - (bass - treble) * 0.7631696435
                - 53,
                6 * pitch,
            ),
            (
                datum
                - slope * 4 * pitch
                - 10
                - treble
                - (bass - treble) * 0.8389727887
                - 53,
                4 * pitch,
            ),
            (
                datum
                - slope * 2 * pitch
                - 10
                - treble
                - (bass - treble) * 0.9180266377
                - 53,
                2 * pitch,
            ),
            (
                datum - slope * 0 * pitch - 10 - treble - (bass - treble) * 1.0 - 53,
                0 * pitch,
            ),
            (datum - slope * 0 * pitch - 10 - treble - (bass - treble) * 1.0 - 53, -65),
            (datum + slope * 65, -65),
        )
    )
    .close()
)
support_blank = outline.extrude(girth)
support = support_blank.translate((0, 0, -girth - clearance))
result = support
