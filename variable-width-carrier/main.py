"""One flat plate and one independently removable front stop.

Millimetres in assembly coordinates. Plate underside center is the origin,
the front is negative Y. The stop's two pins locate it without locking.
"""
import cadquery as cq


def dim(read, default, low, high):
    try:
        x = read()
    except NameError:
        x = default
    if not isinstance(x, (int, float)) or isinstance(x, bool):
        raise ValueError("Numeric dimensions only")
    if not low <= x <= high:
        raise ValueError("Outside the study interval")
    return float(x)


w = dim(lambda: plate_w, 140, 80, 340)
d = dim(lambda: plate_d, 170, 110, 260)
t = dim(lambda: plate_t, 7, 5, 12)
span = dim(lambda: object_depth, 110, 36, 230)
gap = dim(lambda: stop_gap, 2, 1, 8)
h = dim(lambda: stop_height, 10, 6, 20)
sx = dim(lambda: pitch_x, 64, 30, 260)
sy = dim(lambda: pitch_y, 90, 50, 210)
bore = dim(lambda: hole_d, 4, 3, 6)

# Constant 8 mm stop depth and 4 mm engagement below the top face.
stop = span / 2 + gap + 4
peg = w / 2 - 14
offset = stop - sy / 2
if 2 * stop + 12 > d:
    raise ValueError("Stop too close to the front edge")
if sx + 30 > w or sy + 24 > d:
    raise ValueError("Mounting pattern outside the plate margins")
if offset * offset < 25:
    raise ValueError("Stop crosses the mounting row")
if (peg - sx / 2) ** 2 + offset ** 2 < 100:
    raise ValueError("Keep locator pins away from mounting holes")

try:
    choice = target_part
except NameError:
    choice = "plate"


def holes(centers, radius, z, height):
    return cq.Workplane("XY", origin=(0, 0, z)).pushPoints(centers).circle(radius).extrude(height)


pins = [(-peg, -stop), (peg, -stop)]
if choice == "plate":
    sheet = (cq.Workplane("XY").box(w, d, t, centered=(True, True, False))
             .edges("|Z").fillet(9))
    pattern = [(i * sx / 2, j * sy / 2) for i in (-1, 1) for j in (-1, 1)]
    result = sheet.cut(holes(pattern, bore / 2, -1, t + 2)).cut(holes(pins, 3, -1, t + 2))
elif choice == "heel":
    stop_bar = (cq.Workplane("XY", origin=(0, -stop, t))
                .box(w - 8, 8, h, centered=(True, True, False)).edges("|Z").fillet(3))
    # When the bar approaches the front mounting row, expose the bore centers.
    # An open relief is only a geometric reservation for future hardware.
    if offset * offset < 81:
        access = [(-sx / 2, -sy / 2), (sx / 2, -sy / 2)]
        stop_bar = stop_bar.cut(holes(access, 5, t - 1, h + 2))
    result = stop_bar.union(holes(pins, 2.5, t - 4, 5))
else:
    raise ValueError("Choose plate or heel")
