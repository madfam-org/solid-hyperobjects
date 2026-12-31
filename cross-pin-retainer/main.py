"""Twin-stud retaining concept for a removable test plate.

One stud and one sliding rod, in mm. Place a second identical stud at +Y
by the row pitch. Origin on the first stud axis under the head. The lock
is geometric only while the rod remains inserted. No ratings or detent.
"""
import cadquery as cq


def dim(read, default, low, high):
    try:
        x = read()
    except NameError:
        x = default
    if not isinstance(x, (float, int)) or isinstance(x, bool):
        raise ValueError("Numeric dimensions required")
    if not low <= x <= high:
        raise ValueError("Out of study range")
    return float(x)


stem = dim(lambda: stud_d, 6, 4, 12)
cap = dim(lambda: head_d, 13, 8, 26)
stack = dim(lambda: stack_h, 19, 8, 55)
wire = dim(lambda: rod_d, 2.4, 1.2, 6)
clear = dim(lambda: cross_gap, 0.2, 0.1, 0.5)
play = dim(lambda: under_gap, 1, 0.5, 3)
pitch = dim(lambda: pitch_y, 70, 25, 180)
reach = dim(lambda: tail, 48, 15, 100)

if cap < stem + 4:
    raise ValueError("Increase the head diameter")
if wire + 2 * clear + 2 > stem + 0.000001:
    raise ValueError("Preserve 1 mm on each side of the cross bore")

# The nominal top of the rod sits 'play' below the receiver underside.
axis = -stack - play - wire / 2
tip = axis - wire / 2 - clear - 2
try:
    choice = target_part
except NameError:
    choice = "stud"

if choice == "stud":
    shaft = cq.Workplane("XY", origin=(0, 0, tip)).circle(stem / 2).extrude(1 - tip)
    head = cq.Workplane("XY").circle(cap / 2).extrude(3)
    drill = cq.Workplane("XZ", origin=(0, stem, axis)).circle(wire / 2 + clear).extrude(2 * stem)
    # Surface mark runs parallel to the transverse bore for alignment.
    mark = cq.Workplane("XY").box(1, cap + 2, 2).translate((0, 0, 3.25))
    result = shaft.union(head).cut(drill).cut(mark)
elif choice == "rod":
    # XZ normal points along -Y. The free tip ends 8 mm before the first stud.
    y = pitch + reach
    shaft = cq.Workplane("XZ", origin=(0, y + 1, axis)).circle(wire / 2).extrude(y + 9)
    thumb = cq.Workplane("XZ", origin=(0, y + 12, axis)).circle(5).extrude(12)
    result = shaft.union(thumb)
else:
    raise ValueError("Choose stud or rod")
