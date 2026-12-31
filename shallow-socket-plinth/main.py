"""A loose straight-sided plug with a square-cornered rectangular pocket.

One solid. The plug bottom is Z=0. All circles and the pocket share XY zero.
All dimensions are millimetres. No retention features are implied.
"""
import cadquery as cq


def mm(get, default, low, high):
    try:
        value = get()
    except NameError:
        value = default
    if not isinstance(value, (float, int)) or isinstance(value, bool):
        raise ValueError("A numeric dimension is required")
    if not low <= value <= high:
        raise ValueError("Dimension out of range")
    return float(value)


plug = mm(lambda: spigot_d, 68, 32, 150)
length = mm(lambda: spigot_h, 9, 4, 28)
cap = mm(lambda: flange_d, 84, 40, 180)
height = mm(lambda: flange_h, 8, 4, 20)
w = mm(lambda: foot_w, 36, 8, 120)
d = mm(lambda: foot_d, 44, 8, 120)
allowance = mm(lambda: clearance, 0.5, 0.1, 2)
depth = mm(lambda: seat_depth, 3, 1, 12)

width = w + 2 * allowance
span = d + 2 * allowance
if cap < plug + 8:
    raise ValueError("Leave at least 4 mm of radial shoulder")
if height < depth + 2:
    raise ValueError("Leave 2 mm beneath the seat within the flange")
if width * width + span * span > (cap - 6) * (cap - 6):
    raise ValueError("Leave 3 mm between the pocket corners and flange perimeter")

# The plug extends into the flange for a positive-volume union.
base = cq.Workplane("XY").circle(plug / 2).extrude(length + 1)
lip = cq.Workplane("XY", origin=(0, 0, length)).circle(cap / 2).extrude(height)
blank = base.union(lip)
floor = length + height - depth
tool = cq.Workplane("XY", origin=(0, 0, floor)).rect(width, span).extrude(depth + 1)
result = blank.cut(tool)
