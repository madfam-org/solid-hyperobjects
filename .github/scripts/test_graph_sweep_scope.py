"""The matrix of the graph sweep: what is in it, and how it is shared out."""

import json

import graph_sweep_scope as scope


def cartridge(root, slug, nodes=0):
    (root / slug).mkdir()
    (root / slug / "project.json").write_text("{}")
    if nodes:
        (root / slug / f"{slug}.graph.json").write_text(json.dumps({"nodes": [{}] * nodes}))


def test_only_cartridges_with_a_graph_whose_sources_changed(tmp_path):
    cartridge(tmp_path, "hook", 12)
    cartridge(tmp_path, "gear", 90)
    cartridge(tmp_path, "plain")
    cartridge(tmp_path, "quiet", 5)
    changed = ["hook/hook.graph.json", "gear/main.py", "plain/main.py", "quiet/README.md",
               "README.md", "tools/presets/presets.py"]
    assert scope.in_scope(tmp_path, changed) == {"hook": 12, "gear": 90}


def test_groups_cover_everything_once_and_spread_the_heavy_ones():
    sizes = {f"m{i}": 10 for i in range(20)} | {"big": 400, "large": 300}
    out = scope.groups(sizes, 4)
    assert len(out) == 4
    assert sorted(s for g in out for s in g.split()) == sorted(sizes)
    assert not any("big" in g.split() and "large" in g.split() for g in out)


def test_nothing_changed_is_no_group():
    assert scope.groups({}, 12) == []
