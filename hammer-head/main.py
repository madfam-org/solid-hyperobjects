"""Hammer and shank · Macillo y mango · CERN-OHL-W-2.0

An upright felt head on a narrow wooden shank. At rest, the crown is below the strings.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


reach = float(PARAM(lambda: reach, 54))
width = float(PARAM(lambda: width, 10.8))
depth = float(PARAM(lambda: depth, 5))
head = float(PARAM(lambda: head, 11))

neck = reach - head / 2
post_blank = (
    cq.Workplane("XY")
    .rect(width * 0.41, depth * 0.64)
    .extrude(neck)
    .translate((0, 0, -(neck) / 2))
)
post = post_blank.translate((0, 0, (neck) * (0.5)))
felt_roll_blank = (
    cq.Workplane("XY").circle(head / 2).extrude(width).translate((0, 0, -(width) / 2))
)
felt_roll = felt_roll_blank.translate((0, 0, (-width / 2) + ((width) * (0.5))))
felt = felt_roll.rotate((0, 0, 0), (0, 1, 0), 90)
pad = felt.translate((0, 0, neck))
hammer = pad.union(post)
result = hammer
