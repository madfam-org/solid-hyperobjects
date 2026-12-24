"""What cases are made of: each piece is one closed body, and the pieces that work together stay clear of each other."""
import importlib.util
from pathlib import Path

import pytest

cq = pytest.importorskip("cadquery")
ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("inline_parts", ROOT / "tools/inline_parts.py")
ip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ip)


@pytest.fixture(scope="module")
def ns():
    return ip.load(["clock_bars", "clock_cases"], root=ROOT)


def one_body(shape):
    return all(x.isValid() for x in shape.vals()) and len(shape.solids().vals()) == 1


def shared(a, b):
    return sum(x.Volume() for x in a.intersect(b).solids().vals())


def test_a_ring_screws_into_another(ns):
    """The two halves of a thread keep their slack all the way, and grip: pushed straight up, the ridges meet."""
    depth, pitch, slack, turns, wall = 1.2, 3.0, 0.4, 3, 30.0
    screw = cq.Workplane("XY").circle(wall).circle(wall - 4.0).extrude(16.0).union(ns["screw_ridge"](wall, depth, pitch, 3.0, turns, slack))
    outer = wall + depth + slack
    nut = cq.Workplane("XY").circle(outer + 4.0).circle(outer).extrude(16.0).union(ns["screw_ridge"](outer, depth, pitch, 3.0 + pitch / 2.0, turns, slack, False))
    assert one_body(screw) and one_body(nut)
    assert shared(screw, nut) < 1e-3
    turned = nut.rotate((0, 0, 0), (0, 0, 1), 90.0).translate((0, 0, pitch / 4.0))
    assert shared(screw, turned) < 1e-3
    assert shared(screw, nut.translate((0, 0, pitch / 2.0))) > 10.0


def test_an_open_coil_is_one_wire(ns):
    coil = ns["wire_coil"](6.0, 0.8, 1.8, 5)
    box = coil.val().BoundingBox()
    assert one_body(coil)
    assert box.zmin == pytest.approx(0.0, abs=0.02) and box.zmax == pytest.approx(5 * 1.8 + 0.8, abs=0.02)


@pytest.mark.parametrize("flat_back", [False, True])
def test_a_moulding_is_as_large_as_its_courses(ns, flat_back):
    profile = [(0.0, 0.0), (6.0, 4.0), (6.0, 9.0), (2.0, 15.0)]
    x, y = 40.0, 25.0
    body = ns["moulding"](x, y, profile, flat_back)
    area = lambda out: 2.0 * (x + out) * (2.0 * y + (1 if flat_back else 2) * out)
    # Between two courses the area grows as a square, for which Simpson's rule is exact.
    want = sum((h1 - h0) * (area(a) + 4.0 * area((a + b) / 2.0) + area(b)) / 6.0 for (a, h0), (b, h1) in zip(profile, profile[1:]))
    assert one_body(body) and body.val().Volume() == pytest.approx(want, rel=1e-6)
    assert body.val().BoundingBox().ymax == pytest.approx(y if flat_back else y + 6.0, abs=1e-6)


def test_boards(ns):
    assert ns["slab"]((-2.0, 3.0), (1.0, 4.0), (0.0, 7.0)).val().Volume() == pytest.approx(5 * 3 * 7)
    block = ns["rounded"](20.0, 12.0, 4.0, (3.0, 8.0))
    box = block.val().BoundingBox()
    assert one_body(block) and (round(box.zmin, 6), round(box.zmax, 6)) == (3.0, 8.0)
    assert block.val().Volume() == pytest.approx(5.0 * (40.0 * 24.0 - (4.0 - 3.141592653589793) * 16.0), rel=1e-6)


def test_a_hinge_turns_and_lifts_off(ns):
    """The moving half touches neither the pin nor the wall, at any turn, and comes away upward."""
    x, y, radius, z, play = 30.0, -10.0, 3.0, 5.0, 0.3
    low, high = ns["hinge_low"](x, y, radius, z), ns["hinge_high"](x, y, radius, z, play)
    wall = ns["slab"]((x - 12.0, x + 1.0), (y, y + 12.0), (0.0, 40.0)).cut(ns["hinge_seat"](x, y, radius, z, play)).union(low)
    assert one_body(low) and one_body(high) and one_body(wall)
    for turn in (0.0, 60.0, 120.0):
        assert shared(high.rotate((x, y, 0), (x, y, 1), turn), wall) < 1e-4
    assert shared(high.translate((0, 0, 1.9 * radius)), wall) < 1e-4
    assert shared(high.translate((0, 0, -0.5)), low) > 0.5
