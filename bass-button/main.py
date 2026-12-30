"""Accordion bass button · Botón de bajo de acordeón · CERN-OHL-W-2.0

Single bass plunger with a broad cap and narrower stem.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 12))
rise = float(PARAM(lambda: rise, 13))

stem_blank = (
    cq.Workplane("XY")
    .circle(diameter * 0.24)
    .extrude(rise * 0.75)
    .translate((0, 0, -(rise * 0.75) / 2))
)
stem = stem_blank.translate((0, 0, (rise * 0.75) * (0.5)))
cap_blank = (
    cq.Workplane("XY")
    .circle(diameter * 0.5)
    .extrude(rise * 0.45)
    .translate((0, 0, -(rise * 0.45) / 2))
)
cap = cap_blank.translate((0, 0, (rise * 0.55) + ((rise * 0.45) * (0.5))))
button = cap.union(stem)
result = button
