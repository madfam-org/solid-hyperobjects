#!/usr/bin/env python3
"""Turn the lever escapement's wheel, lever and roller together and measure whether they ever overlap.

Builds the three modes of `lever-escapement` from its own `main.py`, cuts each solid at the heights
where parts can meet, and moves the three through one whole period of the balance by the contact
laws of the escapement:

* while the balance swings free, the lever rests on its stop and holds a tooth on a locking face;
* the impulse pin comes back, meets the far wall of the slot and turns the lever until the tooth
  slips off the locking face; the lean of that face (the draw) turns the wheel back a little;
* the tooth pushes the lever, wherever its sloping end and the pallet's short face first meet. The
  lever runs ahead of the pin by the clearance and pushes it with the other wall;
* the tooth leaves as the lever reaches its other stop, the wheel falls free and the next tooth
  lands on the other pallet.

At every step nothing may overlap (below AREA_TOL). Wheel and lever must be in contact (gap below
GAP_TOL); lever and roller must be in contact while one drives the other, and apart while the
balance is free. The wheel must turn back only while the pin unlocks it, and must advance exactly
one tooth in a period. With the numbers the manifest gives by default, each push must go in the
order the README tells: the tooth's corner on the pallet, then the pallet's edge on the tooth. Then
the same measurement is made with deliberate faults, and each of them must be caught: a check that
cannot fail proves nothing.

    python3 tools/escapement/verify_lever.py                 # every named case
    python3 tools/escapement/verify_lever.py default watch   # some of them
    python3 tools/escapement/verify_lever.py --random 12     # and 12 parameter sets drawn at random

The manifest's constraints promise that any set they accept works. `--random` tests that promise:
it draws parameters over the whole range of the sliders, keeps the sets the manifest accepts, and
checks them the same way. The seed is fixed, so a failure can be repeated.

A check of shape only: not of friction, wear, or how well a watch keeps time. `Law` needs Python
only; the check needs cadquery and shapely.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = "lever-escapement"
PARTS = ("wheel", "lever", "roller")
AREA_TOL = 1e-2  # mm2: arcs are measured as 60-point polylines
GAP_TOL = 1e-2   # mm
SWING = 50.0     # degrees of the balance each side of the middle
STEPS = 241
SPAN = 2         # whole teeth between the pallets: they embrace two and a half

CASES = {
    "default": {},
    "watch": dict(outer_dia=50, tooth_height=7, rim_width=2.5, hub_dia=5, bore=2, arm_width=4,
                  stone_length=10, fork_length=36, pin_dia=2.6, play=0.3),
    "carriage": dict(outer_dia=120, tooth_height=16, stone_length=21, arm_width=9, hub_dia=13, bore=5,
                     fork_length=84, pin_dia=6),
    "low-lift": dict(balance_lift=44),
    "n18": dict(teeth=18, tooth_width=3.5, hub_dia=5, arm_width=4, bore=1.6),
}
MANIFEST = json.loads((ROOT / SLUG / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
# The constraint dialect is arithmetic, comparisons, && and ||: Python's, but for those two.
RULES = [
    compile(c["expression"].replace("&&", " and ").replace("||", " or "), c["message"]["en"], "eval")
    for c in MANIFEST["constraints"]
]


def refused(p):
    """The message of the first rule that refuses a parameter set, or None."""
    return next((r.co_filename for r in RULES if not eval(r, {"__builtins__": {}}, p)), None)


def draw(rnd):
    """A random parameter set that the manifest accepts."""
    while True:
        p = {}
        for s in MANIFEST["parameters"]:
            value = round(s["min"] + s["step"] * rnd.randint(0, round((s["max"] - s["min"]) / s["step"])), 4)
            p[s["id"]] = value if s.get("unit") else int(value)
        if refused(p) is None:
            return p


def turn(point, degrees):
    """A point turned anticlockwise about the origin."""
    t = math.radians(degrees)
    return (point[0] * math.cos(t) - point[1] * math.sin(t), point[0] * math.sin(t) + point[1] * math.cos(t))


def polar(radius, degrees):
    return turn((radius, 0.0), degrees)


def root(function, low, high):
    """Where a rising function passes zero."""
    if not function(low) < 0.0 < function(high):
        raise SystemExit("the motion does not reach this moment")
    for _ in range(80):
        middle = (low + high) / 2.0
        low, high = (middle, high) if function(middle) < 0.0 else (low, middle)
    return (low + high) / 2.0


class Law:
    """The motion: angle of the balance in, angles of the lever and the wheel out.

    Millimetres and degrees, seen from +z with the wheel's axis at the origin. The balance's and the
    lever's angles are anticlockwise and zero in the middle of their swings. The wheel's is clockwise,
    from +y to the locking corner of a tooth."""

    def __init__(self, p, swing=SWING):
        self.p, self.swing = p, swing
        self.pitch = 360.0 / p["teeth"]
        self.R = R = p["outer_dia"] / 2.0
        self.stop = p["swing"] / 2.0
        half = 2.5 * 180.0 / p["teeth"]
        self.D = D = R / math.cos(math.radians(half))
        self.heel = heel = R + R * math.tan(math.radians(half)) * math.radians(p["tooth_lift"])
        stone = 180.0 / p["teeth"] - p["tooth_width"] - p["drop"]
        self.tooth_end = polar(heel, p["tooth_width"])  # the sloping end of a tooth, from (R, 0) to here

        def on_lever(radius, angle, lift):
            x, y = polar(radius, 90.0 + angle)
            return turn((x, y - D), lift)

        # Each pallet in the lever's own frame: its locking corner, its let-off corner, and the way
        # its locking face runs. Side 1 is the entry pallet, on -x; side -1 the exit pallet.
        self.pallet = {}
        for side in (1, -1):
            corner = on_lever(R, side * half, side * (p["lock"] - self.stop))
            leave = on_lever(heel, side * half - stone, side * self.stop)
            away = math.degrees(math.atan2(corner[1], corner[0])) - side * 90.0 - p["draw"]
            self.pallet[side] = (corner, leave, polar(1.0, away))

        # The fork and the roller.
        a, b = math.radians(self.stop), math.radians(p["balance_lift"] / 2.0)
        self.reach = p["fork_length"] * math.sin(a) / math.sin(b)  # staff to impulse pin
        self.S = p["fork_length"] * math.cos(a) + self.reach * math.cos(b)  # lever's arbor to staff
        self.r = p["pin_dia"] / 2.0
        self.flat = 0.15 * p["pin_dia"]  # the pin is flat this far from its middle, away from the staff
        self.wall = self.r + p["play"]  # the slot, each side of the lever's middle

        # The balance's angle at which each stage of the first beat begins.
        edge = p["balance_lift"] / 2.0
        self.meets = root(lambda x: -self.held(x, 1)[0] + self.stop, -edge, edge)
        self.lets = root(lambda x: -self.held(x, 1)[0] + self.stop - p["lock"], -edge, edge)
        self.lands = root(lambda x: -self.held(x, -1)[0] - self.stop, -edge, edge)
        if not self.swing > edge:
            raise SystemExit(f"a swing of {swing} degrees leaves the pin in the fork")

    def held(self, balance, wall):
        """(lever's angle, where they touch) while the pin touches a wall of the slot: 1 for the one on +x."""
        out = turn((0.0, -1.0), balance)
        x, y = self.reach * out[0], self.S + self.reach * out[1]  # the pin's middle, from the lever's arbor
        far, toward = math.hypot(x, y), math.degrees(math.atan2(x, y))
        chord = math.sqrt(self.r ** 2 - self.flat ** 2)
        lever = -toward
        for _ in range(12):
            normal = turn((float(wall), 0.0), lever)
            along = normal[0] * out[0] + normal[1] * out[1]
            if along * self.r <= self.flat:  # its round side
                touch = (self.r * normal[0], self.r * normal[1])
            else:  # the edge of its flat
                side = math.copysign(1.0, normal[1] * out[0] - normal[0] * out[1])
                touch = (self.flat * out[0] - side * chord * out[1], self.flat * out[1] + side * chord * out[0])
            free = self.wall - (touch[0] * normal[0] + touch[1] * normal[1])
            lever = -(toward - wall * math.degrees(math.asin(free / far)))
        return lever, (x + touch[0], y + touch[1] + self.D)

    def pallets_at(self, side, lever):
        corner, leave, face = self.pallet[side]
        (x, y), (u, v) = turn(corner, lever), turn(leave, lever)
        return (x, y + self.D), (u, v + self.D), turn(face, lever)

    def crossing(self, start, step, radius):
        """How far along a line from `start`, in steps, it is `radius` from the wheel's axis: the nearest place."""
        a = step[0] ** 2 + step[1] ** 2
        b = 2.0 * (start[0] * step[0] + start[1] * step[1])
        c = start[0] ** 2 + start[1] ** 2 - radius ** 2
        under = b * b - 4.0 * a * c
        if under < 0.0:
            return []
        return sorted(((-b - math.sqrt(under)) / (2.0 * a), (-b + math.sqrt(under)) / (2.0 * a)), key=abs)

    def rests(self, side, lever):
        """(wheel's angle, contact) with a tooth's corner on a locking face."""
        corner, _, face = self.pallets_at(side, lever)
        for u in self.crossing(corner, face, self.R)[:1]:
            if u > -1e-6:
                at = (corner[0] + u * face[0], corner[1] + u * face[1])
                return math.degrees(math.atan2(at[0], at[1])), at
        raise SystemExit(f"no tooth rests on pallet {side} at {lever:.3f} degrees")

    def pushes(self, side, lever):
        """(wheel's angle, contact, which end touches) with the end of a tooth against a pallet's short face.

        Two straight edges first meet at an end of one of them. Each of the four ends is put on the
        other edge, and the wheel, which is always pushed on, stops at the first."""
        corner, leave, _ = self.pallets_at(side, lever)
        meets = []
        # An end of the tooth on the pallet: its locking corner, or its heel.
        step = (leave[0] - corner[0], leave[1] - corner[1])
        for end, radius, behind in (("tooth's corner", self.R, 0.0), ("tooth's heel", self.heel, self.p["tooth_width"])):
            for u in self.crossing(corner, step, radius):
                if -1e-6 <= u <= 1.0 + 1e-6:
                    at = (corner[0] + u * step[0], corner[1] + u * step[1])
                    meets.append((math.degrees(math.atan2(at[0], at[1])) + behind, at, end))
        # An end of the pallet on the tooth. The tooth's edge runs from (R, 0) in the wheel's frame.
        step = (self.tooth_end[0] - self.R, self.tooth_end[1])
        for end, at in (("pallet's corner", corner), ("pallet's edge", leave)):
            for v in self.crossing((self.R, 0.0), step, math.hypot(*at)):
                if -1e-6 <= v <= 1.0 + 1e-6:
                    behind = math.degrees(math.atan2(v * step[1], self.R + v * step[0]))
                    meets.append((math.degrees(math.atan2(at[0], at[1])) + behind, at, end))
        if not meets:
            raise SystemExit(f"no tooth reaches pallet {side} at {lever:.3f} degrees")
        return min(meets)

    def beat(self, balance):
        """(stage, lever, wheel, contacts) in the beat that leaves the entry pallet, balance rising."""
        if balance < self.meets:
            wheel, at = self.rests(1, self.stop)
            return "rest", self.stop, wheel, [at]
        if balance < self.lets:
            lever, pin = self.held(balance, 1)
            wheel, at = self.rests(1, lever)
            return "unlock", lever, wheel, [at, pin]
        if balance < self.lands:
            lever, pin = self.held(balance, -1)
            wheel, at, _ = self.pushes(1, lever)
            return "impulse", lever, wheel, [at, pin]
        wheel, at = self.rests(-1, -self.stop)
        return "rest", -self.stop, wheel - SPAN * self.pitch, [at]

    def back(self, balance):
        """The same in the beat that leaves the exit pallet, balance falling."""
        if balance > -self.meets:
            wheel, at = self.rests(-1, -self.stop)
            return "rest", -self.stop, wheel - SPAN * self.pitch, [at]
        if balance > -self.lets:
            lever, pin = self.held(balance, -1)
            wheel, at = self.rests(-1, lever)
            return "unlock", lever, wheel - SPAN * self.pitch, [at, pin]
        if balance > -self.lands:
            lever, pin = self.held(balance, 1)
            wheel, at, _ = self.pushes(-1, lever)
            return "impulse", lever, wheel - SPAN * self.pitch, [at, pin]
        wheel, at = self.rests(1, self.stop)
        return "rest", self.stop, wheel + self.pitch, [at]

    def order(self, side, steps=60):
        """Which ends touch, one after the other, while a tooth pushes one pallet."""
        seen = []
        for i in range(steps):
            balance = self.lets + (self.lands - self.lets) * (i + 0.5) / steps
            _, _, end = self.pushes(side, self.held(side * balance, -side)[0])
            if end not in seen[-1:]:
                seen.append(end)
        return seen

    def period(self, steps=STEPS):
        """(stage, balance, lever, wheel, contacts) through one whole period."""
        for i in range(steps):
            phase = 2.0 * math.pi * i / (steps - 1)
            balance = -self.swing * math.cos(phase)
            stage, lever, wheel, contacts = (self.beat if phase <= math.pi else self.back)(balance)
            yield stage, balance, lever, wheel, contacts


def build(part, params):
    solid = runpy.run_path(str(ROOT / SLUG / "main.py"), init_globals={**params, "target_part": part})["result"]
    if not solid.val().isValid() or len(solid.solids().vals()) != 1:
        raise SystemExit(f"{part} {params}: not one valid solid")
    return solid


def cut_at(solid, height):
    """What a solid shows where a plane cuts it, as a shapely shape. Empty where the plane misses it."""
    import cadquery as cq
    from shapely.geometry import LineString, Polygon
    from shapely.ops import polygonize, unary_union

    def ring(wire):
        lines = []
        for edge in wire.Edges():
            n = 2 if edge.geomType() == "LINE" else 60
            pts = (edge.positionAt(i / (n - 1)) for i in range(n))
            lines.append(LineString([(round(p.x, 6), round(p.y, 6)) for p in pts]))
        return max(polygonize(unary_union(lines)), key=lambda q: q.area)

    box = solid.val().BoundingBox()
    if not box.zmin < height < box.zmax:
        return Polygon()
    shapes = []
    for face in solid.val().intersect(cq.Face.makePlane(1e3, 1e3, (0, 0, height), (0, 0, 1))).Faces():
        shape = ring(face.outerWire())
        for hole in face.innerWires():
            shape = shape.difference(ring(hole))
        shapes.append(shape)
    return unary_union(shapes)


def check(name, given):
    from shapely import affinity

    p = {**DEFAULTS, **given}
    if refused(p):
        print(f"FAIL {name}: the manifest refuses it: {refused(p)}")
        return False
    law = Law(p)
    solids = {part: build(part, p) for part in PARTS}
    # The lever's own level, twice because its finger's pad ends inside it, and the finger's below it.
    guard = 0.6 * p["thickness"]
    heights = [0.9 * p["thickness"], 0.25 * p["thickness"], -0.25 * guard, -0.75 * guard]
    levels = [{part: cut_at(solids[part], z) for part in PARTS} for z in heights]
    table = solids["roller"].val().BoundingBox().zmax - p["thickness"]
    clear = table - solids["lever"].val().BoundingBox().zmax  # the roller's table passes over the lever
    motion = list(law.period())

    def posed(level, balance, lever, wheel):
        return (
            affinity.rotate(level["wheel"], 90.0 - wheel, origin=(0, 0)),
            affinity.translate(affinity.rotate(level["lever"], lever, origin=(0, 0)), 0, law.D),
            affinity.translate(affinity.rotate(level["roller"], balance, origin=(0, 0)), 0, law.D + law.S),
        )

    def moments(wheel_fault=0.0, lever_fault=0.0, roller_fault=0.0):
        """(stage, overlap, gap from wheel to lever, gap from lever to roller) at every step."""
        for stage, balance, lever, wheel, _ in motion:
            area, apart = 0.0, [math.inf, math.inf]
            for level in levels:
                w, a, r = posed(level, balance + roller_fault, lever + lever_fault, wheel + wheel_fault)
                for i, (one, other) in enumerate(((w, a), (a, r))):
                    if not one.is_empty and not other.is_empty:
                        area = max(area, one.intersection(other).area)
                        apart[i] = min(apart[i], one.distance(other))
                if not w.is_empty and not r.is_empty:
                    area = max(area, w.intersection(r).area)
            yield stage, area, *apart

    seen = list(moments())
    area = max(m[1] for m in seen)
    gap = max(max(m[2], 0.0 if m[0] == "rest" else m[3]) for m in seen)
    loose = min(m[3] for m in seen if m[0] == "rest")
    recoil = sum(max(0.0, a[3] - b[3]) for a, b in zip(motion, motion[1:]))
    kept = all(b[3] >= a[3] - 1e-6 or b[0] == "unlock" for a, b in zip(motion, motion[1:]))
    orders = [law.order(side) for side in (1, -1)]
    ok = (
        area <= AREA_TOL and gap <= GAP_TOL and loose > 0.0 and clear > 0.0 and kept
        and abs(motion[-1][3] - motion[0][3] - law.pitch) < 1e-6
        and (name != "default" or orders == [["tooth's corner", "pallet's edge"]] * 2)
    )
    # A fault is caught at the first step where something overlaps.
    caught = all(any(m[1] > AREA_TOL for m in moments(**fault)) for fault in (
        dict(wheel_fault=1.0), dict(lever_fault=1.0), dict(lever_fault=-1.0), dict(roller_fault=5.0), dict(roller_fault=-5.0)))
    print(f"{'ok  ' if ok and caught else 'FAIL'} {name}: overlap {area:.5f} mm2, gap {gap:.5f} mm, "
          f"free by {loose:.3f} mm, turns back {recoil / 2:.3f} degrees, faults {'caught' if caught else 'NOT caught'}")
    for pallet, order in zip(("entry", "exit"), orders):
        print(f"       {pallet} pallet: {', then '.join(order)}")
    return ok and caught


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cases", nargs="*", help=f"named cases: {', '.join(CASES)} (default: all)")
    ap.add_argument("--random", type=int, default=0, metavar="N", help="also check N random sets")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    jobs = [(n, CASES[n]) for n in args.cases or CASES]
    rnd = random.Random(args.seed)
    jobs += [(f"random {args.seed}.{i + 1}", draw(rnd)) for i in range(args.random)]
    results = [check(*job) or (print("     ", job[1]) or False) for job in jobs]
    print(f"{sum(results)} of {len(results)} escapements turn without overlapping")
    sys.exit(0 if all(results) else 1)
