# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""Cams computed from what a lever has to do.

The equation of time, a retrograde hand, a snail, a heart: each is a disc whose edge moves a lever's
finger. Say where the lever turns, how long it is, and its angle for every part of the disc's turn;
the edge follows from that, with room for the finger's own roundness.
"""

import math


def lever_tip(pivot, arm, degrees):
    """Where a lever's finger stands: `arm` from `pivot`, `degrees` anticlockwise from +x."""
    a = math.radians(degrees)
    return (pivot[0] + arm * math.cos(a), pivot[1] + arm * math.sin(a))


def cam_track(pivot, arm, law, samples, sense=1):
    """The path of the finger's middle on a disc that turns about the origin.

    `law(t)` is the lever's angle when the disc has made the part `t` (0 to 1) of its turn;
    `sense` 1 turns the disc clockwise."""
    out = []
    for i in range(samples):
        t = i / samples
        x, y = lever_tip(pivot, arm, law(t))
        a = 2.0 * math.pi * t * sense
        out.append((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)))
    return out


def cam_edge(track, nose, closed=True):
    """The edge that a round finger of diameter `nose` touches while its middle runs along `track`.

    Set `closed` false for a track that ends somewhere else than it began, as on a snail."""
    n, out = len(track), []
    area = sum(track[i - 1][0] * track[i][1] - track[i][0] * track[i - 1][1] for i in range(1, n))
    side = 1.0 if area > 0 else -1.0
    for i in range(n):
        ax, ay = track[i - 1] if closed or i else track[0]
        bx, by = track[(i + 1) % n] if closed or i < n - 1 else track[i]
        dx, dy = bx - ax, by - ay
        far = math.hypot(dx, dy)
        out.append((track[i][0] - side * dy / far * nose / 2.0, track[i][1] + side * dx / far * nose / 2.0))
    return out


def stepped(radii, start=0.0, drop=0.0):
    """A disc whose edge has one radius for each equal part of the turn, clockwise from `start` degrees.

    `drop` (degrees) slants the way from one step to the next, so that a finger can climb it."""
    count, out = len(radii), []
    wide = 360.0 / count
    for k, radius in enumerate(radii):
        a, b = start - k * wide, start - (k + 1) * wide + (drop if radii[(k + 1) % count] != radius else 0.0)
        n = max(2, int(abs(b - a) / 4.0) + 1)
        for i in range(n):
            c = math.radians(a + (b - a) * i / (n - 1))
            out.append((radius * math.cos(c), radius * math.sin(c)))
    return out
