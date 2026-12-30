"""Drone reed · Lengüeta de bordón · CERN-OHL-W-2.0

A beating reed socket. The side opening is shorter than the raised tongue. Both ends connect to the internal airway.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 8.6))
wall = float(PARAM(lambda: wall, 2.15))
length = float(PARAM(lambda: length, 57))
span = float(PARAM(lambda: span, 37))
stock = float(PARAM(lambda: stock, 0.57))
gap = float(PARAM(lambda: gap, 0.63))

r = bore / 2
s = r + wall
w = bore * 0.51
wood_blank = (
    cq.Workplane("XY").circle(s).extrude(length).translate((0, 0, -(length) / 2))
)
wood = wood_blank.translate((0, 0, (length) * (0.5)))
passage_blank = (
    cq.Workplane("XY")
    .circle(r)
    .extrude(length + 2)
    .translate((0, 0, -(length + 2) / 2))
)
passage = passage_blank.translate((0, 0, (-1) + ((length + 2) * (0.5))))
channel = wood.cut(passage)
slot_blank = (
    cq.Workplane("XY")
    .rect(w, s + 2)
    .extrude(span * 0.78)
    .translate((0, 0, -(span * 0.78) / 2))
)
slot = slot_blank.translate((0, -s / 2, (length * 0.26) + ((span * 0.78) * (0.5))))
opening = channel.cut(slot)
leaf_profile = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-s + 0.37, length * 0.16),
            (-s - stock, length * 0.16),
            (-s - stock - gap, length * 0.16 + span),
            (-s - gap, length * 0.16 + span),
        )
    )
    .close()
)
tongue_blank = leaf_profile.extrude(w + 0.81)
tongue = tongue_blank.translate((-(w + 0.81) / 2, 0, 0))
socket = opening.union(tongue)
result = socket
