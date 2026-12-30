"""Piano key · Tecla de piano · CERN-OHL-W-2.0

A continuous wooden lever. Positive x is toward the treble, positive y away from the player. The balance is on the underside at the origin.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


face_width = float(PARAM(lambda: face_width, 22.85))
tail_width = float(PARAM(lambda: tail_width, 12.7))
face_offset = float(PARAM(lambda: face_offset, 0))
reach = float(PARAM(lambda: reach, 151))
cutback = float(PARAM(lambda: cutback, 93))
heel = float(PARAM(lambda: heel, 63))
thickness = float(PARAM(lambda: thickness, 20))

lx = -tail_width / 2
rx = tail_width / 2
x0 = face_offset - face_width / 2
x1 = face_offset + face_width / 2
shoulders = (
    cq.Workplane("XY")
    .polyline(
        (
            (x0, -reach),
            (x1, -reach),
            (x1, -cutback),
            (rx, -cutback),
            (rx, heel),
            (lx, heel),
            (lx, -cutback),
            (x0, -cutback),
        )
    )
    .close()
)
lever = shoulders.extrude(thickness)
result = lever
