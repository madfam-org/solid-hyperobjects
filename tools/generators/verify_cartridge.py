"""Render a CadQuery cartridge at defaults, every preset and parameter corners; report validity.

usage: python3.11 verify_cartridge.py <cartridge-dir> [extra-cases.json]
extra-cases.json: [{"mode": "...", "label": "...", "values": {...}}, ...]
"""
import itertools, json, math, re, sys, time
import cadquery as cq

root = sys.argv[1].rstrip("/")
man = json.load(open(f"{root}/project.json"))
src_cache = {}
params = man["parameters"]
modes = {m["id"]: m for m in man["modes"]}


def defaults(mode):
    return {p["id"]: p["default"] for p in params if mode in p.get("modes", [mode])}


def violated(values):
    env = {p["id"]: p["default"] for p in params}
    env.update(values)
    env = {k: (v if not isinstance(v, str) else 0) for k, v in env.items()}
    bad = []
    for c in man.get("constraints", []):
        if c["severity"] != "error":
            continue
        expr = c["expression"].replace("&&", " and ").replace("||", " or ")
        expr = re.sub(r"!(?!=)", " not ", expr)
        if not eval(expr, {"__builtins__": {}}, dict(env)):
            bad.append(c["expression"])
    return bad


def render(mode, part, values):
    m = modes[mode]
    f = m.get("cq_file") or m.get("scad_file")
    src = src_cache.setdefault(f, open(f"{root}/{f}").read())
    g = {"cq": cq, "math": math, "target_part": part, "__name__": "__cartridge__"}
    g.update(defaults(mode)); g.update(values)
    exec(compile(src, f, "exec"), g)
    shape = g["result"].val()
    solids = shape.Solids()
    bb = shape.BoundingBox()
    vols = [round(s.Volume(), 1) for s in solids]
    ok = shape.isValid() and all(v > 0 for v in vols) and len(solids) >= 1
    return ok, len(solids), sum(vols), (round(bb.xlen, 2), round(bb.ylen, 2), round(bb.zlen, 2)), (round(bb.zmin, 2), round(bb.zmax, 2))


cases = []
for mid, m in modes.items():
    cases.append((mid, "defaults", {}))
for p in man.get("presets", []):
    cases.append((p["mode"], "preset:" + p["id"], p["values"]))
for mid in modes:
    sl = [p for p in params if p["type"] == "slider" and mid in p.get("modes", [mid])]
    cases.append((mid, "corner:all-min", {p["id"]: p["min"] for p in sl}))
    cases.append((mid, "corner:all-max", {p["id"]: p["max"] for p in sl}))
    for p in sl:   # one-at-a-time extremes around the defaults
        cases.append((mid, f"corner:{p['id']}=min", {p["id"]: p["min"]}))
        cases.append((mid, f"corner:{p['id']}=max", {p["id"]: p["max"]}))
if len(sys.argv) > 2:
    for c in json.load(open(sys.argv[2])):
        cases.append((c["mode"], "extra:" + c["label"], c["values"]))

n = fail = skipped = 0
seen = {}
for mode, label, values in cases:
    bad = violated(values)
    if bad and not label.startswith("preset") and label != "defaults":
        skipped += 1
        print(f"skip  {mode:14s} {label:34s} violates {bad}")
        continue
    if bad:
        fail += 1
        print(f"FAIL  {mode:14s} {label:34s} PRESET/DEFAULT VIOLATES {bad}")
    for part in modes[mode]["parts"]:
        n += 1
        t = time.time()
        try:
            ok, ns, vol, ext, zr = render(mode, part, values)
        except Exception as e:  # noqa
            ok, ns, vol, ext, zr = False, 0, 0, None, repr(e)[:160]
        if not ok or ns != 1:
            fail += 1
        if label == "defaults":
            seen[(mode, part)] = (vol, ext)
        print(f"{'ok  ' if ok and ns == 1 else 'FAIL'}  {mode:14s} {part:14s} {label:34s} solids={ns} vol={vol:.0f} ext={ext} z={zr} {time.time()-t:.1f}s", flush=True)
sig = list(seen.values())
if len(set(sig)) != len(sig):
    fail += 1
    print("FAIL  two parts render the same body at defaults")
print(f"\nrenders={n} failures={fail} skipped-infeasible-corners={skipped}")
sys.exit(1 if fail else 0)
