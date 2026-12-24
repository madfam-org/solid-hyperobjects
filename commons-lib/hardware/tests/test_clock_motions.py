"""Star wheels, cams and stem teeth: the facts that make a calendar jump and a cam tell the truth."""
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
    return ip.load(["clock_wheels", "clock_jumps", "clock_cams", "clock_drives"], root=ROOT)


def one_solid(shape):
    return len(shape.solids().vals()) == 1 and shape.val().isValid()


@pytest.mark.parametrize("points,tip,root", [(7, 20, 14), (12, 22, 17), (31, 40, 36), (31, 36, 40)])
def test_a_nose_lies_in_its_gap_and_touches_both_points(ns, points, tip, root):
    """Outward and inward stars alike: the middle of the nose is its own radius away from both sides."""
    shapely = pytest.importorskip("shapely")
    nose = ns["nose_for"](points, tip, root)
    place, half = ns["nose_place"](points, tip, root, nose), math.pi / points
    star = shapely.Polygon(ns["star_points"](points, tip, root))
    middle = shapely.Point(place * math.cos(half), place * math.sin(half))
    assert star.exterior.distance(middle) == pytest.approx(nose / 2, rel=1e-3)
    assert star.contains(middle) == (tip < root)
    assert ns["nose_lift"](points, tip, root, nose) > 0


@pytest.mark.parametrize("points,tip,reach,inward", [(12, 22, 22, False), (31, 40, 14, False), (31, 36, 15, True)])
def test_a_finger_meets_the_star_where_it_was_asked_to(ns, points, tip, reach, inward):
    """The two circles cross `bite` of a step from the line between the axes."""
    away = ns["finger_axis"](points, tip, reach, 0.6, inward)
    half = 0.6 * 2 * math.pi / points
    assert math.dist((tip * math.cos(half), tip * math.sin(half)), (away, 0)) == pytest.approx(reach)
    assert (away < tip) == inward


def test_jumper_and_finger_are_single_bodies(ns):
    assert one_solid(ns["jumper"]((20, 0), (23, 0), (26, 18), 3, 1.2, 2, 3))
    arm = ns["finger"](5, 10, 20, 3, 2)
    assert one_solid(arm) and arm.val().BoundingBox().xmax == pytest.approx(20)


def test_a_cam_moves_its_lever_as_asked(ns):
    """Turn the cam, let the finger rest on it, and read the lever's angle back."""
    shapely = pytest.importorskip("shapely")
    from shapely import affinity
    pivot, arm, nose = (-60.0, 30.0), 60.0, 4.0
    law = lambda t: 8.0 * math.sin(2 * math.pi * t) + 3.0 * math.cos(4 * math.pi * t)
    cam = shapely.Polygon(ns["cam_edge"](ns["cam_track"](pivot, arm, law, 240), nose))
    assert cam.is_valid
    for i in range(12):
        t = i / 12
        turned_ = affinity.rotate(cam, -360 * t, origin=(0, 0))
        finger_ = shapely.Point(ns["lever_tip"](pivot, arm, law(t)))
        assert turned_.distance(finger_) == pytest.approx(nose / 2, abs=0.03)


def test_an_open_track_keeps_its_two_ends(ns):
    track = [((20 + i / 10) * math.cos(-i / 16), (20 + i / 10) * math.sin(-i / 16)) for i in range(90)]
    edge = ns["cam_edge"](track, 3, closed=False)
    assert len(edge) == len(track)
    assert all(math.dist(a, b) == pytest.approx(1.5) for a, b in zip(track, edge))
    assert math.hypot(*edge[0]) < math.hypot(*track[0]) and math.hypot(*edge[-1]) < math.hypot(*track[-1])


def test_a_stepped_disc_has_one_radius_for_each_part(ns):
    outline = ns["stepped"]([10, 12, 14, 16], start=90)
    for k, radius in enumerate((10, 12, 14, 16)):
        a = math.radians(90 - 90 * k - 45)
        near = min(outline, key=lambda p: math.dist(p, (radius * math.cos(a), radius * math.sin(a))))
        assert math.hypot(*near) == pytest.approx(radius)


def test_stem_teeth_and_knurls(ns):
    ring = ns["disc"](20, 4, -4).union(ns["face_saw"](12, 5, 10, 2))
    assert one_solid(ring) and ring.val().BoundingBox().zmax == pytest.approx(2, abs=1e-6)
    crown = ns["disc"](20, 4, -4).union(ns["crown_teeth"](16, 6, 10, 2, 1.5))
    assert one_solid(crown) and crown.val().BoundingBox().zmax == pytest.approx(2, abs=1e-6)
    grip = ns["knurled"](30, 6, 24, 1)
    assert one_solid(grip) and grip.val().Volume() < math.pi * 225 * 6
