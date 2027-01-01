"""Evaluate the guitar's glue lines, seated strings and enclosed volume in millimetres.

Runs trusted local cartridges through the pinned keystone's CAD sandbox. This is a
fit check of one drawing. It is not a proof of strength or measured sound quality.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import cadquery as cq
import hyperobjects_standard_parts as catalogue
from OCP.gp import gp_Trsf
from y4d_spec.assembly.collision import component_solid
from y4d_spec.assembly.resolvers import CompositeResolver
from y4d_spec.assembly.validate import validate_assembly
from y4d_spec.constraint_dialect import broken_constraints
from y4d_spec.twin import read_preset

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CATALOG = Path(catalogue.__path__[0]) / "parts"
PRESET = HERE / "classical-650.preset.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def evaluate(preset):
    doc = json.loads((HERE / "assembly.json").read_text())
    rows = {c["id"]: c["source"] for c in doc["components"]}
    overrides = read_preset(preset)
    require(not overrides["mode"] and not overrides["values"], "Expected an assembly preset")
    for name, params in overrides["components"].items():
        rows[name]["parameters"].update(params)
    check = validate_assembly(doc, CompositeResolver.for_directories(ROOT, CATALOG), collision=True)
    require(check.ok, str(check.errors))
    require(check.collision == "checked" and not check.collision_result.unchecked,
            "Incomplete collision coverage")
    solids = {}
    for name, comp in check.components.items():
        if comp.source_type == "cartridge":
            geometry = comp.geometry
            manifest = json.loads((Path(geometry["dir"]) / "project.json").read_text())
            errors = [message for level, message in broken_constraints(
                manifest, geometry["parameters"]) if level == "error"]
            require(not errors, f"{name}: {errors}")
        matrix = check.placements[name]
        shape, error = component_solid(comp)
        require(shape is not None, f"{name}: {error}")
        tr = gp_Trsf()
        tr.SetValues(*(matrix[i][j] for i in range(3) for j in range(4)))
        solids[name] = shape.moved(cq.Location(tr))
    return solids, check.digest


def planar(solid, z, direction):
    """All horizontal faces at this level with the given outward normal."""
    faces = [f for f in solid.Faces() if f.geomType() == "PLANE"
             and abs(f.Center().z - z) < 1e-6 and direction * f.normalAt().z > 0.999999]
    require(faces, f"No seat at {z}")
    return max(faces, key=lambda f: f.Area())


def inspect(s):
    bars = [k for k in s if k.startswith("brace_")]
    require(len(s) == 54 and len(bars) == 14 and sum(k.startswith("brace_fan_") for k in bars) == 7,
            "Expected 54 members, including 14 braces and seven fan members")
    top, back, rim = s["soundboard"], s["back"], s["rim"]
    z_top, z_back = top.BoundingBox().zmin, back.BoundingBox().zmax
    inside_top, inside_back = planar(top, z_top, -1), planar(back, z_back, 1)
    front = planar(top, 0, 1)
    area = {}

    def seat(id_, face, bed):
        contact = face.intersect(bed).Area()
        require(contact > 1 and abs(contact - face.Area()) < 0.001, f"Incomplete contact on {id_}")
        area[id_] = round(contact, 6)

    seat("rim_top", planar(rim, z_top, 1), inside_top)
    seat("rim_back", planar(rim, z_back, -1), inside_back)
    seat("bridge", planar(s["bridge"], 0, -1), front)
    for name, part in (("rosette", "soundboard"), ("saddle", "bridge")):
        z = s[name].BoundingBox().zmin
        foot, bed = planar(s[name], z, -1), planar(s[part], z, 1)
        seat(name, foot, bed)
        require(abs(bed.Area() - foot.Area()) < 0.001, f"Oversize pocket under {name}")
    for name in bars:
        if name.startswith("brace_back_"):
            seat(name, planar(s[name], z_back, -1), inside_back)
        else:
            seat(name, planar(s[name], z_top, 1), inside_top)
    require(s["neck"].distance(rim) < 1e-5 and s["fingerboard"].distance(top) < 1e-5,
            "Neck or fingerboard lifted off body")
    # The two exterior perimeters must agree. A peripheral gap cannot be excused
    # by having a sufficient glue area in the middle of a plate.
    outline = cq.Face.makeFromWires(inside_back.outerWire())
    for face in (inside_top, planar(rim, z_top, 1), planar(rim, z_back, -1)):
        border = cq.Face.makeFromWires(face.outerWire()).translate((0, 0, z_back - face.Center().z))
        same_area = outline.intersect(border).Area()
        require(abs(outline.Area() + border.Area() - 2 * same_area) < 0.001, "Plate outline mismatch")

    # Close the port at the inside face. Subtract the entire lined rim and all
    # fourteen independently placed braces from a prism of the rear outline.
    envelope = cq.Solid.extrudeLinear(inside_back.outerWire(), [], (0, 0, z_top - z_back))
    air = envelope.cut(rim).cut(*(s[name] for name in bars))
    require(air.isValid() and len(air.Solids()) == 1, "Cavity must be one connected solid")
    expected = envelope.Volume() - rim.Volume() - sum(s[name].Volume() for name in bars)
    require(abs(air.Volume() - expected) < 0.01, "A brace or block is outside the chamber")
    port, = inside_top.innerWires()
    hole_area = cq.Face.makeFromWires(port).Area()
    require(abs(s["rosette"].BoundingBox().zmax) < 1e-5, "Inlay not flush")
    strings = [s[f"string_{i}"] for i in range(1, 7)]
    seats = {}
    for name, gap_limit in (("saddle", 0.001), ("nut", 1e-6)):
        gaps = [string.distance(s[name]) for string in strings]
        overlaps = [sum(abs(v.Volume()) for v in string.intersect(s[name]).Solids()) for string in strings]
        require(max(gaps) < gap_limit and max(overlaps) < 1e-6,
                f"String seats at {name}: {gaps}, {overlaps}")
        seats[f"{name}_gaps_mm"] = gaps
        seats[f"{name}_intersections_mm3"] = overlaps
    return {
        "status": "unmeasured",
        "components": len(s),
        "braces": len(bars),
        "glue_or_seat_mm2": area,
        **seats,
        "inside_depth_mm": round(z_top - z_back, 6),
        "outline_mm2": round(outline.Area(), 6),
        "port_mm2": round(hole_area, 6),
        "port_centre_mm": [round(n, 6) for n in cq.Face.makeFromWires(port).Center().toTuple()],
        "port_diameter_mm": round(2 * math.sqrt(hole_area / math.pi), 6),
        "cavity_mm3": round(air.Volume(), 6),
        "solid_mm3": {k: round(v.Volume(), 6) for k, v in s.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preset", type=Path, default=PRESET)
    parser.add_argument("--step", type=Path, help="write the checked assembly to a new .step file")
    args = parser.parse_args()
    if args.step and (args.step.exists() or args.step.is_symlink() or args.step.suffix.lower() != ".step"):
        parser.error("Use a new .step path")
    shapes, digest = evaluate(args.preset)
    result = inspect(shapes)
    result["assembly_digest"] = digest
    result["preset_sha256"] = hashlib.sha256(args.preset.read_bytes()).hexdigest()
    if args.step:
        model = cq.Assembly(name="classical-guitar")
        for name, shape in shapes.items():
            model.add(shape, name=name)
        model.export(str(args.step))
    print(json.dumps(result, allow_nan=False, indent=2))


if __name__ == "__main__":
    main()
