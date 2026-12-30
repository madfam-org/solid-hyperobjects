"""Course bearing · Apoyos de un orden · CERN-OHL-W-2.0

The two bearing crowns and their web form one longitudinal support. The origin is at the foot of the near crown.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 660))
width = float(PARAM(lambda: width, 11.8))
pad = float(PARAM(lambda: pad, 6))
height = float(PARAM(lambda: height, 59))
base = float(PARAM(lambda: base, 3))

web_blank = (
    cq.Workplane("XY")
    .rect(width, length + pad)
    .extrude(base)
    .translate((0, 0, -(base) / 2))
)
web = web_blank.translate((0, length / 2, (base) * (0.5)))
near_base_blank = (
    cq.Workplane("XY")
    .rect(width, pad)
    .extrude(height - base / 2 - 2)
    .translate((0, 0, -(height - base / 2 - 2) / 2))
)
near_base = near_base_blank.translate(
    (0, 0, (base / 2) + ((height - base / 2 - 2) * (0.5)))
)
near_edge_blank = (
    cq.Workplane("XY").rect(width, 1).extrude(3).translate((0, 0, -(3) / 2))
)
near_edge = near_edge_blank.translate((0, 0, (height - 3) + ((3) * (0.5))))
near_seat = near_base.union(near_edge)
with_near = web.union(near_seat)
far_base_blank = (
    cq.Workplane("XY")
    .rect(width, pad)
    .extrude(height - base / 2 - 2)
    .translate((0, 0, -(height - base / 2 - 2) / 2))
)
far_base = far_base_blank.translate(
    (0, length, (base / 2) + ((height - base / 2 - 2) * (0.5)))
)
far_edge_blank = (
    cq.Workplane("XY").rect(width, 1).extrude(3).translate((0, 0, -(3) / 2))
)
far_edge = far_edge_blank.translate((0, length, (height - 3) + ((3) * (0.5))))
far_seat = far_base.union(far_edge)
with_far = with_near.union(far_seat)
result = with_far
