"""Analytic coaxial fit check on the very section lists revolved by main.py."""
from pathlib import Path
import runpy


def build(diameter, part, clearance=.30, coupon=False):
    return runpy.run_path(str(Path(__file__).resolve().parents[1] / "main.py"), init_globals={
        "diameter": diameter, "target_part": part, "clearance": clearance, "coupon": coupon})


def cavities(base, cap):
    # Walk inward from the mouth; ignore the horizontal end faces and outer skin.
    lower = base["profile"]
    start = lower.index((base["bore"], base["seat"] + base["tongue"]))
    upper = cap["profile"]
    first = upper.index((0, cap["H"] - cap["wall"])) + 1
    return lower[start:-2][::-1], upper[first:][::-1]


def at(points, z):
    for (a, u), (b, v) in zip(points, points[1:]):
        if u <= z <= v:
            return a + (b - a) * (z - u) / (v - u)
    raise ValueError("outside section")


def swept_margin(child, base, cap, finish=0.0):
    """Return radial minima for seating and capping, plus final headroom.

    At each host height the rising cross-section of a descending child sweeps
    a prefix of its contour. The descending cap sees a suffix. Check the outer
    silhouette (including a conservative fill across the waist chamfers).
    Between successive vertices of both polylines each competing gap is affine.
    Their minimum is concave there, so an endpoint suffices.
    """
    bottom, top = cavities(base, cap)
    floor = bottom[0][1]
    outline = [(r + finish, z + floor) for r, z in child["outside"]]
    head = outline[-1][1]

    def minimum(profile, lower):
        levels = {z for _, z in profile + outline}
        gaps = []
        for h in sorted(levels):
            if not profile[0][1] <= h <= profile[-1][1]:
                continue
            swept = [r for r, z in outline if (z <= h if lower else z >= h)]
            if floor <= h <= head:
                swept.append(at(outline, h))
            if swept:
                gaps.append(at(profile, h) - max(swept))
        return min(gaps) if gaps else None

    return minimum(bottom, True), minimum(top, False), top[-1][1] - head


if __name__ == "__main__":
    for d in (32, 64, 84):
        for g in (.15, .50):
            low = build(d + 12, "base", g)
            high = build(d + 12, "cap", g)
            assert min(swept_margin(build(d, "base"), low, high, .20)) > 0
            assert min(swept_margin(build(d + 11, "base"), low, high)) < 0
            for k in ("base", "cap"):
                assert build(d, k, g, True)["result"].val().isValid()
    for d, g in ((31, .30), (97, .30), (54, .1), (54, .55)):
        try:
            build(d, "base", g)
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")
    print("pairs=6 rejected-neighbours=6 rings=12 rejected-inputs=4")

    # Replay every preset with the numeric checkboxes injected by the worker.
    import json
    from xml.etree import ElementTree

    folder = Path(__file__).resolve().parents[1]
    presets = json.loads((folder / "project.json").read_text())["presets"]
    previous = None
    checked = []
    for preset in presets:
        opts = {**preset["values"], "coupon": int(preset["values"]["coupon"])}
        low, high = (build(part=part, **opts) for part in ("base", "cap"))
        bb, cb = (ctx["result"].val().BoundingBox() for ctx in (low, high))
        assert abs(bb.zmin) < 1e-5 and abs(cb.zmin) < 1e-5
        assert abs(cb.xmin - bb.xmax - 4) < 1e-5
        if not opts["coupon"]:
            if previous:
                assert min(swept_margin(previous, low, high, .20)) > 1
            previous = low
            checked.append(opts["diameter"])
            artwork = folder / "docs/projections" / (preset["slug"] + "-front.svg")
            root = ElementTree.parse(artwork).getroot()
            assert root.get("viewBox") == "-50 0 100 150"
            colors = {node.get(key) for node in root.iter() for key in ("fill", "stroke")} - {None, "none"}
            assert len(colors) == 4 and all(c.startswith("#") and len(c) == 7 for c in colors)
    assert checked == [32, 44, 56, 68, 80]
    for value in ("false", 2, -1, None):
        try:
            build(56, "base", coupon=value)
        except ValueError:
            continue
        raise AssertionError("invalid checkbox accepted")
    print(f"presets={len(presets)} diameters={checked} checkbox-controls=4")
