import cadquery as cq, math, sys, json
root, part, out = sys.argv[1], sys.argv[2], sys.argv[3]
vals = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}
man = json.load(open(f"{root}/project.json"))
g = {"cq": cq, "math": math, "target_part": part}
g.update({p["id"]: p["default"] for p in man["parameters"]}); g.update(vals)
exec(open(f"{root}/main.py").read(), g)
cq.exporters.export(g["result"], out, opt={"projectionDir": (1.0, 0.9, 0.5), "width": 700, "height": 600, "showAxes": False, "showHidden": False})
