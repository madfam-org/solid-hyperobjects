"""CERN-OHL-W-2.0. Four parallel guides in two collinear pairs, millimetres."""
import cadquery as cq


def param(getter, default, low, high):
    try:
        value = getter()
    except NameError:
        value = default
    if type(value) not in (int, float) or not low <= value <= high or value % 1:
        raise ValueError('Off-grid value')
    return value


try:
    requested = target_part
except NameError:
    requested = 'all'
if requested not in ('all', 'bridge'):
    raise ValueError('Unknown part')
P = param(lambda: pitch, 12, 12, 40)
W = param(lambda: breadth, 44, 36, 70)
T = param(lambda: thickness, 12, 8, 22)
B = param(lambda: bore_tenths, 82, 62, 92) / 10
L = 3 * P + 32
plate = cq.Workplane('XY').box(L, W, T, centered=(True, True, False)).edges('|Z').fillet(4)
guides = [(i * P / 2, 0) for i in (-3, -1, 1, 3)]
holes = [(x * (L/2 - 8), y * (W/2 - 10)) for x in (-1, 1) for y in (-1, 1)]
body = plate.faces('>Z').workplane().pushPoints(guides).hole(B)
body = body.faces('>Z').workplane().pushPoints(holes).hole(5.5)
result = body.faces('>Z').workplane().center(0, W/2).hole(5)
