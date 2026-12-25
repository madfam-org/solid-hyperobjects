"""
Tone-Hole Pipe — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A straight or tapered bore with finger holes: the body of a whistle, a recorder or a flute,
in one piece or in two joints. The hole places are calculated, not copied.

Frame shared by the wind parts: the bore runs along +x from the end that is blown and x = 0 is
the sounding edge. The holes face +z; a thumb hole faces -z. The body starts at `head_length`,
with a tenon that goes back into the head. Hole 1 is the one nearest the foot.

The sound model (docs/README.md names the sources and the limits):
  * every note asks for an air column c / (top_end x f), shortened by the drag of the wall;
  * an open hole acts as a short side pipe of length wall + end corrections. In parallel with
    the pipe beyond it, it ends the column: D^2 - D d - h d = 0, D from the hole to the end of
    the note below, d between the two notes, h = side length x (bore / hole)^2;
  * a closed hole adds its small volume, weighed by the pressure there;
  * a hole the hand cannot reach moves up the pipe and shrinks until it gives the same note.
Roots are taken by a few fixed steps (Halley, Newton) so that the node graph, whose formulas
have no roots, gives the same solid. The two are compared by `y4d-spec --parity`.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
"""

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


lowest_note = float(PARAM(lambda: lowest_note, 74))
scale = int(float(PARAM(lambda: scale, "0")))
pitch_a4 = float(PARAM(lambda: pitch_a4, 440.0))
air_temperature = float(PARAM(lambda: air_temperature, 20.0))
top_end = float(PARAM(lambda: top_end, "2"))
top_correction = float(PARAM(lambda: top_correction, 14.0))
bore = float(PARAM(lambda: bore, 12.7))
bore_foot = float(PARAM(lambda: bore_foot, 12.7))
wall = float(PARAM(lambda: wall, 3.0))
hole_count = int(PARAM(lambda: hole_count, 6))
hole_diameter = float(PARAM(lambda: hole_diameter, 8.0))
finger_reach = float(PARAM(lambda: finger_reach, 30.0))
finger_width = float(PARAM(lambda: finger_width, 16.0))
lower_hand = int(PARAM(lambda: lower_hand, 3))
thumb_hole = str(PARAM(lambda: thumb_hole, False)).lower() in ("true", "1")
hole_undersize = float(PARAM(lambda: hole_undersize, 0.4))
foot_extra = float(PARAM(lambda: foot_extra, 1.0))
head_length = float(PARAM(lambda: head_length, 40.0))
joint_length = float(PARAM(lambda: joint_length, 14.0))
joint_clearance = float(PARAM(lambda: joint_clearance, 0.2))
groove_depth = float(PARAM(lambda: groove_depth, 0.4))
part = str(PARAM(lambda: target_part, "pipe"))

N = 8
SCALES = ((2, 4, 5, 7, 9, 11, 12, 14), (2, 3, 5, 7, 8, 10, 12, 14),
          (2, 4, 7, 9, 12, 14, 16, 19), (3, 5, 7, 10, 12, 15, 17, 19))


def side(r):
    """End corrections of an open hole in units of the bore radius over the hole ratio r."""
    return 1.64 - r * (0.068 + r * (1.09 - r * (1.27 - 0.684 * r)))


def halley(s, square):
    """One step toward the square root."""
    return s * (s * s + 3.0 * square) / (3.0 * s * s + square)


def within_reach(free):
    """Move holes up the pipe, never down: first a finger's width apart, then within reach."""
    x = list(free)
    for i in range(2, N + 1):
        gap = 0.0 if thumb_hole and hole_count == i else finger_width
        x[i] = min(x[i], x[i - 1] - gap)
    for i in range(N - 1, 0, -1):
        if i < hole_count and i != lower_hand:
            x[i] = min(x[i], x[i + 1] + finger_reach)
    return x


# The air column of every note, all lengths in millimetres from the acoustic top.
lowest_hz = pitch_a4 * 2.0 ** ((lowest_note - 69.0) / 12.0)
air_column = (343200.0 + 585.0 * (air_temperature - 20.0)) / (top_end * lowest_hz)
mean_radius = (bore + bore_foot) / 4.0
wall_drag = 1.045 / (0.6465 * mean_radius * halley((lowest_hz + 400.0) / 40.0, lowest_hz))
column = [air_column / (1.0 + wall_drag)]
for steps in SCALES[scale]:
    q = 2.0 ** (-steps / 12.0)
    column.append(air_column * q / (1.0 + wall_drag * (1.0 + 3.0 * q) / (3.0 + q)))

# First pass, on a straight bore: where the holes fall and how much air they hold when closed.
ratio = min(hole_diameter / (2.0 * mean_radius), 0.8)
chimney = wall + mean_radius * ratio * side(ratio)
lift = chimney / ratio ** 2
near = [0.0]
for i in range(1, N + 1):
    d = column[i - 1] - column[i]
    m = d + 2.0 * lift
    near.append(column[i - 1] - (d + m * (m * m - 3 * lift * lift) / (m * m - lift * lift)) / 2)
near = within_reach(near)
area = [0.0] + [
    chimney * (column[i - 1] - column[i]) / ((column[i - 1] - near[i]) * (column[i] - near[i]))
    if i <= hole_count else 0.0 for i in range(1, N + 1)]
swell = wall + mean_radius * ratio * ratio / 8.0
shrink = mean_radius * ratio * (0.37 - 0.087 * ratio)
WAVE = (0.2669, 3.2590, -3.8227) if top_end == 2 else (1.5847, -2.7630, 1.1436)
end = []
for i in range(N + 1):
    held = 0.0
    for j in range(i + 1, N + 1):
        u = near[j] / column[i]
        pressure = WAVE[0] + WAVE[1] * u + WAVE[2] * u * u
        held += area[j] * ((swell + shrink) * pressure - shrink)
    end.append(column[i] - held)

# Second pass, on the real bore: the place and the size of every hole.
tip = end[0] - 0.30665 * bore_foot
taper = (bore_foot - bore) / (2.0 * (tip - top_correction))
free, radius, big, stiff = [0.0], [0.0], [0.0], [0.0]
for i in range(1, N + 1):
    d = end[i - 1] - end[i]
    a = bore / 2.0 + taper * (near[i] - top_correction)
    b = min(hole_diameter / (2.0 * a), 0.8)
    k = 13.159 * d / (top_end * column[i]) ** 2
    h = 1.0 / (b * b / (wall + a * b * side(b)) - k)
    square = d * d + 4.0 * d * h
    free.append(end[i - 1] - (d + halley(halley(d + 2.0 * h, square), square)) / 2.0)
    radius.append(a)
    big.append(b)
    stiff.append(k)
place = within_reach(free)
hole = [0.0]
for i in range(1, N + 1):
    d, a, b = end[i - 1] - end[i], radius[i], big[i]
    need = 1.0 / (d / ((end[i - 1] - place[i]) * (end[i] - place[i])) + stiff[i])
    z = (wall + 1.35 * a * b) / (b * b * need)
    r = b * (1.0 + 3.0 * z) / (3.0 + z)
    for _ in range(2):
        r -= (need * r * r - wall - a * r * side(r)) / (
            2.0 * need * r - a * (1.64 - r * (0.136 + r * (3.27 - r * (5.08 - 3.42 * r)))))
    hole.append(a * r)

# The solid. From here on x is the model's own: 0 at the sounding edge.
x = [0.0] + [p - top_correction for p in place[1:]]
foot = tip - top_correction + foot_extra


def inner(at):
    return bore / 2.0 + taper * at


def tenon(shoulder):
    """The outline of a tenon that ends at `shoulder`, and its radius."""
    start = shoulder - joint_length + joint_clearance
    r = max(inner(start), inner(shoulder)) + wall / 2.0
    g1, g2 = shoulder - joint_length * 0.65, shoulder - joint_length * 0.35
    return [(start, inner(start)), (start, r), (g1, r), (g1, r - groove_depth),
            (g2, r - groove_depth), (g2, r), (shoulder, r), (shoulder, inner(shoulder) + wall)], r


def turned(points):
    return cq.Workplane("XY").polyline(points).close().revolve(360.0, (0, 0), (1, 0))


if lower_hand < hole_count:
    split = (x[lower_hand] + x[lower_hand + 1] + joint_length) / 2.0
else:
    split = (head_length + foot) / 2.0
top_outline = tenon(head_length)[0]
foot_outline = [(foot, inner(foot) + wall), (foot, inner(foot))]
low_outline, low_r = tenon(split)
if part == "upper_joint":
    floor = split - joint_length
    socket = low_r + joint_clearance
    ring = socket + wall
    result = turned(top_outline + [
        (floor - 1.0 - wall, inner(floor - 1.0 - wall) + wall), (floor - 1.0, ring), (split, ring),
        (split, socket), (floor, socket), (floor, inner(floor))])
elif part == "lower_joint":
    result = turned(low_outline + foot_outline)
else:
    result = turned(top_outline + foot_outline)
for i in range(1, hole_count + 1):
    face = -30.0 if thumb_hole and i == hole_count else 30.0
    result = result.cut(cq.Workplane("XY").cylinder(60.0, hole[i] - hole_undersize / 2.0)
                        .translate((x[i], 0, face)))
