"""Bent bars: closed, one body, and as large as the way they follow says."""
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
    return ip.load(["clock_bars"], root=ROOT)


def mesh_volume(solid):
    """The volume inside the mesh. The kernel's quick estimate, `Volume()`, is a tenth off on a long bent bar."""
    points, triangles = solid.tessellate(0.02, 0.1)
    return sum(points[a].dot(points[b].cross(points[c])) for a, b, c in triangles) / 6.0


@pytest.mark.parametrize("turns,pitch,near,far", [(4, 5.0, 20.0, 20.0), (5, 4.8, 24.0, 14.0)])
def test_a_bar_has_the_volume_of_its_way(ns, turns, pitch, near, far):
    """A coil spring and a conical groove: section times length, within one per cent."""
    wide, high, count = 2.0, 3.0, 16 * turns
    radius = lambda t: near + (far - near) * t / turns
    bar = ns["bent_bar"]([ns["bar_corners"](radius(turns * k / count), 360.0 * turns * k / count, pitch * turns * k / count, wide, high) for k in range(count + 1)])
    solid = bar.val()
    assert solid.isValid() and len(bar.solids().vals()) == 1
    # The section stands in a half plane through the axis, so it sweeps area times the way round.
    assert mesh_volume(solid) == pytest.approx(wide * high * 2 * math.pi * turns * (near + far) / 2, rel=0.01)


def test_a_bar_cuts_a_groove(ns):
    turns, count = 3, 48
    bar = ns["bent_bar"]([ns["bar_corners"](20.0, 360.0 * turns * k / count, 6.0 + 5.0 * turns * k / count, 4.0, 2.0) for k in range(count + 1)])
    drum = cq.Workplane("XY").circle(20.0).extrude(27.0)
    cut = drum.cut(bar)
    assert cut.val().isValid() and len(cut.solids().vals()) == 1
    assert cut.val().Volume() < drum.val().Volume()
