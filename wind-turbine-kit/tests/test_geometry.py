"""Geometry probes for wind-turbine-kit; no aerodynamic or electrical qualification.

Run from the repository root with the pinned keystone installed:
    python -m pytest wind-turbine-kit/tests -q
"""

import json
from pathlib import Path

import cadquery as cq
import pytest

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE / "main.py"
MANIFEST = json.loads((HERE / "project.json").read_text())
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = [p["values"] for p in MANIFEST["presets"]]
CORNERS = [
    {"rotor_dia": 120, "blades": 6, "pitch": 0, "chord_root": 28, "chord_tip": 24, "peg_d": 8,
     "fit": 0.4, "motor": "rf300", "shaft_d": 3.2, "pipe_od": 34, "mast_len": 60, "tail_len": 120},
    {"rotor_dia": 240, "blades": 2, "pitch": 45, "chord_root": 12, "chord_tip": 6, "peg_d": 5,
     "fit": 0.05, "shaft_d": 1.5, "pipe_od": 16, "mast_len": 240, "tail_len": 40},
]


def build(**parameters):
    namespace = {"cq": cq, "__name__": "__main__"}
    namespace.update(parameters)
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), namespace)
    return namespace


def bodies(namespace):
    found = namespace["result"].solids().vals()
    assert all(s.isValid() and s.Volume() > 0 for s in found)
    return found


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
@pytest.mark.parametrize("part", ["rotor", "nacelle", "mast", "hub", "blade"])
def test_every_part_builds_its_declared_bodies(values, part):
    n = build(target_part=part, **values)
    expected = n["blades"] + 1 if part == "rotor" else 1
    assert len(bodies(n)) == expected


@pytest.mark.parametrize("pitch", [0, 9, 18, 27, 36, 45])
def test_pitch_frames_build(pitch):
    assert len(bodies(build(target_part="rotor", pitch=pitch))) == 4


@pytest.mark.parametrize("count", [2, 3, 4, 5, 6])
def test_blade_count_frames_build(count):
    assert len(bodies(build(target_part="rotor", blades=count))) == count + 1


@pytest.mark.parametrize("values", [{}, {"blades": 6, "pitch": 0}, {"blades": 2, "pitch": 45}])
def test_rotor_bodies_never_touch(values):
    found = bodies(build(target_part="rotor", **values))
    for i, a in enumerate(found):
        for b in found[i + 1:]:
            assert a.intersect(b).Volume() == pytest.approx(0.0, abs=1e-6)


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value) if not isinstance(value, str) else n[key] == value, key


@pytest.mark.parametrize("values", [{}, {"motor": "rf300", "pitch": 45, "chord_root": 28},
                                    {"pipe_od": 34, "pitch": 45}])
def test_rotor_reaches_its_diameter_and_clears_the_mast(values):
    n = build(target_part="rotor", **values)
    box = cq.Compound.makeCompound(bodies(n)).BoundingBox()
    # The first blade points along +Y; its tip edge is at the rotor's radius.
    assert box.ymax == pytest.approx(n["rotor_dia"] / 2.0, abs=0.05)
    assert box.xmax < -n["SOCK_OD"] / 2.0 - 4.9
    assert box.zmin > 0.0


def test_nacelle_sits_on_the_mast_without_touching_it():
    nac = bodies(build(target_part="nacelle"))[0]
    mast = bodies(build(target_part="mast"))[0]
    assert nac.intersect(mast).Volume() == pytest.approx(0.0, abs=1e-6)
    n = build(target_part="nacelle")
    # The wire path: from the pocket down into the pipe.
    assert not nac.isInside(cq.Vector(0, 0, n["mast_len"] + 2.0))


def test_blade_prints_flat():
    n = build(target_part="blade")
    box = bodies(n)[0].BoundingBox()
    assert box.zmin == pytest.approx(0.0, abs=1e-6)
    assert box.zmax == pytest.approx(n["peg_d"], abs=1e-6)
