# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires: clock_wheels
"""Star wheels that jump, the springs that hold them, and the fingers that move them.

A calendar, a moon disc or a jumping hour is a star wheel with one place for each day or hour. A
spring's round nose lies in the gap between two points and holds the wheel there. A finger pushes a
point aside; once the nose has passed the next point, the spring finishes the jump by itself.

Star points stand at angle 0 and every `360 / points` degrees. The same functions serve a ring with
its points turned inward: give it a `tip` smaller than its `root`.
"""

import math

import cadquery as cq


def star_points(points, tip, root):
    """The outline of a star wheel, or of the hole in a ring with points turned inward: a point at angle 0."""
    out = []
    for k in range(points):
        for radius, turn_ in ((tip, k), (root, k + 0.5)):
            a = 2.0 * math.pi * turn_ / points
            out.append((radius * math.cos(a), radius * math.sin(a)))
    return out


def star_flank(points, tip, root):
    """(half angle of the gap, length of its side), the angle in radians."""
    across, along = tip * math.sin(math.pi / points), abs(tip * math.cos(math.pi / points) - root)
    return math.atan2(across, along), math.hypot(across, along)


def nose_for(points, tip, root, share=0.55):
    """Diameter of the round nose that touches both sides of a gap at `share` of their length."""
    half, side = star_flank(points, tip, root)
    return 2.0 * share * side * math.tan(half)


def nose_place(points, tip, root, nose):
    """Distance from the star's axis to the middle of a nose lying in a gap."""
    half, _ = star_flank(points, tip, root)
    away = nose / 2.0 / math.sin(half)
    return root + away if tip > root else root - away


def nose_lift(points, tip, root, nose):
    """How far a point of the star pushes the nose while it passes under it."""
    rest = nose_place(points, tip, root, nose)
    return abs(tip + nose / 2.0 - rest) if tip > root else abs(rest - (tip - nose / 2.0))


def jumper(at, knee, foot, nose, blade, height, screw, z=0.0):
    """A spring in one piece: the nose, a stem out of the star's way, a thin blade and a foot for its screw."""
    body = disc(nose, height, z, *at).union(capsule(at, knee, 0.72 * nose, height, z))
    body = body.union(capsule(knee, foot, blade, height, z)).union(disc(2.4 * screw, height, z, *foot))
    return drill(body, screw, *foot)


def finger(bore, hub, reach, width, height, z=0.0):
    """A hub with one arm along +x whose round end stands `reach` from the axis."""
    body = disc(hub, height, z).union(capsule((0.0, 0.0), (reach - width / 2.0, 0.0), width, height, z))
    return drill(body, bore)


def finger_axis(points, tip, reach, bite=0.7, inward=False):
    """Distance from the star's axis to the finger's, for a finger that stands `reach` from its own.

    At rest a gap of the star lies on the line between the two axes. The finger comes in `bite` of a
    step before that line and leaves as far after it: it carries the point past the jumper's crest,
    and the spring finishes the jump. For a ring with its points inward the finger turns inside it."""
    half = bite * 2.0 * math.pi / points
    away = tip * math.sin(half)
    side = math.sqrt(max(reach * reach - away * away, (0.2 * reach) ** 2))
    return tip * math.cos(half) + (-side if inward else side)
