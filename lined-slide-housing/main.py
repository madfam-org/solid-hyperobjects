"""Lined square guide. The liner set has eight independent solids. Origin at center, opening along X, dimensions in mm."""
import cadquery as cq


def dimension(get, fallback, low, high):
    try:
        item = get()
    except NameError:
        item = fallback
    if isinstance(item, bool) or not isinstance(item, (float, int)) or not low <= item <= high:
        raise ValueError("Dimension outside sleeve range")
    return float(item)


beam_size = dimension(lambda: beam_size, 30, 10, 80)
face_gap = dimension(lambda: face_gap, 0.25, 0.05, 2)
outer_size = dimension(lambda: outer_size, 46, 20, 120)
span_x = dimension(lambda: span_x, 56, 24, 200)
corner_r = dimension(lambda: corner_r, 3, 1, 12)
port_d = dimension(lambda: port_d, 8, 3, 24)
pad_len = dimension(lambda: pad_len, 12, 4, 40)
pad_w = dimension(lambda: pad_w, 22, 4, 78)
pad_t = dimension(lambda: pad_t, 1.5, 0.5, 5)
inset = dimension(lambda: inset, 4, 1, 30)
if not (outer_size >= beam_size + 2 * (face_gap + pad_t + corner_r + 1)):
    raise ValueError("Leave at least the outer radius plus 1 mm of wall.")
if not (beam_size >= pad_w + 2):
    raise ValueError("Keep a 1 mm edge margin on the guide.")
if not (span_x >= 2 * (pad_len + inset + 1) + port_d):
    raise ValueError("Keep both pad stations at least 1 mm from the radial port.")
if not (beam_size >= port_d + 2):
    raise ValueError("Keep the bore on the flat wall.")

try:
    choice = target_part
except NameError:
    choice = "housing"

opening = beam_size + 2 * (face_gap + pad_t)
station = span_x / 2 - inset - pad_len / 2
offset = (opening - pad_t) / 2

if choice == "housing":
    blank = cq.Workplane("XY").box(span_x, outer_size, outer_size).edges("|X").fillet(corner_r)
    channel = cq.Workplane("XY").box(span_x + 2, opening, opening)
    port = cq.Workplane("XZ").circle(port_d / 2).extrude(outer_size / 2 + 1)
    result = blank.cut(channel).cut(port)
elif choice == "pad":
    result = cq.Workplane("XY").box(pad_len, pad_w, pad_t)
elif choice == "liners":
    elements = []
    for x in [-station, station]:
        for v in [-offset, offset]:
            elements.append(cq.Workplane("XY").box(pad_len, pad_w, pad_t).translate((x, 0, v)).val())
            elements.append(cq.Workplane("XY").box(pad_len, pad_t, pad_w).translate((x, v, 0)).val())
    result = cq.Workplane("XY").newObject([cq.Compound.makeCompound(elements)])
else:
    raise ValueError("Unknown part")
