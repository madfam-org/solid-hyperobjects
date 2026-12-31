"""Geometric envelope only. Edge runs along Y. Surface top is Z0 and extends toward negative X."""
import cadquery as cq


def dim(get, default, low, high):
    try:
        value = get()
    except NameError:
        value = default
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not low <= value <= high:
        raise ValueError("Outside gauge range")
    return float(value)


opening = dim(lambda: gap, 30, 8, 80)
reach = dim(lambda: pad_reach, 48, 24, 90)
span = dim(lambda: jaw_width, 56, 32, 100)
axis = dim(lambda: axis_offset, 26, 14, 60)
diameter = dim(lambda: boss_d, 32, 12, 60)
elevation = dim(lambda: boss_top, 38, 22, 80)
outer = axis + diameter / 2 + 2
if axis < diameter / 2 + 8:
    raise ValueError("Leave space above the spine")
if span < diameter + 4:
    raise ValueError("Keep the boss inside the plate")
try:
    choice = target_part
except NameError:
    choice = "gauge"
if choice != "gauge":
    raise ValueError("Unknown part")


def block(start, end, width, z, height):
    return cq.Workplane("XY", origin=((start + end) / 2, 0, z)).box(
        end - start, width, height, centered=(True, True, False)
    )


def pad(z):
    return block(-reach, -5, span - 12, z, 4).edges("|Z").fillet(3)


def cheek(z):
    return block(-reach, outer, span, z, 10).edges("|Z and <X").fillet(3)


bridge = block(6, outer, span, -opening - 5, opening + 10)
head = cq.Workplane("XY", origin=(axis, 0, 13)).circle(diameter / 2).extrude(elevation - 13)
result = bridge.union(cheek(4)).union(cheek(-opening - 14))
result = result.union(pad(0)).union(pad(-opening - 4)).union(head)
