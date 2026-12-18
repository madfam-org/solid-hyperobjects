"""Geometry probes for submersible-hide; no qualification for aquarium use.

Run from the repository root with the pinned keystone installed:
    python -m pytest submersible-hide/tests -q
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
    {"length": 80, "hull_dia": 36, "port_count": 1, "port_dia": 32, "wall": 4.0, "bubble_holes": 10},
    {"length": 220, "hull_dia": 90, "port_count": 5, "port_dia": 6, "wall": 1.6, "bubble_holes": 0},
    {"length": 80, "hull_dia": 40, "port_count": 5, "port_dia": 32, "airline_od": 4.0, "grip": 0.8},
]


def build(**parameters):
    namespace = {"cq": cq, "__name__": "__main__"}
    namespace.update(parameters)
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), namespace)
    return namespace


def body(namespace):
    found = namespace["result"].solids().vals()
    assert len(found) == 1
    assert found[0].isValid() and found[0].Volume() > 0
    return found[0]


def inside(namespace, point):
    return body(namespace).isInside(cq.Vector(*point))


@pytest.mark.parametrize("values", [{}] + PRESETS + CORNERS)
def test_one_valid_body(values):
    body(build(**values))


@pytest.mark.parametrize("port_dia", [6.0, 9.6, 13.2, 16.8, 20.4, 24.0])
def test_ports_open_frames_build(port_dia):
    body(build(port_dia=port_dia))


def test_source_defaults_match_the_manifest():
    n = build()
    for key, value in DEFAULTS.items():
        assert n[key] == pytest.approx(value), key


def test_stands_on_its_keel_and_is_open_below():
    n = build()
    box = body(n).BoundingBox()
    assert box.zmin == pytest.approx(0.0, abs=1e-6)
    # The cave: air at the centre of the hull, just above the keel plane.
    assert not inside(n, (0, 0, 1.0))
    assert not inside(n, (0, 0, n["ZC"]))


def test_ports_are_doors_through_both_sides():
    n = build()
    x = n["X_PORTS_A"] + 0.5 * n["PORT_PITCH"]
    for side in (1, -1):
        assert not inside(n, (x, side * (n["R"] - n["wall"] / 2.0), n["ZC"]))
    # And wall between two doors.
    x_web = n["X_PORTS_A"] + n["PORT_PITCH"]
    assert inside(n, (x_web, n["R"] - n["wall"] / 2.0, n["ZC"]))


def test_air_chamber_is_sealed_from_the_cave():
    n = build()
    x = (n["SAIL_X0"] + n["SAIL_X1"]) / 2.0
    z_floor = n["ZC"] + n["CHAMBER_FLOOR"]
    assert not inside(n, (x, 0, z_floor + 1.0))        # chamber air
    assert inside(n, (x, 0, z_floor - 0.3))             # its floor
    assert not inside(n, (x, 0, n["ZC"] + n["R"] - n["wall"] - 0.5))  # cave below


def test_airline_socket_grips_the_tube():
    n = build()
    z = n["ZC"] + (n["CHAMBER_FLOOR"] + n["SAIL_TOP"] - n["ROOF"]) / 2.0
    x = n["SAIL_X1"] + 5.0
    r = (n["airline_od"] - n["grip"]) / 2.0
    assert not inside(n, (x, 0, z))
    assert not inside(n, (x, r - 0.1, z))
    assert inside(n, (x, r + 0.5, z))
