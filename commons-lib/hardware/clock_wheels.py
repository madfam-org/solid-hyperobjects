# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""commons-lib/hardware/clock_wheels.py — the bodies clock parts are made of.

A clock is mostly flat parts sawn from plate and round parts turned on a lathe. These helpers
make both, in the clock's own frame: the arbor along z, the plate in the xy plane.
"""

import math

import cadquery as cq


def flat(points, height, z=0.0):
    """A flat part: a closed outline given `height`, standing on `z`."""
    return cq.Workplane("XY").polyline(points).close().extrude(height).translate((0, 0, z))


def disc(diameter, height, z=0.0, x=0.0, y=0.0):
    """A plain disc or pin, its axis along z."""
    return cq.Workplane("XY").circle(diameter / 2.0).extrude(height).translate((x, y, z))


def tube(outer, inner, height, z=0.0):
    """A plain ring or pipe, its axis along z."""
    return cq.Workplane("XY").circle(outer / 2.0).circle(inner / 2.0).extrude(height).translate((0, 0, z))


def turned(outline):
    """A part turned on the lathe: a closed outline of (radius, z) points spun about z."""
    return cq.Workplane("XZ").polyline(outline).close().revolve(360.0, (0, 0, 0), (0, 1, 0))


def arbor(steps, z=0.0):
    """A stepped shaft from (diameter, length) steps, the first one standing on `z`."""
    outline = [(0.0, z)]
    for diameter, length in steps:
        if outline[-1] == (diameter / 2.0, z):      # as thick as the step below: carry on up
            outline.pop()
        else:
            outline.append((diameter / 2.0, z))
        z += length
        outline.append((diameter / 2.0, z))
    return turned(outline + [(0.0, z)])


def capsule(start, end, width, height, z=0.0):
    """A straight arm with round ends, `width` wide, between two points."""
    (x0, y0), (x1, y1) = start, end
    length = math.hypot(x1 - x0, y1 - y0)
    return (
        cq.Workplane("XY").slot2D(length + width, width).extrude(height)
        .rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(y1 - y0, x1 - x0)))
        .translate(((x0 + x1) / 2.0, (y0 + y1) / 2.0, z))
    )


def sector(inner, outer, start, stop, height, z=0.0):
    """A piece of a ring between two angles in degrees (less than a full turn apart)."""
    def at(radius, angle):
        a = math.radians(angle)
        return (radius * math.cos(a), radius * math.sin(a))
    middle = (start + stop) / 2.0
    return (
        cq.Workplane("XY").moveTo(*at(inner, start)).lineTo(*at(outer, start))
        .threePointArc(at(outer, middle), at(outer, stop)).lineTo(*at(inner, stop))
        .threePointArc(at(inner, middle), at(inner, start)).close().extrude(height).translate((0, 0, z))
    )


def crossings(hub, rim, spokes, width, height, z=0.0):
    """The openings between a wheel's spokes, as one shape to cut away.

    `hub` and `rim` are the radii the openings reach; every spoke keeps its `width` from the
    hub to the rim, or as much of it as leaves a third of the way round the hub open."""
    def at(radius, angle):
        return (radius * math.cos(angle), radius * math.sin(angle))
    step = 2.0 * math.pi / spokes
    width = min(width, 2.0 * hub * math.sin(step / 3.0))
    near, far = math.asin(width / 2.0 / hub), math.asin(width / 2.0 / rim)
    out = None
    for k in range(spokes):
        a, b = k * step, (k + 1) * step
        window = (
            cq.Workplane("XY").moveTo(*at(hub, a + near)).lineTo(*at(rim, a + far))
            .threePointArc(at(rim, (a + b) / 2.0), at(rim, b - far)).lineTo(*at(hub, b - near))
            .threePointArc(at(hub, (a + b) / 2.0), at(hub, a + near)).close()
            .extrude(height + 2.0).translate((0, 0, z - 1.0))
        )
        out = window if out is None else out.add(window)
    return out


def cut_all(body, tools):
    """Cut every solid of `tools` from `body`."""
    for tool in tools.vals():
        body = body.cut(cq.Workplane(obj=tool))
    return body


def drill(body, diameter, x=0.0, y=0.0):
    """A hole along z through everything."""
    return body.cut(disc(diameter, 4000.0, -2000.0, x, y))


def around(shape, count, start=0.0):
    """`count` copies of a shape round z, joined to one another."""
    out = None
    for k in range(count):
        one = shape.rotate((0, 0, 0), (0, 0, 1), start + 360.0 * k / count)
        out = one if out is None else out.union(one)
    return out
