"""Paired comparator nest for rectangular samples. Both lanes open at negative Y."""
import cadquery as cq


def number(get, default, low, high):
    try:
        v = get()
    except NameError:
        v = default
    if isinstance(v, bool) or not isinstance(v, (float, int)) or not low <= v <= high:
        raise ValueError("Parameter outside comparator range")
    return float(v)


width_x = number(lambda: width_x, 20, 6, 55)
length_y = number(lambda: length_y, 35, 10, 110)
reference = number(lambda: reference, 3, 1, 10)
loss = number(lambda: loss, 0.4, 0, 6)
depth = number(lambda: depth, 1.5, 0.5, 8)
gap = number(lambda: gap, 0.3, 0.1, 2)
land = number(lambda: land, 8, 4, 30)
floor_z = number(lambda: floor_z, 6, 3, 20)
if reference - loss - depth < 0.1 - 1e-8:
    raise ValueError("Keep both samples at least 0.1 mm above the lands.")

try:
    selected = target_part
except NameError:
    selected = "nest"

slot = width_x + 2 * gap
span = length_y + 2 * gap
pitch = slot + land
outer = 2 * slot + 3 * land
if selected == "nest":
    result = cq.Workplane("XY").box(outer, span + land, floor_z + depth).translate(
        (0, land / 2, (depth - floor_z) / 2))
    for x in [-pitch / 2, pitch / 2]:
        tool = cq.Workplane("XY").box(slot, span + 2, depth + 2).translate((x, -1, depth / 2 + 1))
        result = result.cut(tool)
elif selected == "samples":
    solids = []
    for x, h in [(-pitch / 2, reference), (pitch / 2, reference - loss)]:
        solids.append(cq.Workplane("XY").box(width_x, length_y, h).translate((x, 0, h / 2)).val())
    result = cq.Workplane("XY").newObject([cq.Compound.makeCompound(solids)])
else:
    raise ValueError("Unknown part")
