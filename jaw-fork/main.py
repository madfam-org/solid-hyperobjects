"""Jaw harp frame · Arco de birimbao · CERN-OHL-W-2.0

Two parallel jaws open into a curved bow. The tongue seat occupies the bottom half of the narrow root crossbar.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


width = float(PARAM(lambda: width, 33))
rod = float(PARAM(lambda: rod, 5.7))
run = float(PARAM(lambda: run, 78))
bow = float(PARAM(lambda: bow, 39))
gap = float(PARAM(lambda: gap, 4.2))

t = gap / 2
a = width / 2
b = a - rod
u = bow * 0.40
bend = (
    cq.Workplane("XY")
    .polyline(
        (
            (run, t),
            (run, t + rod),
            (bow, t + rod),
            (bow * 0.71, a * 0.8),
            (u, a),
            (0, a),
            (-rod, a - rod * 0.45),
            (-rod, -a + rod * 0.45),
            (0, -a),
            (u, -a),
            (bow * 0.71, -a * 0.8),
            (bow, -t - rod),
            (run, -t - rod),
            (run, -t),
            (bow - rod * 0.4, -t),
            (bow * 0.71 - rod * 0.34, -b * 0.8),
            (u, -b),
            (0, -b),
            (0, b),
            (u, b),
            (bow * 0.71 - rod * 0.34, b * 0.8),
            (bow - rod * 0.4, t),
        )
    )
    .close()
)
fork_blank = bend.extrude(rod)
fork = fork_blank.translate((0, 0, -rod / 2))
seat_blank = (
    cq.Workplane("XY")
    .rect(rod + 2, gap)
    .extrude(rod / 2 + 1)
    .translate((0, 0, -(rod / 2 + 1) / 2))
)
seat = seat_blank.translate((-rod / 2, 0, (rod / 2 + 1) * (0.5)))
frame = fork.cut(seat)
result = frame
