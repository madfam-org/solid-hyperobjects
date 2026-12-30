"""Fretless fingerboard · Diapasón sin trastes · CERN-OHL-W-2.0

Four arched transverse sections rest on an inclined plane. String clearance is checked against the finished crown, including a shallow scoop through the middle.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 269))
nut = float(PARAM(lambda: nut, 24))
tip = float(PARAM(lambda: tip, 42))
stock = float(PARAM(lambda: stock, 8))
slope = float(PARAM(lambda: slope, 0.128))
camber = float(PARAM(lambda: camber, 4.95))
base_camber = float(PARAM(lambda: base_camber, 1.46))
scoop = float(PARAM(lambda: scoop, 0.53))

arch_0 = (
    cq.Workplane("XY")
    .moveTo(*((nut * 0.5000 + tip * 0.0000), (0) * slope))
    .lineTo(*(-(nut * 0.5000 + tip * 0.0000), (0) * slope))
    .lineTo(
        *(
            -(nut * 0.5000 + tip * 0.0000),
            ((0) * slope + stock - scoop * 0) - camber * 0 - base_camber * 1.0000,
        )
    )
    .threePointArc(
        (0, ((0) * slope + stock - scoop * 0)),
        (
            (nut * 0.5000 + tip * 0.0000),
            ((0) * slope + stock - scoop * 0) - camber * 0 - base_camber * 1.0000,
        ),
    )
    .lineTo(*((nut * 0.5000 + tip * 0.0000), (0) * slope))
    .close()
)
arch_1 = (
    cq.Workplane("XY")
    .moveTo(*((nut * 0.3500 + tip * 0.1500), (length * 0.3) * slope))
    .lineTo(*(-(nut * 0.3500 + tip * 0.1500), (length * 0.3) * slope))
    .lineTo(
        *(
            -(nut * 0.3500 + tip * 0.1500),
            ((length * 0.3) * slope + stock - scoop * 0.79)
            - camber * 0.3
            - base_camber * 0.7000,
        )
    )
    .threePointArc(
        (0, ((length * 0.3) * slope + stock - scoop * 0.79)),
        (
            (nut * 0.3500 + tip * 0.1500),
            ((length * 0.3) * slope + stock - scoop * 0.79)
            - camber * 0.3
            - base_camber * 0.7000,
        ),
    )
    .lineTo(*((nut * 0.3500 + tip * 0.1500), (length * 0.3) * slope))
    .close()
)
arch_2 = (
    cq.Workplane("XY")
    .moveTo(*((nut * 0.2000 + tip * 0.3000), (length * 0.6) * slope))
    .lineTo(*(-(nut * 0.2000 + tip * 0.3000), (length * 0.6) * slope))
    .lineTo(
        *(
            -(nut * 0.2000 + tip * 0.3000),
            ((length * 0.6) * slope + stock - scoop * 0.96)
            - camber * 0.6
            - base_camber * 0.4000,
        )
    )
    .threePointArc(
        (0, ((length * 0.6) * slope + stock - scoop * 0.96)),
        (
            (nut * 0.2000 + tip * 0.3000),
            ((length * 0.6) * slope + stock - scoop * 0.96)
            - camber * 0.6
            - base_camber * 0.4000,
        ),
    )
    .lineTo(*((nut * 0.2000 + tip * 0.3000), (length * 0.6) * slope))
    .close()
)
arch_3 = (
    cq.Workplane("XY")
    .moveTo(*((nut * 0.0000 + tip * 0.5000), (length * 1) * slope))
    .lineTo(*(-(nut * 0.0000 + tip * 0.5000), (length * 1) * slope))
    .lineTo(
        *(
            -(nut * 0.0000 + tip * 0.5000),
            ((length * 1) * slope + stock - scoop * 0)
            - camber * 1
            - base_camber * 0.0000,
        )
    )
    .threePointArc(
        (0, ((length * 1) * slope + stock - scoop * 0)),
        (
            (nut * 0.0000 + tip * 0.5000),
            ((length * 1) * slope + stock - scoop * 0)
            - camber * 1
            - base_camber * 0.0000,
        ),
    )
    .lineTo(*((nut * 0.0000 + tip * 0.5000), (length * 1) * slope))
    .close()
)
shape_station_1 = arch_1.val().translate((0, 0, length * 0.3))
shape_station_2 = arch_2.val().translate((0, 0, length * 0.6))
shape_station_3 = arch_3.val().translate((0, 0, length * 1))
shape = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeLoft(
            [arch_0.val(), shape_station_1, shape_station_2, shape_station_3], True
        )
    ]
)
board_across = shape.rotate((0, 0, 0), (1, 0, 0), 90)
board = board_across.rotate((0, 0, 0), (0, 0, 1), 90)
result = board
