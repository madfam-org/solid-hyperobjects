"""Loose flanged insert for a straight circular socket. Units mm, Z up.

The bottom face is at Z0. The underside of the flange bears on the socket
rim. Two opposed full-depth cuts across the upper wall expose the vessel.
"""
import cadquery as cq


def dim(read, default, low, high):
    try:
        x = read()
    except NameError:
        x = default
    if isinstance(x, bool) or not isinstance(x, (float, int)) or not low <= x <= high:
        raise ValueError("Dimension outside the flanged insert range")
    return float(x)


vessel = dim(lambda: inner_dia, 66, 30, 110)
holder = dim(lambda: outer_dia, 90, 40, 130)
minimum = dim(lambda: wall, 3, 1.2, 8)
floor_h = dim(lambda: base_th, 3, 1, 10)
clearance = dim(lambda: liner_clear, 1, 0.2, 2)
seat = dim(lambda: seat_h, 18, 10, 50)
overhang = dim(lambda: flange_out, 7, 3, 15)
ring_h = dim(lambda: flange_th, 4, 2, 10)
web = dim(lambda: lip_web, 6, 2, 35)
thumb = dim(lambda: thumb_r, 10, 4, 14)

# Match the family constraint and independently check both actual fits.
if holder < vessel + 2 * minimum + 2:
    raise ValueError("Increase holder diameter for the selected wall")
outer = (holder - clearance) / 2
bore = (vessel + clearance) / 2
if outer - bore < minimum - 0.000001:
    raise ValueError("Reduce clearance to preserve the minimum wall")

height = seat + ring_h + web + thumb
body = cq.Workplane("XY").circle(outer).extrude(height)
rim = cq.Workplane("XY", origin=(0, 0, seat)).circle(outer + overhang).extrude(ring_h)
cavity = cq.Workplane("XY", origin=(0, 0, floor_h)).circle(bore).extrude(height)
relief = cq.Workplane("YZ", origin=(-holder, 0, height)).circle(thumb).extrude(2 * holder)
result = body.union(rim).cut(cavity).cut(relief)
