#!/usr/bin/env python3
"""Turn a clock's train, from the barrel to the hour wheel, and measure whether it ever overlaps.

Seven parts of three cartridges stand in their places: the drum of `mainspring-barrel`; the centre
wheel, the third wheel and the seconds pinion of `going-train`; and the cannon pinion, the minute
wheel and the hour wheel of `motion-work`. This runs each cartridge's own `main.py` with flat shapes
in place of solids, so the shapes measured are the ones the cartridge builds, cut at every height
where any of them changes. It needs shapely and no kernel.

`Law` says where each arbor stands and how far each part is turned: the ratios of the teeth, with
each pinion resting against the flank that pushes it. Five pairs mesh, and each is moved through one
whole tooth of its wheel. At every step nothing may overlap (below AREA_TOL) and the two must touch
(gap below GAP_TOL). In the first three pairs the wheel pushes the pinion. In the last two, behind
the dial, the pinion pushes the wheel, and the other flanks touch.

Two parts that do not mesh are measured as the rounds they sweep, at every height that both reach,
and so are the rods of the arbors: no wheel may meet another's arbor. Parts on one arbor must turn
one inside the other.

The manifests' constraints promise that any set they accept works. `--random` tests that promise with
sets drawn over the whole range of the sliders. The seed is fixed, so a failure can be repeated. Then
the pinion is turned a little on purpose, back into its wheel, on past its play, and off the flank
that pushes it, and each must be caught: a check that cannot fail proves nothing.

    python3 tools/train/verify_train.py                  # defaults and presets
    python3 tools/train/verify_train.py --random 60 --seed 7

A check of shape only: not of friction, strength, or how well a clock keeps time.
"""
from __future__ import annotations

import argparse
import ast
import json
import math
import random
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "commons-lib" / "hardware"))
from clock_teeth import polar, wheel_addendum  # noqa: E402

AREA_TOL = 1e-2  # mm2
GAP_TOL = 2e-2   # mm for each millimetre of module: before the line of centres a six-leaved pinion runs 0.3 degrees ahead
STEPS = 25       # through one tooth of the wheel
PLATE = 3.0      # mm between the train and the motion work, with `air` on each side
PARTS = {
    "barrel": ("mainspring-barrel", "barrel"),
    "centre": ("going-train", "centre_wheel"),
    "third": ("going-train", "third_wheel"),
    "seconds": ("going-train", "seconds_pinion"),
    "cannon": ("motion-work", "cannon_pinion"),
    "minute": ("motion-work", "minute_wheel"),
    "hour": ("motion-work", "hour_wheel"),
}


class Mesh:
    """A wheel, the pinion beside it, and the flanks that touch.

    Millimetres and degrees, anticlockwise. `toward` is the way from the wheel's axis to the
    pinion's. `push` is 1 where the touching flank of the wheel's tooth looks anticlockwise, and -1
    where it looks clockwise. A tooth of the wheel and a leaf of the pinion stand on +x at zero."""

    def __init__(self, teeth, leaves, module, toward, push):
        self.teeth, self.leaves, self.module, self.toward, self.push = teeth, leaves, module, toward, push
        self.wheel_radius, self.pinion_radius = module * teeth / 2.0, module * leaves / 2.0
        self.distance = self.wheel_radius + self.pinion_radius
        self.tip = self.wheel_radius + wheel_addendum(teeth, module, leaves)
        self.pitch = 360.0 / teeth
        self.half_tooth = 90.0 / teeth
        self.half_leaf = math.degrees((1.05 if leaves <= 10 else 1.25) / leaves)

    def pinion(self, wheel):
        """The pinion's angle, resting against the wheel's flank."""
        lead = self.half_leaf + (self.push * (wheel - self.toward) + self.half_tooth) * self.teeth / self.leaves
        return self.toward + 180.0 - self.push * lead

    def wheel(self, pinion):
        """The same the other way: the wheel's angle, from the pinion's."""
        lead = self.push * (self.toward + 180.0 - pinion)
        return self.toward + self.push * ((lead - self.half_leaf) * self.leaves / self.teeth - self.half_tooth)

    def contact(self, wheel):
        """Where they touch, from the wheel's axis.

        Past the line of centres a leaf's straight flank slides on the tooth's epicycloid, and the
        point runs along the circle that traced it. Before that line the leaf's round tip meets the
        straight foot of the next tooth: only pinions of ten leaves or fewer need it, and for less
        than a third of the time."""
        past = (self.push * (wheel - self.toward) + self.half_tooth) % self.pitch
        small = self.pinion_radius / 2.0
        rolled = math.radians(2.0 * past * self.teeth / self.leaves)
        x = self.wheel_radius + small - small * math.cos(rolled)
        y = small * math.sin(rolled)
        if math.hypot(x, y) > self.tip:
            flank = math.radians(past - self.pitch)
            leaf = math.radians(self.half_leaf) + flank * self.teeth / self.leaves
            middle = self.pinion_radius * math.cos(math.radians(self.half_leaf))
            tip = self.pinion_radius * math.sin(math.radians(self.half_leaf))
            x = self.distance - middle * math.cos(leaf) + tip * math.sin(flank)
            y = middle * math.sin(leaf) - tip * math.cos(flank)
        far, angle = math.hypot(x, y), math.degrees(math.atan2(y, x))
        return polar(far, self.toward + self.push * angle)


class Law:
    """Where the arbors stand and how far everything has turned, seen from the front of the clock.

    The centre arbor is the origin. The barrel stands straight below it and the seconds straight
    above, `above` away, with the third arbor to the right. The post of the minute wheel stands to the
    lower left. The centre wheel turns once an hour, clockwise."""

    def __init__(self, train, motion, above, post=210.0):
        first, second = (3, 4) if motion["dial_hours"] < 18 else (4, 6)
        minute_teeth, hour_teeth = first * motion["cannon_leaves"], second * motion["minute_leaves"]
        centre_teeth, third_teeth = 8 * train["third_leaves"], 15 * train["seconds_leaves"] // 2
        d2 = train["module"] * (centre_teeth + train["third_leaves"]) / 2.0
        d3 = train["module"] * (third_teeth + train["seconds_leaves"]) / 2.0
        y = (d2 * d2 - d3 * d3 + above * above) / (2.0 * above)
        x = math.sqrt(d2 * d2 - y * y)
        to_third, to_seconds = math.degrees(math.atan2(y, x)), math.degrees(math.atan2(above - y, -x))
        apart = motion["module"] * (motion["cannon_leaves"] + minute_teeth) / 2.0
        inner = 2.0 * apart / (motion["minute_leaves"] + hour_teeth)
        self.meshes = {
            ("barrel", "centre"): Mesh(train["barrel_teeth"], train["centre_leaves"], train["barrel_module"], 90.0, 1),
            ("centre", "third"): Mesh(centre_teeth, train["third_leaves"], train["module"], to_third, -1),
            ("third", "seconds"): Mesh(third_teeth, train["seconds_leaves"], train["module"], to_seconds, 1),
            # Here the pinion pushes, so the wheel is touched on the flank that looks back.
            ("minute", "cannon"): Mesh(minute_teeth, motion["cannon_leaves"], motion["module"], post - 180.0, -1),
            ("hour", "minute"): Mesh(hour_teeth, motion["minute_leaves"], inner, post, 1),
        }
        self.at = {
            "barrel": (0.0, -self.meshes["barrel", "centre"].distance),
            "centre": (0.0, 0.0), "third": (x, y), "seconds": (0.0, above),
            "cannon": (0.0, 0.0), "minute": polar(apart, post), "hour": (0.0, 0.0),
        }

    def turns(self, hours):
        """How far each part has turned from its own drawing. The cannon's leaf stands over the centre wheel's tooth."""
        m, centre = self.meshes, -360.0 * hours
        third = m["centre", "third"].pinion(centre)
        minute = m["minute", "cannon"].wheel(centre)
        return {
            "barrel": m["barrel", "centre"].wheel(centre), "centre": centre, "third": third,
            "seconds": m["third", "seconds"].pinion(third), "cannon": centre, "minute": minute,
            "hour": m["hour", "minute"].wheel(minute),
        }

    def contacts(self, hours):
        """Where each of the five pairs touches, in the order of `meshes`."""
        turns = self.turns(hours)
        out = []
        for (wheel, _), mesh in self.meshes.items():
            x, y = mesh.contact(turns[wheel])
            out.append((self.at[wheel][0] + x, self.at[wheel][1] + y))
        return out


class Cut:
    """What a solid shows at one height, with the operations that these cartridges use on a solid.

    While `heights` is a set, every height where a shape begins or ends is noted in it."""

    height, heights = 0.0, None

    def __init__(self, shape):
        self.shape = shape

    def union(self, other):
        return Cut(self.shape.union(other.shape))

    def cut(self, other):
        return Cut(self.shape.difference(other.shape))


def level(shape, z, height):
    from shapely.geometry import Polygon

    if Cut.heights is not None:
        Cut.heights.update((round(z, 6), round(z + height, 6)))
    return Cut(shape if z < Cut.height < z + height else Polygon())


def flat(points, height, z=0.0):
    from shapely.geometry import Polygon

    return level(Polygon(points), z, height)


def disc(diameter, height, z=0.0, x=0.0, y=0.0):
    from shapely.geometry import Point

    return level(Point(x, y).buffer(diameter / 2.0, quad_segs=48), z, height)


def crossings(hub, rim, spokes, width, height, z=0.0):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    step = 2.0 * math.pi / spokes
    width = min(width, 2.0 * hub * math.sin(step / 3.0))
    near, far = math.degrees(math.asin(width / 2.0 / hub)), math.degrees(math.asin(width / 2.0 / rim))
    windows = []
    for k in range(spokes):
        a, b = 360.0 * k / spokes, 360.0 * (k + 1) / spokes
        outer = [polar(rim, a + far + (b - a - 2.0 * far) * i / 24.0) for i in range(25)]
        inner = [polar(hub, b - near - (b - a - 2.0 * near) * i / 24.0) for i in range(25)]
        windows.append(Polygon(outer + inner))
    return level(unary_union(windows), z - 1.0, height + 2.0)


class Box:
    """The one shape these cartridges ask of the kernel themselves: a block, moved to its place."""

    def __init__(self, *_):
        self.sides = None

    def box(self, x, y, z, centered=(True, True, True)):
        self.sides = [(-s / 2.0, s / 2.0) if c else (0.0, s) for s, c in zip((x, y, z), centered)]
        return self

    def translate(self, by):
        from shapely.geometry import box

        (x0, x1), (y0, y1), (z0, z1) = [(a + d, b + d) for (a, b), d in zip(self.sides, by)]
        return level(box(x0, y0, x1, y1), z0, z1 - z0)


class Cartridge:
    def __init__(self, slug):
        manifest = json.loads((ROOT / slug / "project.json").read_text())
        self.parameters = manifest["parameters"]
        self.default = {p["id"]: p["default"] for p in self.parameters}
        self.presets = {p["id"]: p["values"] for p in manifest.get("presets", [])}
        self.rules = [
            compile(c["expression"].replace("&&", " and ").replace("||", " or "), c["message"]["en"], "eval")
            for c in manifest["constraints"] if c["severity"] == "error"
        ]
        # The cartridge's own source, less the kernel it imports and the solid it ends with.
        tree = ast.parse((ROOT / slug / "main.py").read_text())
        tree.body = [
            n for n in tree.body
            if not (isinstance(n, ast.Import) and n.names[0].name == "cadquery")
            and not (isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "result")
        ]
        self.source = compile(tree, f"{slug}/main.py", "exec")

    def refused(self, p):
        """The message of the first rule that refuses a set, or None."""
        return next((r.co_filename for r in self.rules if not eval(r, {"__builtins__": {}}, p)), None)

    def draw(self, rnd, given=()):
        """A random set over the whole range of the sliders, whether the manifest accepts it or not."""
        p = {}
        for s in self.parameters:
            value = round(s["min"] + s["step"] * rnd.randint(0, round((s["max"] - s["min"]) / s["step"])), 4)
            p[s["id"]] = value if s.get("unit") else int(value)
        return {**p, **dict(given)}

    def maker(self, mode, p):
        """The function of the cartridge that makes a mode, with flat shapes in place of solids."""
        names = dict(p)
        exec(self.source, names)
        names.update(
            flat=flat, disc=disc, crossings=crossings, cut_all=Cut.cut, cq=SimpleNamespace(Workplane=Box),
            drill=lambda body, diameter: body.cut(disc(diameter, 4000.0, -2000.0)),
        )
        return names[mode]


def of_barrel(train):
    """The numbers that the barrel shares with the train."""
    return {"barrel_teeth": train["barrel_teeth"], "module": train["barrel_module"],
            "leaves": train["centre_leaves"], "height": train["barrel_height"]}


def nearest(train, motion):
    """How near the seconds arbor may stand to the centre, clear of the centre wheel and of the hour wheel.

    None where the last two pairs do not reach that far: that motion work is too large for that train."""
    d2, d3 = train["module"] * 4.5 * train["third_leaves"], train["module"] * 4.25 * train["seconds_leaves"]
    hour = Law(train, motion, max(d2, d3)).meshes["hour", "minute"]
    teeth = 8 * train["third_leaves"]
    wheel = train["module"] * teeth / 2.0 + wheel_addendum(teeth, train["module"], train["third_leaves"])
    clear = max(wheel, hour.tip, 1.05 * abs(d2 - d3)) + train["seconds_bore"] / 2.0 + 1.0
    return clear if clear < 0.98 * (d2 + d3) else None


def widest_arbor(train):
    """The thickest arbor of the barrel that the centre wheel passes: the train's manifest cannot see that one."""
    teeth = 8 * train["third_leaves"]
    wheel = train["module"] * teeth / 2.0 + wheel_addendum(teeth, train["module"], train["third_leaves"])
    return train["barrel_module"] * (train["barrel_teeth"] + train["centre_leaves"]) - 2.0 * wheel


def reach(shape):
    """How far a shape goes from its axis."""
    return max(math.hypot(x, y) for part in getattr(shape, "geoms", [shape]) for x, y in part.exterior.coords)


def inside(shape):
    """How near to its axis the edge of a hole comes: what turns in it must be smaller."""
    return min((min(math.hypot(x, y) for x, y in ring.coords) for part in getattr(shape, "geoms", [shape]) for ring in part.interiors), default=0.0)


class Train:
    """The seven parts of one set of numbers, cut at every height, with the law that turns them."""

    def __init__(self, cartridges, train, barrel, motion):
        self.law = Law(train, motion, nearest(train, motion))
        top = train["barrel_height"] + 3.0 * train["air"] + 2.0 * train["thickness"] + train["escape_thickness"]
        front = top + 2.0 * train["air"] + PLATE
        sets = {"mainspring-barrel": barrel, "going-train": train, "motion-work": motion}
        self.levels = {}
        for part, (slug, mode) in PARTS.items():
            up = front if slug == "motion-work" else 0.0
            make = cartridges[slug].maker(mode, sets[slug])
            Cut.heights = set()
            make()
            faces, Cut.heights = sorted(z for z in Cut.heights if abs(z) < 1000.0), None
            self.levels[part] = []
            for low, high in zip(faces, faces[1:]):
                if high - low < 1e-6:
                    continue
                Cut.height = (low + high) / 2.0
                shape = make().shape
                if not shape.is_empty:
                    self.levels[part].append((low + up, high + up, shape))
        # The rods: each one from the back plate to the front of what it carries.
        end = front + 1000.0
        self.rods = {
            "barrel": (barrel["journal_dia"], top), "centre": (train["arbor_dia"], end), "third": (train["third_bore"], top),
            "seconds": (train["seconds_bore"], end), "minute": (motion["post_dia"], end),
        }
        self.front = front

    def shared(self, one, other):
        """The pairs of outlines that two parts have at the same height."""
        for low, high, a in self.levels[one]:
            for low_b, high_b, b in self.levels[other]:
                if min(high, high_b) - max(low, low_b) > 1e-6:
                    yield a, b

    def pair(self, wheel, pinion, fault=0.0, steps=STEPS):
        """The largest overlap of a pair in mesh and the widest gap, through one tooth of the wheel."""
        from shapely import affinity
        from shapely.geometry import Point

        mesh = self.law.meshes[wheel, pinion]
        dx, dy = (b - a for a, b in zip(self.law.at[wheel], self.law.at[pinion]))
        # Of the wheel, only what the pinion can reach while it turns by one tooth.
        meeting = []
        for a, b in self.shared(wheel, pinion):
            around = Point(dx, dy).buffer(reach(b) + math.radians(mesh.pitch) * mesh.distance + 1.0)
            meeting.append((affinity.rotate(a, mesh.toward, origin=(0, 0)).intersection(around), b))
        area = gap = 0.0
        for i in range(steps):
            step = mesh.pitch * i / (steps - 1)
            near = math.inf
            for a, b in meeting:
                a = affinity.rotate(a, step, origin=(0, 0))
                b = affinity.translate(affinity.rotate(b, mesh.pinion(mesh.toward + step) - mesh.push * fault, origin=(0, 0)), dx, dy)
                area, near = max(area, a.intersection(b).area), min(near, a.distance(b))
            gap = max(gap, near)
        return area, gap

    def strays(self):
        """What meets another arbor's wheel or rod, or its neighbour on its own arbor."""
        names, found = list(PARTS), []
        for i, one in enumerate(names):
            for other in names[i + 1:]:
                if (one, other) in self.law.meshes or (other, one) in self.law.meshes:
                    continue
                apart = math.dist(self.law.at[one], self.law.at[other])
                for a, b in self.shared(one, other):
                    if apart > 1e-6 and reach(a) + reach(b) > apart:
                        found.append(f"{one} and {other}")
                    if apart <= 1e-6 and reach(a) >= inside(b) and reach(b) >= inside(a):
                        found.append(f"{one} and {other}, on one arbor")
            for arbor, (diameter, end) in self.rods.items():
                apart = math.dist(self.law.at[one], self.law.at[arbor])
                if apart <= 1e-6 or (arbor == "minute" and self.levels[one][0][0] < self.front - 1e-6):
                    continue
                if any(low < end and reach(shape) + diameter / 2.0 > apart for low, _, shape in self.levels[one]):
                    found.append(f"{one} and the arbor of the {arbor}")
        return sorted(set(found))


def check(name, cartridges, train, barrel, motion):
    for slug, p in (("mainspring-barrel", barrel), ("going-train", train), ("motion-work", motion)):
        if cartridges[slug].refused(p):
            print(f"FAIL {name}: {slug} refuses it: {cartridges[slug].refused(p)}")
            return False
    whole = Train(cartridges, train, barrel, motion)
    area = gap = 0.0
    caught = True
    for (wheel, pinion), mesh in whole.law.meshes.items():
        overlap, apart = whole.pair(wheel, pinion)
        area, gap = max(area, overlap), max(gap, apart / mesh.module)
        # Back into the tooth, on past the play, and off the flank.
        caught &= whole.pair(wheel, pinion, -2.0, 5)[0] > AREA_TOL and whole.pair(wheel, pinion, 14.0, 5)[0] > AREA_TOL
        caught &= whole.pair(wheel, pinion, 1.5, 5)[1] > GAP_TOL * mesh.module
    turns = [whole.law.turns(h) for h in (0.0, 1.0)]
    hour = {part: turns[1][part] - turns[0][part] for part in PARTS}
    ratios = all(abs(a - b) < 1e-6 for a, b in (
        (hour["centre"], -360.0), (hour["seconds"], -360.0 * 60.0), (hour["hour"], -360.0 / motion["dial_hours"]),
        (hour["barrel"], 360.0 * train["centre_leaves"] / train["barrel_teeth"])))
    strays = whole.strays()
    ok = area <= AREA_TOL and gap <= GAP_TOL and ratios and not strays and caught
    print(f"{'ok  ' if ok else 'FAIL'} {name}: overlap {area:.5f} mm2, gap {gap:.5f} of a module, "
          f"{'sixty minutes to the hour' if ratios else 'WRONG RATIOS'}, faults {'caught' if caught else 'NOT caught'}"
          + "".join(f"\n       in the way: {stray}" for stray in strays))
    return ok


def escape_fits(cartridges):
    """At the defaults, the wheel of `escape-wheel` goes on the seat of the seconds pinion and meets no arbor."""
    train, wheel = cartridges["going-train"].default, Cartridge("escape-wheel").default
    motion = cartridges["motion-work"].default
    law = Law(train, motion, nearest(train, motion))
    room = [math.dist(law.at["seconds"], law.at[arbor]) - (wheel["outer_dia"] + train[bore]) / 2.0
            for arbor, bore in (("third", "third_bore"), ("centre", "arbor_dia"))]
    ok = min(room) > 0.5 and wheel["bore"] == train["escape_bore"] and wheel["thickness"] == train["escape_thickness"]
    print(f"{'ok  ' if ok else 'FAIL'} the escape wheel goes on the seconds pinion, {min(room):.2f} mm from the nearest arbor")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--random", type=int, default=0, metavar="N", help="also check N random sets")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    cartridges = {slug: Cartridge(slug) for slug, _ in PARTS.values()}
    barrel, train, motion = (cartridges[slug] for slug in ("mainspring-barrel", "going-train", "motion-work"))
    jobs = []
    for name, values in {"default": {}, **train.presets}.items():
        numbers = {**train.default, **values}
        jobs.append((name, numbers, {**barrel.default, **of_barrel(numbers)}, {**motion.default, "arbor_dia": numbers["arbor_dia"]}))
    rnd = random.Random(args.seed)
    while len(jobs) < 1 + len(train.presets) + args.random:
        numbers = train.draw(rnd)
        if train.refused(numbers):
            continue
        drum = barrel.draw(rnd, of_barrel(numbers))
        if barrel.refused(drum) or drum["journal_dia"] >= widest_arbor(numbers):
            continue
        dial = motion.draw(rnd, {"arbor_dia": numbers["arbor_dia"]})
        if not motion.refused(dial) and nearest(numbers, dial) is not None:
            jobs.append((f"random {args.seed}.{len(jobs) - len(train.presets)}", numbers, drum, dial))
    results = [check(name, cartridges, *sets) or print("     ", *sets) or False for name, *sets in jobs]
    results.append(escape_fits(cartridges))
    print(f"{sum(results[:-1])} of {len(results) - 1} trains turn without overlapping")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
