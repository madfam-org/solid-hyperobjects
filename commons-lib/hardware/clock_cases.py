# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires: clock_bars
"""commons-lib/hardware/clock_cases.py — what cases are made of: screw threads, coil springs, boards and mouldings.

A thread is a ridge set on a wall. The two halves of a joint are two such ridges, half a turn's
advance apart: cutting a groove along a helix fails too often to trust.
"""

import cadquery as cq


def screw_ridge(radius, depth, pitch, z, turns, slack, outward=True):
    """A thread standing `depth` out of a round wall of `radius`, its first turn centred at height `z`.

    For the mating half give a wall `depth + slack` away, `outward` the other way, and `z` half a
    pitch higher or lower. The ridge is sunk half its depth into the wall, so unite the two."""
    count = max(4, int(16 * turns))
    middle = radius + (0.25 if outward else -0.25) * depth
    high = 0.5 * (pitch - slack)
    return bent_bar([bar_corners(middle, 360.0 * turns * k / count, z + pitch * turns * k / count, 1.5 * depth, high) for k in range(count + 1)])


def wire_coil(radius, wire, pitch, turns, z=0.0):
    """An open coil spring of square wire; `radius` runs to the middle of the wire and `z` is its underside."""
    count = max(6, int(16 * turns))
    return bent_bar([bar_corners(radius, 360.0 * turns * k / count, z + wire / 2.0 + pitch * turns * k / count, wire, wire) for k in range(count + 1)])


def slab(x, y, z):
    """A board given by its three spans, each (from, to)."""
    return cq.Workplane("XY").box(x[1] - x[0], y[1] - y[0], z[1] - z[0], centered=False).translate((x[0], y[0], z[0]))


def rounded(half_x, half_y, corner, z):
    """An upright block round the origin with rounded corners, between the two heights in `z`."""
    return cq.Workplane("XY").rect(2.0 * half_x, 2.0 * half_y).extrude(z[1] - z[0]).edges("|Z").fillet(corner).translate((0, 0, z[0]))


def moulding(half_x, half_y, profile, flat_back=False):
    """A solid block with a moulding round it, mitred at the corners: `profile` is [(outward, height)], from below up.

    With `flat_back` the side toward +y stays plain at `half_y`, to stand against a wall."""
    def course(out, z):
        back = half_y if flat_back else half_y + out
        return cq.Wire.makePolygon([cq.Vector(x, y, z) for x, y in ((-half_x - out, -half_y - out), (half_x + out, -half_y - out), (half_x + out, back), (-half_x - out, back))], close=True)
    body = None
    for (a, low), (b, high) in zip(profile, profile[1:]):
        if high - low < 1e-6:
            continue
        step = cq.Workplane(obj=cq.Solid.makeLoft([course(a, low), course(b, high)], True))
        body = step if body is None else body.union(step)
    return body


def hinge_low(x, y, radius, z):
    """The fixed half of a lift-off hinge: a knuckle with a pin standing on it. It takes 4.4 radii of height."""
    return cq.Workplane("XY").circle(radius).extrude(2.4 * radius).union(cq.Workplane("XY").circle(0.5 * radius).extrude(4.4 * radius)).translate((x, y, z))


def hinge_seat(x, y, radius, z, play):
    """The room to cut out of the wall behind a hinge, so that the moving half turns and lifts off freely."""
    return cq.Workplane("XY").circle(radius + play).extrude(4.8 * radius).translate((x, y, z + 2.4 * radius))


def hinge_high(x, y, radius, z, play):
    """The moving half, drawn over a `hinge_low` that stands at the same place."""
    body = cq.Workplane("XY").circle(radius).extrude(2.4 * radius).cut(cq.Workplane("XY").circle(0.5 * radius + play).extrude(5.0 * radius, both=True))
    return body.translate((x, y, z + 2.4 * radius + play))
