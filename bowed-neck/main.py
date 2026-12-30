"""Bowed neck · Mango de arco · CERN-OHL-W-2.0

The crown of the grip slopes up from the nut to the overstand. A rounded back merges into the heel. Local x runs towards the bridge.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 130))
nut = float(PARAM(lambda: nut, 24))
neck = float(PARAM(lambda: neck, 37))
grip = float(PARAM(lambda: grip, 13.7))
slope = float(PARAM(lambda: slope, 0.128))
step = float(PARAM(lambda: step, 9.6))
heel = float(PARAM(lambda: heel, 26))
rib_depth = float(PARAM(lambda: rib_depth, 31))
shelf = float(PARAM(lambda: shelf, 5.6))

lift = length * slope
low = lift - step - rib_depth
run = length - heel * 0.48
w = nut / 2
delta = (neck - nut) / 2
grip_0 = (
    cq.Workplane("XY")
    .moveTo(*((w + delta * (0) / length), (0) * slope))
    .lineTo(*(-(w + delta * (0) / length), (0) * slope))
    .lineTo(*(-(w + delta * (0) / length), (0) * slope - 0.24 * grip))
    .threePointArc(
        (0, (0) * slope - grip), ((w + delta * (0) / length), (0) * slope - 0.24 * grip)
    )
    .lineTo(*((w + delta * (0) / length), (0) * slope))
    .close()
)
grip_1 = (
    cq.Workplane("XY")
    .moveTo(*((w + delta * (length * 0.24) / length), (length * 0.24) * slope))
    .lineTo(*(-(w + delta * (length * 0.24) / length), (length * 0.24) * slope))
    .lineTo(
        *(
            -(w + delta * (length * 0.24) / length),
            (length * 0.24) * slope - 0.24 * grip * 1.02,
        )
    )
    .threePointArc(
        (0, (length * 0.24) * slope - grip * 1.02),
        (
            (w + delta * (length * 0.24) / length),
            (length * 0.24) * slope - 0.24 * grip * 1.02,
        ),
    )
    .lineTo(*((w + delta * (length * 0.24) / length), (length * 0.24) * slope))
    .close()
)
grip_2 = (
    cq.Workplane("XY")
    .moveTo(*((w + delta * (length * 0.66) / length), (length * 0.66) * slope))
    .lineTo(*(-(w + delta * (length * 0.66) / length), (length * 0.66) * slope))
    .lineTo(
        *(
            -(w + delta * (length * 0.66) / length),
            (length * 0.66) * slope - 0.24 * grip * 1.15,
        )
    )
    .threePointArc(
        (0, (length * 0.66) * slope - grip * 1.15),
        (
            (w + delta * (length * 0.66) / length),
            (length * 0.66) * slope - 0.24 * grip * 1.15,
        ),
    )
    .lineTo(*((w + delta * (length * 0.66) / length), (length * 0.66) * slope))
    .close()
)
grip_3 = (
    cq.Workplane("XY")
    .moveTo(*((w + delta * (length - heel) / length), (length - heel) * slope))
    .lineTo(*(-(w + delta * (length - heel) / length), (length - heel) * slope))
    .lineTo(
        *(
            -(w + delta * (length - heel) / length),
            (length - heel) * slope - 0.24 * grip * 1.21,
        )
    )
    .threePointArc(
        (0, (length - heel) * slope - grip * 1.21),
        (
            (w + delta * (length - heel) / length),
            (length - heel) * slope - 0.24 * grip * 1.21,
        ),
    )
    .lineTo(*((w + delta * (length - heel) / length), (length - heel) * slope))
    .close()
)
grip_4 = (
    cq.Workplane("XY")
    .moveTo(*((w + delta * (run) / length), (run) * slope))
    .lineTo(*(-(w + delta * (run) / length), (run) * slope))
    .lineTo(*(-(w + delta * (run) / length), (run) * slope - 0.24 * grip * 1.45))
    .threePointArc(
        (0, (run) * slope - grip * 1.45),
        ((w + delta * (run) / length), (run) * slope - 0.24 * grip * 1.45),
    )
    .lineTo(*((w + delta * (run) / length), (run) * slope))
    .close()
)
grip_5 = (
    cq.Workplane("XY")
    .moveTo(*((w + delta * (length) / length), (length) * slope))
    .lineTo(*(-(w + delta * (length) / length), (length) * slope))
    .lineTo(*(-(w + delta * (length) / length), (length) * slope - 0.24 * grip * 1.47))
    .threePointArc(
        (0, (length) * slope - grip * 1.47),
        ((w + delta * (length) / length), (length) * slope - 0.24 * grip * 1.47),
    )
    .lineTo(*((w + delta * (length) / length), (length) * slope))
    .close()
)
hand_station_1 = grip_1.val().translate((0, 0, length * 0.24))
hand_station_2 = grip_2.val().translate((0, 0, length * 0.66))
hand_station_3 = grip_3.val().translate((0, 0, length - heel))
hand_station_4 = grip_4.val().translate((0, 0, run))
hand_station_5 = grip_5.val().translate((0, 0, length))
hand = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeLoft(
            [
                grip_0.val(),
                hand_station_1,
                hand_station_2,
                hand_station_3,
                hand_station_4,
                hand_station_5,
            ],
            True,
        )
    ]
)
stock_across = hand.rotate((0, 0, 0), (1, 0, 0), 90)
stock = stock_across.rotate((0, 0, 0), (0, 0, 1), 90)
cheek = (
    cq.Workplane("XZ")
    .polyline(
        (
            (length - heel, (length - heel) * slope - grip * 0.86),
            (length - heel * 0.68, low + rib_depth * 0.36),
            (length - heel * 0.51, low),
            (length, low),
            (length, lift - grip * 0.46),
            (length - heel, (length - heel) * slope - grip * 0.46),
        )
    )
    .close()
)
heel_block_blank = cheek.extrude(neck * 0.823)
heel_block = heel_block_blank.translate((0, neck * 0.4115, 0))
back = stock.union(heel_block)
support_blank = (
    cq.Workplane("XY")
    .rect(shelf, nut)
    .extrude(grip * 0.76)
    .translate((0, 0, -(grip * 0.76) / 2))
)
support = support_blank.translate(
    (-shelf / 2, 0, (-grip * 0.76) + ((grip * 0.76) * (0.5)))
)
wood = back.union(support)
result = wood
