"""CERN-OHL-W-2.0. Signal row between two independent reference rows, millimetres."""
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
if requested not in ('all', 'plate'):
    raise ValueError('Unknown part')
P = param(lambda: pitch, 12, 10, 24)
R = param(lambda: offset, 64, 44, 86)
T = param(lambda: thickness, 12, 8, 20)
B = param(lambda: bore_tenths, 82, 52, 86) / 10
L = 3 * P + 48
W = 2 * R + 24
plate = cq.Workplane('XY').box(L, W, T, centered=(True, True, False)).edges('|Z').fillet(5)
guides = [(i * P / 2, 0) for i in (-3, -1, 1, 3)]
guides += [(x * (1.5 * P + 6), y * R) for x in (-1, 1) for y in (-1, 1)]
holes = [(x * (L/2 - 8), y * R) for x in (-1, 1) for y in (-1, 1)]
body = plate.faces('>Z').workplane().pushPoints(guides).hole(B)
body = body.faces('>Z').workplane().pushPoints(holes).hole(5.5)
for y in (-R/2, R/2):
    void = cq.Workplane('XY').box(L-26, R-26, T+2).edges('|Z').fillet(5)
    body = body.cut(void.translate((0,y,T/2)))
result = body.faces('>Z').workplane().center(0, W/2).hole(6)
