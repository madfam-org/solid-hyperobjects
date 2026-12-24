# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""commons-lib/hardware/clock_springs.py — flat spiral springs, drawn with true arcs.

A flat spring is drawn as a chain of half circles whose centres all lie on the x axis, so that
each half circle meets the next with the same tangent and a strip of even width stays even all
the way. Its shape is a list of distances from the origin: where the middle of the strip
crosses the x axis, on +x, then -x, then +x again. An even list is an even spiral; one long
step at the end is the tail that runs out to a barrel's wall. Two faces a half turn, instead
of hundreds of flats.
"""

import cadquery as cq


def spiral_distances(inner, pitch, halves):
    """The crossings of an even spiral: `pitch` from one turn to the next, `halves` half turns."""
    return [inner + i * pitch / 2.0 for i in range(halves + 1)]


def spiral_end(distances):
    """(x, outward) of the middle of the strip where a coil ends; `outward` is +1 or -1 along x."""
    side = 1.0 if len(distances) % 2 else -1.0
    return side * distances[-1], side


def coil(distances, width, height, z=0.0):
    """A flat strip `width` thick, wound anticlockwise outward through its crossings."""
    def arcs(offset):
        out = []
        for i, (near, far) in enumerate(zip(distances, distances[1:])):
            side = 1.0 if i % 2 == 0 else -1.0
            start, end = side * (near + offset), -side * (far + offset)
            out.append(((start, 0.0), ((start + end) / 2.0, side * abs(start - end) / 2.0), (end, 0.0)))
        return out
    outer, inside = arcs(width / 2.0), arcs(-width / 2.0)
    path = cq.Workplane("XY").moveTo(*outer[0][0])
    for _, middle, end in outer:
        path = path.threePointArc(middle, end)
    path = path.lineTo(*inside[-1][2])
    for start, middle, _ in reversed(inside):
        path = path.threePointArc(middle, start)
    return path.close().extrude(height).translate((0, 0, z))
