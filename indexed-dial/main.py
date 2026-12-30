"""Indexed dial · Perilla con indicador · CERN-OHL-W-2.0

A rotary control standing on a mounting flange. The index is a cast ridge above the grip.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 26))
rise = float(PARAM(lambda: rise, 20))

r = diameter / 2
base_blank = (
    cq.Workplane("XY")
    .circle(r * 1.15)
    .extrude(rise * 0.23)
    .translate((0, 0, -(rise * 0.23) / 2))
)
base = base_blank.translate((0, 0, (rise * 0.23) * (0.5)))
taper_blank = (
    cq.Workplane("XY")
    .newObject([cq.Solid.makeCone(r, r * 0.82, rise * 0.82)])
    .translate((0, 0, -(rise * 0.82) / 2))
)
taper = taper_blank.translate((0, 0, (rise * 0.18) + ((rise * 0.82) * (0.5))))
grip = base.union(taper)
pointer_blank = (
    cq.Workplane("XY")
    .rect(diameter * 0.075, r * 0.87)
    .extrude(rise * 0.165)
    .translate((0, 0, -(rise * 0.165) / 2))
)
pointer = pointer_blank.translate(
    (0, r * 0.45, (rise * 0.935) + ((rise * 0.165) * (0.5)))
)
knob = grip.union(pointer)
result = knob
