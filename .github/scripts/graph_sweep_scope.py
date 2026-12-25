#!/usr/bin/env python3
"""Cut the cartridges whose node graph has to be proved again into groups for the matrix.

Usage: graph_sweep_scope.py BASE [--root DIR] [--groups N]

A cartridge is in scope when it has a ``.graph.json`` and the diff against BASE touches its
graph, its manifest or one of its scripts: a graph that equalled its script yesterday says
nothing about today's script. Prints a JSON list of space-joined groups on stdout, the
heaviest graphs spread first so that no group waits on another's.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

JUDGED = (".graph.json", ".py", ".cq", ".scad")


def in_scope(root: Path, changed: list[str]) -> dict[str, int]:
    """Each cartridge to sweep, with its graph's size in nodes."""
    found = {}
    for name in changed:
        slug, _, rest = name.partition("/")
        if not rest or not (rest == "project.json" or rest.endswith(JUDGED)):
            continue
        for graph in sorted((root / slug).glob("*.graph.json")):
            nodes = len(json.loads(graph.read_text(encoding="utf-8")).get("nodes") or [])
            found[slug] = max(found.get(slug, 0), nodes)
    return found


def groups(sizes: dict[str, int], most: int) -> list[str]:
    count = min(most, max(1, len(sizes) // 4))
    piles: list[tuple[int, list[str]]] = [(0, []) for _ in range(count)]
    for slug in sorted(sizes, key=lambda s: (-sizes[s], s)):
        at = min(range(count), key=lambda i: (piles[i][0], i))
        piles[at] = (piles[at][0] + 20 + sizes[slug], [*piles[at][1], slug])
    return [" ".join(slugs) for _, slugs in piles if slugs]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("base")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--groups", type=int, default=12)
    args = parser.parse_args(argv)
    diff = subprocess.run(
        ["git", "-C", str(args.root), "diff", "--name-only", "--diff-filter=d",
         f"{args.base}...HEAD"], check=True, capture_output=True, text=True).stdout
    sizes = in_scope(args.root, diff.splitlines())
    print(f"{len(sizes)} graphs to sweep", file=sys.stderr)
    print(json.dumps(groups(sizes, args.groups)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
