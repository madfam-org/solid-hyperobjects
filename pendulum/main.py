"""
Pendulum — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A rod with a bob, hung from an arbor: the part of a clock that keeps the beat. Its rate is set
by its length, so the length is measured where it matters, from the arbor to the bob's centre.

Model frame: millimetres, the origin on the arbor's axis at the middle of the thickness, +z
toward the viewer. The pendulum hangs along -y, at rest.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


length = float(PARAM(lambda: length, 248.5))
rod_width = float(PARAM(lambda: rod_width, 6.0))
rod_thickness = float(PARAM(lambda: rod_thickness, 3.0))
bob_dia = float(PARAM(lambda: bob_dia, 50.0))
bob_thickness = float(PARAM(lambda: bob_thickness, 12.0))
bob_chamfer = float(PARAM(lambda: bob_chamfer, 3.0))
eye_dia = float(PARAM(lambda: eye_dia, 14.0))
bore = float(PARAM(lambda: bore, 3.0))

bob = (
    cq.Workplane("XY")
    .cylinder(bob_thickness, bob_dia / 2.0)
    .edges("%CIRCLE")
    .chamfer(bob_chamfer)
    .translate((0, -length, 0))
)
rod = cq.Workplane("XY").box(rod_width, length, rod_thickness).translate((0, -length / 2.0, 0))
eye = cq.Workplane("XY").cylinder(rod_thickness, eye_dia / 2.0)
hole = cq.Workplane("XY").cylinder(rod_thickness * 4.0, bore / 2.0)
result = rod.union(bob).union(eye).cut(hole)
