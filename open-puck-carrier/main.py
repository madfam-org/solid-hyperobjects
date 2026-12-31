"""Loose through-frame and keyed insert for round, inert test blanks.

Independent one-body parts share an origin at the center of the blank's
bottom face. The flat support is external. The lead exit faces positive Y.
"""
import cadquery as cq


def mm(get, fallback, low, high):
    try:
        v = get()
    except NameError:
        v = fallback
    if not isinstance(v, (float, int)) or isinstance(v, bool):
        raise ValueError("Numeric dimension required")
    if not low <= v <= high:
        raise ValueError("Outside study range")
    return float(v)


blank = mm(lambda: blank_d, 52, 30, 90)
size = mm(lambda: insert_d, 72, 56, 110)
height = mm(lambda: thickness, 4, 3, 9)
play = mm(lambda: radial_gap, 0.6, 0.2, 1.2)
clear = mm(lambda: key_gap, 0.4, 0.2, 0.8)
exit_span = mm(lambda: exit_w, 12, 8, 18)
hole = mm(lambda: hole_d, 4.2, 3, 6)

if blank + 2 * play + 8 > size:
    raise ValueError("Keep at least 4 mm of ring outside the opening")
if 2 * exit_span > blank:
    raise ValueError("Limit the exit to half the blank diameter")

r = size / 2
lead = r + 26
# The key is 3 mm wider than the frame exit. It rejects a half-turn.
# Its 4 mm root overlaps even the smallest ring at maximum key width.
tab_width = exit_span + 5


def axial_box(w, y1, y2):
    return (cq.Workplane("XY").box(w, y2 - y1, height + 2)
            .translate((0, (y1 + y2) / 2, height / 2)))


def bore(radius):
    return cq.Workplane("XY", origin=(0, 0, -1)).circle(radius).extrude(height + 2)


try:
    choice = target_part
except NameError:
    choice = "carrier"

if choice == "carrier":
    frame = (cq.Workplane("XY").box(size + 18, size + 50, height,
             centered=(True, True, False)).edges("|Z").fillet(8))
    # Subtract one continuous keyed aperture across the entire thickness.
    aperture = bore(r + clear).union(axial_box(tab_width + 2 * clear, -r - 4 - clear, 0))
    aperture = aperture.union(axial_box(exit_span + 2, 0, lead))
    centers = [(i * (r - 9), j * (r + 17)) for i in (-1, 1) for j in (-1, 1)]
    ports = (cq.Workplane("XY", origin=(0, 0, -1)).pushPoints(centers)
             .circle(hole / 2).extrude(height + 2))
    result = frame.cut(aperture).cut(ports)
elif choice == "insert":
    disc = cq.Workplane("XY").circle(r).extrude(height)
    tab = (cq.Workplane("XY").box(tab_width, 8, height, centered=(True, True, False))
           .translate((0, -r, 0)))
    relief = bore(blank / 2 + play).union(axial_box(exit_span, 0, lead))
    result = disc.union(tab).cut(relief)
else:
    raise ValueError("Choose carrier or insert")
