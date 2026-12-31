"""One open groove and one loose edge seat, built flat in millimetres.

XY is a section normal to the edge. X points outward, Y up the edge.
The seat's top contact is Y=0 and the nominal edge is X=0.
Z=0 is the print base. Positive Z is the open side of the groove.
"""
import cadquery as cq


def dimension(get, fallback, low, high):
    try:
        value = get()
    except NameError:
        value = fallback
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise ValueError("Numeric millimetres required")
    if not low <= value <= high:
        raise ValueError("Dimension outside the study range")
    return float(value)


stock = dimension(lambda: edge_t, 24, 8, 65)
diameter = dimension(lambda: cable_dia, 5, 2, 12)
margin = dimension(lambda: clearance, 0.6, 0.3, 1.5)
slack = dimension(lambda: fit, 1.2, 0.4, 3)
radius = dimension(lambda: bend_radius, 18, 10, 40)
arm = dimension(lambda: reach, 38, 20, 90)
skin = dimension(lambda: wall, 2.4, 1.6, 4)
half = diameter / 2 + margin
if radius < half + slack + skin:
    raise ValueError("Bend leaves too little wall at the rear of the seat")

# Nested D profiles share bend centers at (0, 0) and (0, -opening).
# Extend each cutting tool beyond both free ends to keep the groove open.
opening = stock + slack
depth = skin + 2 * half


def rounded_back(extent, lead, z, thickness):
    return (cq.Workplane("XY")
            .box(lead + extent, opening + 2 * extent, thickness,
                 centered=(False, False, False))
            .translate((-lead, -opening - extent, z))
            .edges("|Z and >X").fillet(extent))


outside = rounded_back(radius + half + skin, arm, 0, depth)
opening_tool = (cq.Workplane("XY")
                .box(arm + slack + 1, opening, depth + 2, centered=(False, False, False))
                .translate((-arm - 1, -opening, -1)))
channel_outer = rounded_back(radius + half, arm + 1, skin, depth)
channel_inner = rounded_back(radius - half, arm + 2, skin - 1, depth + 2)
channel = channel_outer.cut(channel_inner)
result = outside.cut(opening_tool).cut(channel)
