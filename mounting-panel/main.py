"""
Mounting Panel — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A flat rectangular panel that carries one or two devices and is screwed down
along its two long edges: a back plate for a cabinet, a shelf over an opening,
an equipment plate. The Common Denominator Geometry is what it carries and what
it stands on: the hole pattern of each device and the two rows of screws.

Part (dispatched via `target_part`):
  * "panel" — the plate, with a row of holes near its rear edge and one near its
              front edge, up to two rectangular patterns of device holes and,
              optionally, rows of ventilation slots.

Frame: the panel stands on Z = 0, centred on the origin, its width along X and
its depth along Y. The rear edge is toward -Y. Devices stand on top.

Construction: the outline, every hole and every slot are wires of ONE sketch,
extruded once, so there is no boolean and no sealed void.

Sandbox contract (apps/api/services/engine/cq_runner.py):
  - `cq` and `math` are pre-injected globals.
  - Manifest parameters are injected as BARE globals; read them through PARAM()
    so the script also runs standalone with any subset of them.
  - Assign the final solid to a top-level name `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """Return an injected global if present, else the default."""
    try:
        v = getter()
        return default if v is None else v
    except Exception:
        return default


def as_bool(v):
    return str(v).strip().lower() in ("1", "true", "yes", "on")


PANEL_W = float(PARAM(lambda: panel_w, 300.0))
PANEL_D = float(PARAM(lambda: panel_d, 150.0))
PANEL_T = float(PARAM(lambda: panel_t, 3.0))
CORNER_R = float(PARAM(lambda: corner_r, 6.0))
REAR_HOLES = int(round(float(PARAM(lambda: rear_holes, 3))))
REAR_INSET = float(PARAM(lambda: rear_inset, 10.0))
REAR_PITCH = float(PARAM(lambda: rear_pitch, 0.0))
FRONT_HOLES = int(round(float(PARAM(lambda: front_holes, 3))))
FRONT_INSET = float(PARAM(lambda: front_inset, 10.0))
FRONT_PITCH = float(PARAM(lambda: front_pitch, 0.0))
EDGE_HOLE_D = float(PARAM(lambda: edge_hole_d, 4.5))
DEVICES = int(round(float(PARAM(lambda: devices, 1))))
DEV_A = tuple(float(v) for v in (PARAM(lambda: dev_a_x, 0.0), PARAM(lambda: dev_a_y, 0.0), PARAM(lambda: dev_a_px, 100.0),
                                 PARAM(lambda: dev_a_py, 60.0), PARAM(lambda: dev_a_d, 4.5)))
DEV_B = tuple(float(v) for v in (PARAM(lambda: dev_b_x, 105.0), PARAM(lambda: dev_b_y, 0.0), PARAM(lambda: dev_b_px, 50.0),
                                 PARAM(lambda: dev_b_py, 60.0), PARAM(lambda: dev_b_d, 4.5)))
VENTS = as_bool(PARAM(lambda: vents, False))
VENT_W = float(PARAM(lambda: vent_w, 6.0))
VENT_L = float(PARAM(lambda: vent_l, 30.0))
PART = str(PARAM(lambda: target_part, "panel"))

LAND = 3.0                                  # panel left between a slot and a hole, a device or an edge
MOST_COLS, MOST_ROWS = 40, 8                # a large panel spreads its slots instead of adding more


def row_points(count, inset, pitch, y):
    """A row along X, centred. Without a pitch the end holes sit `inset` from the short edges, too."""
    if count < 2:
        return [(0.0, y)] * count
    step = pitch if pitch > 0.0 else (PANEL_W - 2.0 * inset) / (count - 1)
    return [((i - (count - 1) / 2.0) * step, y) for i in range(count)]


def pattern_points(device):
    """The corners of the device's rectangle; a pitch of 0 folds it into a line, or a point."""
    x, y, px, py, _ = device
    return sorted({(x + sx * px / 2.0, y + sy * py / 2.0) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)})


def spread(length, size, least_gap, most):
    """Centres of as many `size` long items as fit in `length`, `least_gap` apart at least, spread to fill it."""
    n = min(most, int((length + least_gap + 1e-6) // (size + least_gap)))
    if n < 2:
        return [0.0] * max(n, 0)
    step = (length - size) / (n - 1)
    return [(i - (n - 1) / 2.0) * step for i in range(n)]


def vent_points(patterns):
    """Slot centres between the two rows, leaving out every slot that would reach under a device."""
    rear = -PANEL_D / 2.0 + (REAR_INSET + EDGE_HOLE_D / 2.0 if REAR_HOLES else 0.0) + LAND
    front = PANEL_D / 2.0 - (FRONT_INSET + EDGE_HOLE_D / 2.0 if FRONT_HOLES else 0.0) - LAND
    width = PANEL_W - 2.0 * max(LAND, CORNER_R)
    points = []
    for x in spread(width, VENT_W, max(4.0, VENT_W), MOST_COLS):
        for y in spread(front - rear, VENT_L, 6.0, MOST_ROWS):
            y += (rear + front) / 2.0
            if all(abs(x - dx) >= (px + d + VENT_W) / 2.0 + LAND or abs(y - dy) >= (py + d + VENT_L) / 2.0 + LAND
                   for dx, dy, px, py, d in patterns):
                points.append((x, y))
    return points


def outline():
    w, d, r = PANEL_W / 2.0, PANEL_D / 2.0, CORNER_R
    if r < 0.05:
        return cq.Workplane("XY").rect(PANEL_W, PANEL_D)
    k = r * (1.0 - math.sqrt(0.5))           # from the sharp corner to the middle of the arc, along each axis
    return (cq.Workplane("XY").moveTo(-w + r, -d).lineTo(w - r, -d).threePointArc((w - k, -d + k), (w, -d + r))
            .lineTo(w, d - r).threePointArc((w - k, d - k), (w - r, d))
            .lineTo(-w + r, d).threePointArc((-w + k, d - k), (-w, d - r))
            .lineTo(-w, -d + r).threePointArc((-w + k, -d + k), (-w + r, -d)).close())


def build_panel():
    panel = outline()
    rows = (row_points(REAR_HOLES, REAR_INSET, REAR_PITCH, -PANEL_D / 2.0 + REAR_INSET)
            + row_points(FRONT_HOLES, FRONT_INSET, FRONT_PITCH, PANEL_D / 2.0 - FRONT_INSET))
    patterns = [DEV_A, DEV_B][:max(0, min(DEVICES, 2))]
    if rows:
        panel = panel.pushPoints(rows).circle(EDGE_HOLE_D / 2.0)
    for device in patterns:
        panel = panel.pushPoints(pattern_points(device)).circle(device[4] / 2.0)
    slots = vent_points(patterns) if VENTS else []
    if slots:
        panel = panel.pushPoints(slots).slot2D(VENT_L, VENT_W, 90.0)
    return panel.extrude(PANEL_T)


BUILDERS = {"panel": build_panel}
result = BUILDERS.get(PART, build_panel)()
