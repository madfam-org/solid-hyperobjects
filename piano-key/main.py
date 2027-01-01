"""Piano key · Tecla de piano · CERN-OHL-W-2.0

A stepped lever relieved under the forward edge of the balance rail. Positive x is toward the treble, positive y away from the player. The pivot lies on the underside at the origin.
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
dip = float(PARAM(lambda: dip, 9.5))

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
# Local YZ section. The rear face of this cut passes through the pivot.
# Its slope clears the full dip at 86% of reach, including the shortest
# lever. The ramp extends beyond a 25 mm rail and returns in 3 mm.
relief = 13 * 1.1 * dip / (0.86 * reach)
ramp = (
    cq.Workplane("YZ")
    .polyline(((-19, -relief), (-13, relief), (13, -relief)))
    .close()
)
notch = ramp.extrude(face_width + 2)
tool = notch.translate((x0 - 1, 0, 0))
rocker = lever.cut(tool)
result = rocker
