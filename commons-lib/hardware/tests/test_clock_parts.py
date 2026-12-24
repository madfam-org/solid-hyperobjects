"""Clock wheels, springs, levers and dial marks: bodies, sizes and the few facts they must keep."""
import importlib.util
import math
from pathlib import Path

import pytest

cq = pytest.importorskip("cadquery")
ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("inline_parts", ROOT / "tools/inline_parts.py")
ip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ip)


@pytest.fixture(scope="module")
def ns():
    return ip.load(["clock_teeth", "clock_wheels", "clock_springs", "clock_marks", "clock_levers"], root=ROOT)


def one_solid(shape):
    return len(shape.solids().vals()) == 1 and shape.val().isValid()


def far(points):
    return max(math.hypot(x, y) for x, y in points)


def test_disc_tube_and_sector_volumes(ns):
    assert ns["disc"](10, 3).val().Volume() == pytest.approx(math.pi * 25 * 3)
    assert ns["tube"](10, 6, 2).val().Volume() == pytest.approx(math.pi * 16 * 2)
    assert ns["sector"](4, 10, 20, 110, 2).val().Volume() == pytest.approx(math.pi * 84 * 2 / 4)


def test_arbor_joins_equal_steps_and_stands_where_it_should(ns):
    shaft = ns["arbor"]([(2, 5), (6, 4), (6, 3), (2, 5)], z=-5)
    box = shaft.val().BoundingBox()
    assert one_solid(shaft) and (box.zmin, box.zmax) == pytest.approx((-5, 12))
    assert shaft.val().Volume() == pytest.approx(math.pi * (1 * 10 + 9 * 7))


def test_capsule_reaches_past_both_points_by_half_its_width(ns):
    arm = ns["capsule"]((3, 0), (3, 20), 4, 2, z=1)
    box = arm.val().BoundingBox()
    assert (box.xmin, box.xmax, box.ymin, box.ymax, box.zmin) == pytest.approx((1, 5, -2, 22, 1))


@pytest.mark.parametrize("spokes", [3, 4, 6])
def test_crossings_leave_a_wheel_in_one_piece(ns, spokes):
    wheel = ns["cut_all"](ns["disc"](60, 3), ns["crossings"](6, 25, spokes, 3, 3))
    assert one_solid(wheel)
    assert len(wheel.faces("|Z").vals()) == 2 and len(wheel.faces("<Z").val().innerWires()) == spokes


@pytest.mark.parametrize("wheel,pinion", [(60, 8), (80, 10), (48, 6), (30, 12)])
def test_wheel_and_pinion_turn_without_touching(ns, wheel, pinion):
    """The pair as outlines, at the drawn centre distance, through one tooth of the wheel."""
    shapely = pytest.importorskip("shapely")
    from shapely import affinity
    module = 2.0
    w = shapely.Polygon(ns["clock_wheel_outline"](wheel, module, pinion))
    p = shapely.Polygon(ns["clock_pinion_outline"](pinion, module, wheel))
    centre = module * (wheel + pinion) / 2.0
    assert w.is_valid and p.is_valid
    best = None
    for shift in [k * 360.0 / pinion / 40 for k in range(40)]:     # where the pinion sits in the drive
        worst = 0.0
        for step in range(8):
            a = 360.0 / wheel * step / 8
            turned = affinity.rotate(w, -a, origin=(0, 0))
            other = affinity.translate(affinity.rotate(p, a * wheel / pinion + shift, origin=(0, 0)), centre, 0)
            worst = max(worst, turned.intersection(other).area)
        best = worst if best is None else min(best, worst)
    assert best < 1e-3 * module * module


def test_lantern_wheel_is_a_ring_of_teeth(ns):
    shapely = pytest.importorskip("shapely")
    outline = shapely.Polygon(ns["lantern_wheel_outline"](40, 2.0, 8, 2.0, 0.1))
    assert outline.is_valid and 38.0 < far(outline.exterior.coords) < 46.0


@pytest.mark.parametrize("halves", [3, 8, 21])
def test_coil_is_one_even_strip(ns, halves):
    distances = ns["spiral_distances"](5.0, 3.0, halves)
    strip = ns["coil"](distances, 0.6, 4.0)
    assert one_solid(strip)
    length = sum(math.pi * (a + b) / 2.0 for a, b in zip(distances, distances[1:]))
    assert strip.val().Volume() == pytest.approx(length * 0.6 * 4.0, rel=1e-6)
    end, side = ns["spiral_end"](distances)
    assert abs(end) == pytest.approx(distances[-1]) and side == (1.0 if halves % 2 == 0 else -1.0)


def test_dial_points_run_clockwise_from_the_top(ns):
    assert ns["dial_point"](10, 0) == pytest.approx((0, 10))
    assert ns["dial_point"](10, 90) == pytest.approx((10, 0), abs=1e-9)


def test_dial_marks_count_and_skip(ns):
    assert len(ns["dial_marks"](60, 40, 44, 1, 1).vals()) == 60
    assert len(ns["dial_marks"](60, 40, 44, 1, 1, skip=5).vals()) == 48
    assert len(ns["dial_marks"](60, 40, 44, 1, 1, every=5).vals()) == 12


def test_fork_and_roller_pass_each_other(ns):
    """At the middle of the swing and at both ends the lever and the roller do not overlap."""
    p = dict(length=60, swing=10, lift=44, pin=4, play=0.3, thickness=4, width=15, guard=2.4)
    s = ns["fork_sizes"](p)
    lever, roller = ns["lever_fork"](p, 0.0), ns["double_roller"](p, 3.0, 3.0)
    assert one_solid(lever) and one_solid(roller)
    half, lift = p["swing"] / 2.0, p["lift"] / 2.0
    for turned, balance in ((0.0, 0.0), (half, -60.0), (-half, 60.0)):
        a = lever.rotate((0, 0, 0), (0, 0, 1), turned)
        b = roller.rotate((0, 0, 0), (0, 0, 1), balance if abs(balance) > lift else 0.0).translate((0, s["centre"], 0))
        common = a.intersect(b)
        assert sum(x.Volume() for x in common.solids().vals()) < 1e-3
