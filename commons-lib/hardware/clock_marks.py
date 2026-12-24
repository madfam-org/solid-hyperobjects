# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires:
"""commons-lib/hardware/clock_marks.py — figures and marks round a dial.

Angles here are a clock's: degrees CLOCKWISE from the top (+y), as seen from +z.
"""

import math

import cadquery as cq

DIAL_FONT = "Liberation Sans"


def dial_point(radius, clock):
    """The point `radius` from the centre at a clock angle."""
    a = math.radians(90.0 - clock)
    return (radius * math.cos(a), radius * math.sin(a))


def dial_marks(count, inner, outer, width, height, z=0.0, every=1, skip=0):
    """Straight marks at `count` even places, one in `every`, as one compound to cut or to join.

    `skip` leaves out one mark in that many (0 leaves out none)."""
    out = None
    for k in range(0, count, every):
        if skip and k % skip == 0:
            continue
        clock = 360.0 * k / count
        x, y = dial_point((inner + outer) / 2.0, clock)
        mark = (cq.Workplane("XY").rect(width, outer - inner).extrude(height)
                .rotate((0, 0, 0), (0, 0, 1), -clock).translate((x, y, z)))
        out = mark if out is None else out.add(mark)
    return out


def dial_figures(figures, radius, size, height, z=0.0, step=None, start=0.0, upright=True):
    """Text at even places round a circle, as one compound to cut or to join.

    `figures` are the strings in clockwise order from `start`. Upright figures read level; the
    others lean with the dial."""
    step = 360.0 / len(figures) if step is None else step
    out = None
    for k, figure in enumerate(figures):
        if not figure:
            continue
        clock = start + step * k
        x, y = dial_point(radius, clock)
        text = cq.Workplane("XY").text(figure, size, height, font=DIAL_FONT, kind="bold", combine=False)
        if not upright:
            text = text.rotate((0, 0, 0), (0, 0, 1), -clock)
        text = text.translate((x, y, z))
        out = text if out is None else out.add(text)
    return out
