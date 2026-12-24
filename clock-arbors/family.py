"""
Clock arbors and click — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

What the wheels of a movement turn on, and what keeps its mainspring wound: arbors with a pivot at
each end and a collar for the wheel, a long one that passes through the plate to carry a hand, the
post of the minute wheel, and the ratchet wheel with its click and spring.

Parts:
  - train_arbor: between the plates, a pivot at each end
  - long_arbor: its lower pivot passes through the plate and carries a hand
  - minute_post: pressed in the plate; the minute wheel turns on it
  - ratchet_wheel: on the square of the barrel's arbor
  - click: lets the wheel turn one way only
  - click_spring: a blade that keeps the click in the teeth
  - click_post: pressed in the bridge

Model frame: millimetres, +z toward the back of the watch. The arbors stand on the lower plate's
upper face, z = 0. The post hangs under its plate, from z = 0 down. Ratchet wheel, click, spring
and click post share one frame: the barrel's axis at the origin and their lower faces at z = 0,
the click's nose on +x

This file, `family.py`, is the authored half; `main.py` is generated from it and
`commons-lib/hardware/` by `python3 tools/inline_parts.py --write clock-arbors`.

Sandbox contract: `cq` and `math` are pre-injected, manifest parameters arrive as bare
globals, and the solid is assigned to `result`.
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


target_part = str(PARAM(lambda: target_part, "train_arbor"))
between = float(PARAM(lambda: between, 26))
arbor_dia = float(PARAM(lambda: arbor_dia, 3))
pivot_dia = float(PARAM(lambda: pivot_dia, 1.8))
pivot_long = float(PARAM(lambda: pivot_long, 5))
collar_at = float(PARAM(lambda: collar_at, 8))
play = float(PARAM(lambda: play, 0.2))
through = float(PARAM(lambda: through, 24))
post_dia = float(PARAM(lambda: post_dia, 3))
post_long = float(PARAM(lambda: post_long, 9))
ratchet_teeth = int(PARAM(lambda: ratchet_teeth, 36))
module = float(PARAM(lambda: module, 1.4))
square = float(PARAM(lambda: square, 4.5))
thickness = float(PARAM(lambda: thickness, 3))

# inline-parts: clock_teeth clock_wheels

def blunt_outline(count):
    """A wheel that meets a pinion at a right angle: straight, slim teeth, as crown wheels have."""
    pitch, out = module * count / 2.0, []
    for k in range(count):
        for along, beyond in ((-0.6, -1.3), (-0.6, 0.0), (-0.2, 0.85), (0.2, 0.85), (0.6, 0.0), (0.6, -1.3)):
            out += turn([(pitch + beyond * module, along * module)], 360.0 * k / count)
    return out


COLLAR = arbor_dia + 2.0
FLANGE = 0.3 * arbor_dia + 0.5                # height of the collar
PITCH = module * ratchet_teeth / 2.0
WHEEL = blunt_outline(ratchet_teeth)
TIP = max(math.hypot(*p) for p in WHEEL)
STEP = 360.0 / ratchet_teeth
ARM = max(2.4 * module, 3.0)                  # width of the click's arm
DEEP = PITCH - 0.35 * module                  # how far in the nose reaches
LONG = max(0.62 * TIP, 7.0 * module)          # from the click's post to its nose
POST = 0.55 * ARM                             # diameter of the click's post
BOSS = POST + 1.1 * ARM
PIVOT = (max(TIP + 0.5 * ARM + 0.3 * module, 0.0), LONG)
NOSE = 0.42 * module                          # half the width of the nose where it meets the pitch circle
BACK = PIVOT[0] + 0.5 * ARM                   # outer side of the click
BLADE = max(0.8, 0.45 * module)
FOOT = (BACK + 2.7 * ARM, 0.35 * LONG)       # the spring's screw


def stepped(low, high):
    """An arbor whose lower pivot is `low` long."""
    z = -low
    return arbor([(pivot_dia, low + play), (arbor_dia, max(0.2, collar_at - FLANGE - play)), (COLLAR, FLANGE), (arbor_dia, between - play - max(collar_at, FLANGE + play + 0.2)), (pivot_dia, high + play)], z)


def train_arbor():
    return stepped(pivot_long, pivot_long)


def long_arbor():
    return stepped(through, pivot_long)


def minute_post():
    return disc(post_dia, post_long + pivot_long, -post_long).union(disc(post_dia + 2.0, 0.6, -0.6))


def ratchet_wheel():
    body = flat(turn(WHEEL, STEP / 2.0), thickness).union(disc(1.7 * square + 2.0, 1.2 * thickness))
    side = square + 0.5 * play
    return body.cut(cq.Workplane("XY").rect(side, side).extrude(2.0 * thickness))


def nose_points():
    """The nose lies in a space of the wheel. Its lower side is radial and holds; its upper side leans and slides."""
    root = TIP + 0.25 * module
    return [(DEEP, -NOSE), (DEEP, 0.5 * NOSE), (root, NOSE + 0.5 * (root - DEEP)), (root + 0.8 * ARM, 2.4 * module), (root + 0.8 * ARM, -NOSE - 0.3 * module), (root, -NOSE)]


def click():
    body = disc(BOSS, thickness, 0.0, *PIVOT).union(capsule(PIVOT, (PIVOT[0], 0.4 * module), ARM, thickness)).union(flat(nose_points(), thickness))
    return drill(body, POST + play, *PIVOT)


def click_spring():
    """A foot under its screw, and a blade that leans on the click's back near the nose."""
    lean = (BACK + 0.5 * BLADE + 0.05, 0.12 * LONG)
    far = (FOOT[0], FOOT[1] + 0.9 * LONG)
    near = (lean[0] + 0.55 * ARM, far[1] - 0.12 * LONG)
    body = disc(1.7 * ARM, thickness, 0.0, *FOOT).union(capsule(FOOT, far, 1.4 * BLADE, 0.8 * thickness))
    body = body.union(capsule(far, near, 1.4 * BLADE, 0.8 * thickness)).union(capsule(near, lean, BLADE, 0.8 * thickness))
    return drill(body, POST + play, *FOOT)


def click_post():
    """Its head keeps the click down."""
    return disc(POST, thickness + play + pivot_long, -pivot_long, *PIVOT).union(disc(0.9 * BOSS, 0.5 * thickness, thickness + play, *PIVOT))


MAKERS = {"train_arbor": train_arbor, "long_arbor": long_arbor, "minute_post": minute_post, "ratchet_wheel": ratchet_wheel, "click": click, "click_spring": click_spring, "click_post": click_post}
result = MAKERS.get(target_part, train_arbor)()
