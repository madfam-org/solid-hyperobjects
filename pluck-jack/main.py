"""Plucking jack · Martinete de clave · CERN-OHL-W-2.0

A rectangular jack carrying a thin wedge-shaped, sprung tongue.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


reach = float(PARAM(lambda: reach, 46))
depth = float(PARAM(lambda: depth, 3))
width = float(PARAM(lambda: width, 8))
height = float(PARAM(lambda: height, 1))

stem_blank = (
    cq.Workplane("XY")
    .rect(width / 2, depth)
    .extrude(reach - height / 2)
    .translate((0, 0, -(reach - height / 2) / 2))
)
stem = stem_blank.translate((-width / 4, 0, (reach - height / 2) * (0.5)))
wedge = (
    cq.Workplane("XZ")
    .polyline(
        (
            (-width / 2, reach - height),
            (width / 2, reach - height * 0.37),
            (width / 2, reach),
            (-width / 2, reach),
        )
    )
    .close()
)
quill_blank = wedge.extrude(depth * 0.52)
quill = quill_blank.translate((0, depth * 0.26, 0))
jack = stem.union(quill)
result = jack
