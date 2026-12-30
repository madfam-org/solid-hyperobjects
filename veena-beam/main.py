"""Veena neck · Mástil de vina · CERN-OHL-W-2.0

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


length = float(PARAM(lambda: length, 637))
width = float(PARAM(lambda: width, 106))
depth = float(PARAM(lambda: depth, 67))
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
bore_pulse = shaft_pulse.translate((length * 130 / 637, width * 0.5 + 1, -depth * 0.5))
block_pulse = hollow.cut(bore_pulse)
hole_pulse_two_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_pulse_two = hole_pulse_two_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_pulse_two = hole_pulse_two.rotate((0, 0, 0), (1, 0, 0), 90)
bore_pulse_two = shaft_pulse_two.translate(
    (length * 215 / 637, width * 0.5 + 1, -depth * 0.5)
)
block_pulse_two = block_pulse.cut(bore_pulse_two)
hole_pulse_three_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(peg / 2, wall + 2, cq.Vector(0, 0, -(wall + 2) / 2))]
)
hole_pulse_three = hole_pulse_three_blank.translate((0, 0, (wall + 2) * (0.5)))
shaft_pulse_three = hole_pulse_three.rotate((0, 0, 0), (1, 0, 0), 90)
bore_pulse_three = shaft_pulse_three.translate(
    (length * 305 / 637, width * 0.5 + 1, -depth * 0.5)
)
block_pulse_three = block_pulse_two.cut(bore_pulse_three)
result = block_pulse_three
