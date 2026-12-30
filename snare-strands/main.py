"""Snare wire set · Bordonera · CERN-OHL-W-2.0

Two spring bars rest across opposite sides of the resonant hoop. Sixteen parallel wires bridge the bars just below the film.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 355.6))
inset = float(PARAM(lambda: inset, 22))
pitch = float(PARAM(lambda: pitch, 2.2))
wire = float(PARAM(lambda: wire, 0.5))
drop = float(PARAM(lambda: drop, 13.48))

span = diameter - 2 * inset
half_width = pitch * 9
end_0_blank = (
    cq.Workplane("XY")
    .rect(half_width * 2, inset + 3)
    .extrude(2)
    .translate((0, 0, -(2) / 2))
)
end_0 = end_0_blank.translate((0, -inset / 2, 1.0))
bar_0_blank = (
    cq.Workplane("XY")
    .rect(half_width * 2, 2)
    .extrude(drop + 2)
    .translate((0, 0, -(drop + 2) / 2))
)
bar_0 = bar_0_blank.translate((0, -inset, (-drop - wire / 2) + ((drop + 2) * (0.5))))
anchor_0 = end_0.union(bar_0)
strand_00_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_00 = strand_00_blank.translate(
    (pitch * (0 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_0 = anchor_0.union(strand_00)
strand_01_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_01 = strand_01_blank.translate(
    (pitch * (1 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_1 = rail_0.union(strand_01)
strand_02_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_02 = strand_02_blank.translate(
    (pitch * (2 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_2 = rail_1.union(strand_02)
strand_03_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_03 = strand_03_blank.translate(
    (pitch * (3 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_3 = rail_2.union(strand_03)
strand_04_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_04 = strand_04_blank.translate(
    (pitch * (4 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_4 = rail_3.union(strand_04)
strand_05_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_05 = strand_05_blank.translate(
    (pitch * (5 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_5 = rail_4.union(strand_05)
strand_06_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_06 = strand_06_blank.translate(
    (pitch * (6 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_6 = rail_5.union(strand_06)
strand_07_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_07 = strand_07_blank.translate(
    (pitch * (7 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_7 = rail_6.union(strand_07)
strand_08_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_08 = strand_08_blank.translate(
    (pitch * (8 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_8 = rail_7.union(strand_08)
strand_09_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_09 = strand_09_blank.translate(
    (pitch * (9 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_9 = rail_8.union(strand_09)
strand_10_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_10 = strand_10_blank.translate(
    (pitch * (10 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_10 = rail_9.union(strand_10)
strand_11_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_11 = strand_11_blank.translate(
    (pitch * (11 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_11 = rail_10.union(strand_11)
strand_12_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_12 = strand_12_blank.translate(
    (pitch * (12 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_12 = rail_11.union(strand_12)
strand_13_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_13 = strand_13_blank.translate(
    (pitch * (13 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_13 = rail_12.union(strand_13)
strand_14_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_14 = strand_14_blank.translate(
    (pitch * (14 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_14 = rail_13.union(strand_14)
strand_15_blank = (
    cq.Workplane("XY").rect(wire, span).extrude(wire).translate((0, 0, -(wire) / 2))
)
strand_15 = strand_15_blank.translate(
    (pitch * (15 - 7.5), -diameter / 2, (-drop - wire / 2) + ((wire) * (0.5)))
)
rail_15 = rail_14.union(strand_15)
end_1_blank = (
    cq.Workplane("XY")
    .rect(half_width * 2, inset + 3)
    .extrude(2)
    .translate((0, 0, -(2) / 2))
)
end_1 = end_1_blank.translate((0, -diameter + inset / 2, 1.0))
bar_1_blank = (
    cq.Workplane("XY")
    .rect(half_width * 2, 2)
    .extrude(drop + 2)
    .translate((0, 0, -(drop + 2) / 2))
)
bar_1 = bar_1_blank.translate(
    (0, -diameter + inset, (-drop - wire / 2) + ((drop + 2) * (0.5)))
)
anchor_1 = end_1.union(bar_1)
wires = rail_15.union(anchor_1)
result = wires
