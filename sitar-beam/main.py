"""Sitar neck · Mástil de sitar · CERN-OHL-W-2.0

A hollow neck, an internal channel and side peg bores. The upper face carries independently positioned fret arches. Each short string has a separate side post and pin.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 674))
width = float(PARAM(lambda: width, 106))
depth = float(PARAM(lambda: depth, 55))
wall = float(PARAM(lambda: wall, 7))
peg = float(PARAM(lambda: peg, 6.7))

beam_blank = (
    cq.Workplane("XY")
    .rect(length + 6, width)
    .extrude(depth)
    .translate((0, 0, -(depth) / 2))
)
beam = beam_blank.translate((length * 0.5 - 3, 0, (-depth) + ((depth) * (0.5))))
air_blank = (
    cq.Workplane("XY")
    .rect(length - 2 * wall, width - 2 * wall)
    .extrude(depth - 2 * wall)
    .translate((0, 0, -(depth - 2 * wall) / 2))
)
air = air_blank.translate(
    (length * 0.5, 0, (-depth + wall) + ((depth - 2 * wall) * (0.5)))
)
hollow = beam.cut(air)
hole_pulse_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_pulse = hole_pulse_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_pulse = hole_pulse.rotate((0, 0, 0), (1, 0, 0), 90)
bore_pulse = shaft_pulse.translate((length * 223 / 674, width * 0.5 + 1, -depth * 0.5))
block_pulse = hollow.cut(bore_pulse)
hole_ring_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_ring = hole_ring_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_ring = hole_ring.rotate((0, 0, 0), (1, 0, 0), 90)
bore_ring = shaft_ring.translate((length * 502 / 674, width * 0.5 + 1, -depth * 0.5))
block_ring = block_pulse.cut(bore_ring)
hole_taraf_1_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_1 = hole_taraf_1_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_1 = hole_taraf_1.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_1 = shaft_taraf_1.translate(
    (length * 37 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_1 = block_ring.cut(bore_taraf_1)
hole_taraf_2_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_2 = hole_taraf_2_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_2 = hole_taraf_2.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_2 = shaft_taraf_2.translate(
    (length * 77 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_2 = block_taraf_1.cut(bore_taraf_2)
hole_taraf_3_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_3 = hole_taraf_3_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_3 = hole_taraf_3.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_3 = shaft_taraf_3.translate(
    (length * 117 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_3 = block_taraf_2.cut(bore_taraf_3)
hole_taraf_4_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_4 = hole_taraf_4_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_4 = hole_taraf_4.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_4 = shaft_taraf_4.translate(
    (length * 157 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_4 = block_taraf_3.cut(bore_taraf_4)
hole_taraf_5_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_5 = hole_taraf_5_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_5 = hole_taraf_5.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_5 = shaft_taraf_5.translate(
    (length * 197 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_5 = block_taraf_4.cut(bore_taraf_5)
hole_taraf_6_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_6 = hole_taraf_6_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_6 = hole_taraf_6.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_6 = shaft_taraf_6.translate(
    (length * 237 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_6 = block_taraf_5.cut(bore_taraf_6)
hole_taraf_7_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_7 = hole_taraf_7_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_7 = hole_taraf_7.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_7 = shaft_taraf_7.translate(
    (length * 277 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_7 = block_taraf_6.cut(bore_taraf_7)
hole_taraf_8_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_8 = hole_taraf_8_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_8 = hole_taraf_8.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_8 = shaft_taraf_8.translate(
    (length * 317 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_8 = block_taraf_7.cut(bore_taraf_8)
hole_taraf_9_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_9 = hole_taraf_9_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_9 = hole_taraf_9.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_9 = shaft_taraf_9.translate(
    (length * 357 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_9 = block_taraf_8.cut(bore_taraf_9)
hole_taraf_10_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_10 = hole_taraf_10_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_10 = hole_taraf_10.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_10 = shaft_taraf_10.translate(
    (length * 397 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_10 = block_taraf_9.cut(bore_taraf_10)
hole_taraf_11_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_11 = hole_taraf_11_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_11 = hole_taraf_11.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_11 = shaft_taraf_11.translate(
    (length * 437 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_11 = block_taraf_10.cut(bore_taraf_11)
hole_taraf_12_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_12 = hole_taraf_12_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_12 = hole_taraf_12.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_12 = shaft_taraf_12.translate(
    (length * 477 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_12 = block_taraf_11.cut(bore_taraf_12)
hole_taraf_13_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_taraf_13 = hole_taraf_13_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_taraf_13 = hole_taraf_13.rotate((0, 0, 0), (1, 0, 0), -90)
bore_taraf_13 = shaft_taraf_13.translate(
    (length * 517 / 674, -width * 0.5 - 1, -depth * 0.5)
)
block_taraf_13 = block_taraf_12.cut(bore_taraf_13)
result = block_taraf_13
