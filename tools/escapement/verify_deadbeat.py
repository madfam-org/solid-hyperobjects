#!/usr/bin/env python3
"""Turn the dead-beat wheel and anchor together and measure whether they ever overlap.

Builds `escape-wheel` and `escapement-pallets` from their own `main.py`, takes the plan outline
of each solid, and moves both through one whole period by the contact law of the escapement:

* while a tooth rests on a locking face, the anchor turns and the wheel stands still;
* while a tooth is on an impulse face, the wheel's angle is the one that keeps its tip on it;
* when the tooth leaves, the wheel falls free by the drop and the next tooth lands.

At every step the overlap must be zero (below AREA_TOL) and the two must be in contact (gap below
GAP_TOL), the wheel must never turn back, and it must advance exactly one tooth in a period. Then
the same measurement is made with deliberate faults, and each of them must be caught: a check
that cannot fail proves nothing.

    python3 tools/escapement/verify_deadbeat.py                 # every case
    python3 tools/escapement/verify_deadbeat.py default small   # some of them

A check of shape only: not of friction, wear, or how well a clock keeps time. Needs cadquery and
shapely.
"""
from __future__ import annotations

import math
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AREA_TOL = 1e-2  # mm2: arcs are measured as 60-point polylines
GAP_TOL = 1e-2   # mm
SWING = 3.0      # degrees each side of the middle
STEPS = 181

CASES = {
    "default": {},
    "n24": dict(teeth=24, span=5, impulse=3.0, lock=1.0, drop=2.0),
    "n40": dict(teeth=40, span=9, tooth_base=4.0),
    "n60": dict(teeth=60, span=13, lock=0.5, drop=1.0, tooth_height=6.0, tooth_base=3.0),
    "small": dict(outer_dia=40.0, tooth_height=4.0, undercut=0.8, tooth_base=2.4, tip_width=0.3,
                  rim_width=3.0, hub_dia=9.0, arm_width=3.5, bore=2.0, spoke_width=2.5),
}
DEFAULTS = dict(teeth=30, outer_dia=80.0, span=7, impulse=2.0, lock=0.75, drop=1.5)


def outline(slug, params):
    """The plan outline of a cartridge's solid, as a shapely polygon."""
    from shapely.geometry import LineString
    from shapely.ops import polygonize, unary_union

    def ring(wire):
        lines = []
        for edge in wire.Edges():
            n = 2 if edge.geomType() == "LINE" else 60
            pts = (edge.positionAt(i / (n - 1)) for i in range(n))
            lines.append(LineString([(round(p.x, 6), round(p.y, 6)) for p in pts]))
        return max(polygonize(unary_union(lines)), key=lambda q: q.area)

    solid = runpy.run_path(str(ROOT / slug / "main.py"), init_globals=dict(params))["result"]
    if not solid.val().isValid() or len(solid.solids().vals()) != 1:
        raise SystemExit(f"{slug} {params}: not one valid solid")
    parts = []
    for face in solid.faces("<Z").vals():
        shape = ring(face.outerWire())
        for hole in face.innerWires():
            shape = shape.difference(ring(hole))
        parts.append(shape)
    return unary_union(parts)


class Law:
    """The motion: anchor angle in, wheel angle out. Angles in degrees; the wheel's is clockwise."""

    def __init__(self, p):
        self.R = R = p["outer_dia"] / 2.0
        self.pitch = 360.0 / p["teeth"]
        half = math.radians((p["span"] + 0.5) * self.pitch / 2.0)
        self.D = D = R / math.cos(half)
        mean, width = R * math.tan(half), R * math.radians(self.pitch / 2.0 - p["drop"])
        self.g = p["impulse"]
        self.a = (p["impulse"] - p["lock"]) / 2.0
        far, near = mean + width / 2.0, mean - width / 2.0

        def about_wheel(r):
            return math.degrees(math.acos((R * R + D * D - r * r) / (2.0 * R * D)))

        def tip(r, side):
            b = math.radians(about_wheel(r))
            return (side * R * math.sin(b), R * math.cos(b))

        self.w_in_lock, self.w_in_let = -about_wheel(far), -about_wheel(near)
        self.w_out_lock, self.w_out_let = about_wheel(near), about_wheel(far)
        # The corners of the impulse faces, in the anchor's own frame.
        a, g = self.a, self.g
        self.face = {
            -1: (self.turn(tip(far, -1), -a), self.turn(tip(near, -1), g - a)),
            1: (self.turn(tip(near, 1), a), self.turn(tip(far, 1), a - g)),
        }
        self.k = math.floor((self.w_out_lock - self.w_in_let) / self.pitch)
        self.held = self.w_out_lock - self.k * self.pitch  # wheel angle while the exit pallet holds

    def turn(self, point, degrees):
        """Rotate a point about the pallet arbor."""
        t = math.radians(degrees)
        x, y = point[0], point[1] - self.D
        return (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t) + self.D)

    def on_face(self, side, anchor):
        """The wheel angle that keeps a tooth's tip on a pallet's impulse face."""
        p, q = (self.turn(c, anchor) for c in self.face[side])
        dx, dy = q[0] - p[0], q[1] - p[1]
        a, b, c = dx * dx + dy * dy, 2 * (p[0] * dx + p[1] * dy), p[0] ** 2 + p[1] ** 2 - self.R ** 2
        root = math.sqrt(b * b - 4 * a * c)
        for u in ((-b + root) / (2 * a), (-b - root) / (2 * a)):
            if -1e-6 <= u <= 1 + 1e-6:
                return math.degrees(math.atan2(p[0] + u * dx, p[1] + u * dy))
        raise SystemExit(f"no contact on pallet {side} at {anchor:.3f} degrees")

    def period(self):
        """(anchor angle, wheel angle) through one whole period."""
        for i in range(STEPS):
            phase = 2 * math.pi * i / (STEPS - 1)
            anchor = SWING * math.cos(phase)
            if phase <= math.pi:
                if anchor > self.a:
                    wheel = self.w_in_lock
                elif anchor > self.a - self.g:
                    wheel = self.on_face(-1, anchor)
                else:
                    wheel = self.held
            elif anchor < -self.a:
                wheel = self.held
            elif anchor < self.g - self.a:
                wheel = self.on_face(1, anchor) - self.k * self.pitch
            else:
                wheel = self.w_in_lock + self.pitch
            yield anchor, wheel


def check(name):
    from shapely import affinity

    p = {**DEFAULTS, **CASES[name]}
    law = Law(p)
    wheel = outline("escape-wheel", CASES[name])
    anchor = affinity.translate(outline("escapement-pallets", CASES[name]), 0, law.D)
    motion = list(law.period())

    def worst(wheel_fault=0.0, anchor_fault=0.0):
        area = gap = 0.0
        for theta, turned in motion:
            w = affinity.rotate(wheel, 90 - turned - wheel_fault, origin=(0, 0))
            a = affinity.rotate(anchor, theta + anchor_fault, origin=(0, law.D))
            area = max(area, w.intersection(a).area)
            gap = max(gap, w.distance(a))
        return area, gap

    area, gap = worst()
    angles = [w for _, w in motion]
    ok = (
        area <= AREA_TOL and gap <= GAP_TOL
        and all(b >= a - 1e-6 for a, b in zip(angles, angles[1:]))
        and abs(angles[-1] - angles[0] - law.pitch) < 1e-6
    )
    caught = worst(wheel_fault=1.0)[0] > AREA_TOL and worst(anchor_fault=1.0)[0] > AREA_TOL
    print(f"{'ok  ' if ok and caught else 'FAIL'} {name}: overlap {area:.5f} mm2, gap {gap:.5f} mm, "
          f"faults {'caught' if caught else 'NOT caught'}")
    return ok and caught


if __name__ == "__main__":
    names = sys.argv[1:] or list(CASES)
    results = [check(n) for n in names]
    sys.exit(0 if all(results) else 1)
