"""Single dry gauge. Origin at center, opening along X, dimensions in mm."""
import cadquery as cq


def dimension(get, fallback, low, high):
    try:
        item = get()
    except NameError:
        item = fallback
    if isinstance(item, bool) or not isinstance(item, (float, int)) or not low <= item <= high:
        raise ValueError("Dimension outside sleeve range")
    return float(item)


beam = dimension(lambda: beam_size, 30, 10, 80)
gap = dimension(lambda: face_gap, 0.6, 0.1, 4)
outside = dimension(lambda: outer_size, 46, 18, 120)
length = dimension(lambda: span_x, 56, 12, 200)
radius = dimension(lambda: corner_r, 3, 1, 12)
opening = beam + 2 * gap
if outside < opening + 2 * radius + 2:
    raise ValueError("Keep square corners inside the flat sides")
try:
    choice = target_part
except NameError:
    choice = "sleeve"
if choice != "sleeve":
    raise ValueError("Unknown part")

blank = cq.Workplane("XY").box(length, outside, outside).edges("|X").fillet(radius)
tool = cq.Workplane("XY").box(length + 2, opening, opening)
result = blank.cut(tool)
