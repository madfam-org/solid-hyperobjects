"""Pan flute pipe · Tubo de flauta de Pan · CERN-OHL-W-2.0

The rim lies in z = 0. The vertical faces meet on a tangent to the curved row. Each face is inclined by 1.35 degrees from the tangent normal.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 14))
wall = float(PARAM(lambda: wall, 2.1))
length = float(PARAM(lambda: length, 174))

b = bore / 2
outer = b + wall
seat = outer - wall * 0.28
ring = (
    cq.Workplane("XZ")
    .polyline(
        (
            (b, -length),
            (outer, -length),
            (outer, -wall * 0.52),
            (outer - wall * 0.46, 0),
            (b, 0),
        )
    )
    .close()
)
cane = ring.revolve(360, (0, 0), (0, 1))
limits = (
    cq.Workplane("XY")
    .polyline(
        (
            (-(seat + outer * 2 * 0.02355976483361) / 0.999722430218001, -outer * 2),
            ((seat + outer * 2 * 0.02355976483361) / 0.999722430218001, -outer * 2),
            ((seat - outer * 2 * 0.02355976483361) / 0.999722430218001, outer * 2),
            (-(seat - outer * 2 * 0.02355976483361) / 0.999722430218001, outer * 2),
        )
    )
    .close()
)
slab_blank = limits.extrude(length + 2)
slab = slab_blank.translate((0, 0, -length - 1))
pipe = cane.intersect(slab)
result = pipe
