# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires: clock_wheels
"""commons-lib/hardware/clock_drives.py — teeth on the end of a shaft, and knurled edges.

Everything stands on the xy plane round the z axis: `z` is where the teeth begin, and they point
toward +z. Turn or mirror the result to face another way.
"""

import math

import cadquery as cq


def face_saw(count, inner, outer, height, z=0.0, play=0.0, direction=1, sink=0.3):
    """Slanted teeth on a face, as between a winding pinion and a sliding pinion.

    `height` is a tooth's at the outer radius; it falls toward the axis in proportion, so every
    face is flat and two such rings close on each other over their whole width. Turned the way
    of `direction` (1: anticlockwise seen from +z) the steep faces push."""
    step = 2.0 * math.pi / count
    def ring(radius):
        wide, tall = radius * math.tan(step / 2.0) * 2.0, height * radius / outer
        a, b = -direction * (wide / 2.0 - play / 2.0), direction * (wide / 2.0 - play / 2.0)
        return [(a, z - sink), (b, z - sink), (b, z + tall), (b - 0.06 * (b - a), z + tall), (a, z)]
    out = None
    for k in range(count):
        tooth = (cq.Workplane("YZ").workplane(offset=inner).polyline(ring(inner)).close()
                 .workplane(offset=outer - inner).polyline(ring(outer)).close().loft(ruled=True))
        tooth = tooth.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / count)
        out = tooth if out is None else out.union(tooth)
    return out


def crown_teeth(count, inner, outer, height, width, z=0.0, sink=0.3):
    """Upright teeth on a face, `width` thick, narrowing toward their tips."""
    middle = (inner + outer) / 2.0
    profile = [(-width / 2.0, z - sink), (width / 2.0, z - sink), (width / 2.0, z + 0.45 * height), (0.22 * width, z + height), (-0.22 * width, z + height), (-width / 2.0, z + 0.45 * height)]
    blade = cq.Workplane("YZ").polyline(profile).close().extrude(outer - inner).translate((inner, 0, 0))
    ring = tube(2.0 * outer, 2.0 * inner, height + 2.0 * sink + 1.0, z - 1.0)
    return around(blade, count).intersect(ring) if middle > 0 else blade


def knurled(diameter, height, grooves, depth, z=0.0):
    """A disc with `grooves` round notches down its edge, for the fingers."""
    body = disc(diameter, height, z)
    size = 0.62 * math.pi * diameter / grooves
    for k in range(grooves):
        a = 2.0 * math.pi * k / grooves
        r = diameter / 2.0 + size / 2.0 - depth
        body = body.cut(disc(size, height + 2.0, z - 1.0, r * math.cos(a), r * math.sin(a)))
    return body
