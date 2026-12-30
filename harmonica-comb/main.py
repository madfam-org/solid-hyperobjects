"""Harmonica comb · Peine de armónica · CERN-OHL-W-2.0

A ten-channel comb. The player faces the open ends of the ten pockets. Replace each plate independently.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


pitch = float(PARAM(lambda: pitch, 10))
web = float(PARAM(lambda: web, 2.1))
back = float(PARAM(lambda: back, 3))
height = float(PARAM(lambda: height, 6.5))
depth = float(PARAM(lambda: depth, 31))

span = 10 * pitch
comb_blank = (
    cq.Workplane("XY")
    .rect(span, depth)
    .extrude(height)
    .translate((0, 0, -(height) / 2))
)
comb = comb_blank.translate((0, 0, (-height / 2) + ((height) * (0.5))))
void_1_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_1 = void_1_blank.translate(
    ((0 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_1 = comb.cut(void_1)
void_2_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_2 = void_2_blank.translate(
    ((1 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_2 = with_1.cut(void_2)
void_3_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_3 = void_3_blank.translate(
    ((2 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_3 = with_2.cut(void_3)
void_4_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_4 = void_4_blank.translate(
    ((3 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_4 = with_3.cut(void_4)
void_5_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_5 = void_5_blank.translate(
    ((4 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_5 = with_4.cut(void_5)
void_6_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_6 = void_6_blank.translate(
    ((5 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_6 = with_5.cut(void_6)
void_7_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_7 = void_7_blank.translate(
    ((6 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_7 = with_6.cut(void_7)
void_8_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_8 = void_8_blank.translate(
    ((7 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_8 = with_7.cut(void_8)
void_9_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_9 = void_9_blank.translate(
    ((8 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_9 = with_8.cut(void_9)
void_10_blank = (
    cq.Workplane("XY")
    .rect(pitch - web, depth - back + 1)
    .extrude(height + 2)
    .translate((0, 0, -(height + 2) / 2))
)
void_10 = void_10_blank.translate(
    ((9 - 4.5) * pitch, -(back + 1) / 2, (-height / 2 - 1) + ((height + 2) * (0.5)))
)
with_10 = with_9.cut(void_10)
result = with_10
