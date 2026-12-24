# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""commons-lib/hardware/clock_bars.py — bars bent in space: a coil spring, a groove round a cone, a gong.

Four curves, four ruled faces and two ends. A swept wire gives a worse mesh and often fails on a cone; a bar made from its own edges does neither.
"""

import math

import cadquery as cq


def bar_corners(radius, degrees, z, wide, high):
    """The four corners of a bar `wide` across and `high` along z, where it crosses the half plane at `degrees`."""
    a = math.radians(degrees)
    near, far = radius - wide / 2.0, radius + wide / 2.0
    return [
        (r * math.cos(a), r * math.sin(a), z + up)
        for r, up in ((near, -high / 2.0), (far, -high / 2.0), (far, high / 2.0), (near, high / 2.0))
    ]


def bent_bar(stations):
    """A bar through `stations`, each the four corners of its section, in the same order round the section."""
    along = [float(k) / (len(stations) - 1) for k in range(len(stations))]
    edges = [cq.Edge.makeSpline([cq.Vector(*s[k]) for s in stations], parameters=along) for k in range(4)]
    faces = [cq.Face.makeRuledSurface(edges[k], edges[(k + 1) % 4]) for k in range(4)]
    for s in (stations[0], stations[-1]):
        faces.append(cq.Face.makeFromWires(cq.Wire.makePolygon([cq.Vector(*p) for p in s], close=True)))
    return cq.Workplane(obj=cq.Solid.makeSolid(cq.Shell.makeShell(faces)))
