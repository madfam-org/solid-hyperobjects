#!/usr/bin/env python3
"""Turn a lever's fork against the balance's roller and measure whether they ever overlap.

Four escapements of this commons share the fork and the double roller of
`commons-lib/hardware/clock_levers.py`. This runs each cartridge's own `main.py` with flat shapes in
place of solids, so the shapes measured are the ones the cartridge builds, cut at four heights: two
through the lever and two through the guard finger. It needs shapely and no kernel, and a set of
parameters takes some hundredths of a second, so it can try many.

The balance turns through its whole lift and 10 degrees past each end. While the pin is in the slot
the lever may stand anywhere the clearance lets it, so both ends of that play are measured. While the
pin is out, the lever stands on its stop. Three things went wrong in sets the manifests used to accept:

* the guard finger met the edge of the hollow in the safety roller;
* a corner of the impulse pin scraped the fork's horn as it left the slot;
* a large bore thickened the middle of the roller until it met the fork.

Each cartridge's manifest now refuses those sets. The check draws sets that the manifest accepts, and
none may overlap. Then it draws sets that only those rules refuse, and it must find overlaps among
them: a check that cannot fail proves nothing.

    python3 tools/escapement/verify_fork.py                         # defaults, presets and 100 random sets of each
    python3 tools/escapement/verify_fork.py electric-balance --random 1500 --seed 7

A check of shape only: not of the wheel, friction or wear. `verify_lever.py` turns the solids of the
lever escapement, wheel included.
"""
from __future__ import annotations

import argparse
import ast
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
import shapely
from shapely.geometry import Point, Polygon

ROOT = Path(__file__).resolve().parents[2]
AREA_TOL = 1e-2  # mm2, as in verify_lever.py
PAST = 10.0      # degrees of the balance past each end of its lift
STEPS = 81
# How each manifest's rules for these three faults begin.
ROOM = {
    "lever-escapement": ("balance_lift + 2440", "pin_dia * pin_dia", "bore + 2 +"),
    "pin-pallet-escapement": ("balance_lift + (2100", "impulse_pin * impulse_pin", "bore + 2 +"),
    "coaxial-escapement": ("balance_lift + (310", "pin_dia * pin_dia"),
    "electric-balance": ("lift + (1350", "pin_dia * pin_dia", "bore + 2 +"),
}


class Cut:
    """What a solid shows at one height. It has the two operations that the fork and the roller use."""

    height = 0.0

    def __init__(self, shape):
        self.shape = shape

    def union(self, other):
        return Cut(self.shape.union(other.shape))

    def cut(self, other):
        return Cut(self.shape.difference(other.shape))


def flat(points, height, z=0.0):
    return Cut(Polygon(points) if z < Cut.height < z + height else Polygon())


def disc(diameter, height, z=0.0, x=0.0, y=0.0):
    return Cut(Point(x, y).buffer(diameter / 2.0, quad_segs=32) if z < Cut.height < z + height else Polygon())


class Cartridge:
    def __init__(self, slug):
        self.slug = slug
        manifest = json.loads((ROOT / slug / "project.json").read_text())
        self.parameters = manifest["parameters"]
        self.default = {p["id"]: p["default"] for p in self.parameters}
        self.presets = {p["id"]: {**self.default, **p["values"]} for p in manifest.get("presets", [])}
        rules = [c["expression"] for c in manifest["constraints"]]
        self.room = [self.rule(e) for e in rules if e.startswith(ROOM[slug])]
        self.rest = [self.rule(e) for e in rules if not e.startswith(ROOM[slug])]
        if len(self.room) != len(ROOM[slug]):
            raise SystemExit(f"{slug}: the rules this check is about are not all in the manifest")
        # The cartridge's own source, less the kernel it imports and the solid it ends with.
        tree = ast.parse((ROOT / slug / "main.py").read_text())
        tree.body = [
            n for n in tree.body
            if not (isinstance(n, ast.Import) and n.names[0].name == "cadquery")
            and not (isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "result")
        ]
        self.source = compile(tree, f"{slug}/main.py", "exec")

    @staticmethod
    def rule(expression):
        return compile(expression.replace("&&", " and ").replace("||", " or "), expression, "eval")

    @staticmethod
    def keeps(rules, p):
        return all(eval(r, {"__builtins__": {}}, p) for r in rules)

    def draw(self, rnd, roomy):
        """A random set that the other rules accept, and that these accept (`roomy`) or refuse."""
        while True:
            p = {}
            for s in self.parameters:
                value = round(s["min"] + s["step"] * rnd.randint(0, round((s["max"] - s["min"]) / s["step"])), 4)
                p[s["id"]] = value if s.get("unit") else int(value)
            if self.keeps(self.rest, p) and self.keeps(self.room, p) == roomy:
                return p

    def overlap(self, p):
        """The largest area that the fork and the roller share, in mm2, and where the balance is then."""
        names = dict(p)
        exec(self.source, names)
        names.update(flat=flat, disc=disc, drill=lambda body, *_: body)
        fork = names["FORK"]
        sizes = names["fork_sizes"](fork)
        balance, lever = poses(fork, sizes)
        worst = (0.0, 0.0)
        for height in (0.9 * fork["thickness"], 0.25 * fork["thickness"], -0.25 * fork["guard"], -0.75 * fork["guard"]):
            Cut.height = height
            shape = names["lever_fork"](fork, 0.0).shape
            roller = names["double_roller"](fork, p["bore"], 1.0).shape
            # The lever turned on its arbor, seen from the staff and then from the turning roller.
            seen = turned(np.array(shape.exterior.coords)[None], lever)
            seen[..., 1] -= sizes["centre"]
            areas = shapely.area(shapely.intersection(shapely.polygons(turned(seen, -balance)), roller))
            i = int(np.argmax(areas))
            worst = max(worst, (float(areas[i]), float(balance[i])))
        return worst


def turned(points, degrees):
    """One outline per angle, turned anticlockwise about the origin."""
    a = np.radians(degrees)[:, None]
    x, y = points[..., 0], points[..., 1]
    return np.stack([x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a)], -1)


def poses(fork, sizes):
    """Angles of the balance, and of the lever at both ends of its play for each."""
    half, lift = fork["swing"] / 2.0, fork["lift"] / 2.0
    out = []
    for i in range(STEPS):
        balance = (lift + PAST) * (2.0 * i / (STEPS - 1) - 1.0)
        if abs(balance) > lift:
            out.append((balance, math.copysign(half, -balance)))
            continue
        x = sizes["reach"] * math.sin(math.radians(balance))
        y = sizes["centre"] - sizes["reach"] * math.cos(math.radians(balance))
        middle = -math.degrees(math.atan2(x, y))
        play = math.degrees(math.asin(fork["play"] / math.hypot(x, y)))
        out += [(balance, max(-half, min(half, middle + side * play))) for side in (1.0, -1.0)]
    return np.array(out).T


def check(slug, count, seed):
    cartridge, rnd = Cartridge(slug), random.Random(seed)
    sets = {"default": cartridge.default, **cartridge.presets}
    sets.update((f"random {seed}.{i + 1}", cartridge.draw(rnd, True)) for i in range(count))
    ok = True
    for name, p in sets.items():
        area, balance = cartridge.overlap(p)
        if not cartridge.keeps(cartridge.rest + cartridge.room, p):
            print(f"FAIL {slug} {name}: the manifest refuses it")
            ok = False
        elif area > AREA_TOL:
            print(f"FAIL {slug} {name}: overlap {area:.4f} mm2 with the balance at {balance:.1f} degrees\n     {p}")
            ok = False
    refused = [cartridge.overlap(cartridge.draw(rnd, False))[0] > AREA_TOL for _ in range(max(count, 40))]
    if not any(refused):
        print(f"FAIL {slug}: no overlap in {len(refused)} sets that the rules refuse")
        ok = False
    print(f"{'ok  ' if ok else 'FAIL'} {slug}: {len(sets)} sets turn without overlapping; "
          f"of {len(refused)} that the rules refuse, {sum(refused)} overlap")
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("slugs", nargs="*", help=f"cartridges: {', '.join(ROOM)} (default: all)")
    ap.add_argument("--random", type=int, default=100, metavar="N", help="random sets of each (default 100)")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    results = [check(slug, args.random, args.seed) for slug in args.slugs or ROOM]
    sys.exit(0 if all(results) else 1)
