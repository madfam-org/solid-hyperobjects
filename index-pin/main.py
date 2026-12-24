"""
Index Pin — Yantra4D Hyperobject Cartridge (CadQuery / B-Rep).

A pull pin: the loose half of a pin-and-hole adjustment. The shank passes
through a guide and into one of a row of holes, a collar stops it at the right
depth, and a grip lets a hand pull it out again. The Common Denominator
Geometry is the shank every such pin shares: its diameter, the fit it leaves in
the hole and the length it engages.

Parts (dispatched via `target_part`):
  * "pull_pin" — shank, collar and a round knob with a waist for the fingers;
                 optionally a cross hole in the knob for a lanyard or a ring.
  * "tee_pin"  — the same shank and collar under a T-handle, for a pin that is
                 pulled against friction or with a gloved hand.
  * "plunger_body", "plunger_pin", "plunger_knob" — a spring pull pin that stays
                 on the machine: a threaded body, the pin that slides in it with
                 its collar inside the body's chamber, and the knob that screws
                 on the pin's stem. The spring and the cap that closes the
                 chamber are bought. Optionally a rest position (`rest`):
                 two bought dowels, pressed into the knob, drop into two holes
                 in the body; pulled and turned a quarter they stand on its top
                 and hold the pin back.

Either loose pin can carry a cross hole near the tip for a spring clip, which keeps a
pin that passes right through from working out.

Frame: the pin axis is Z. The underside of the collar is Z = 0; the shank runs
down to Z = -engage_l and the grip stands above the collar. The plunger is drawn
assembled, with the pin home: Z = 0 is the seat of the body, the face under its
hexagon or flats that stands on the machine; the thread runs down to
Z = -thread_l, the pin reaches engage_l further, and the knob is at the top.

Construction: the shank, the collar and the grip are ONE profile revolved about
the axis, so no two coaxial cylinders are ever fused. The T-handle is a bar
across the top of the stem, which ends inside it. Cross holes are cut through.
The plunger's three parts are one revolved profile each, bores included; the
wrench flats are cut. Threads are drawn as plain cylinders: the body's and the
stem's at their nominal diameter, the hole in the knob at its tapping size.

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


PIN_D = float(PARAM(lambda: pin_d, 10.0))
FIT = float(PARAM(lambda: fit, 0.2))
ENGAGE_L = float(PARAM(lambda: engage_l, 30.0))
TIP_CHAMFER = float(PARAM(lambda: tip_chamfer, 1.0))
COLLAR_D = float(PARAM(lambda: collar_d, 18.0))
COLLAR_T = float(PARAM(lambda: collar_t, 4.0))
GRIP_D = float(PARAM(lambda: grip_d, 26.0))
GRIP_H = float(PARAM(lambda: grip_h, 22.0))
LANYARD = as_bool(PARAM(lambda: lanyard, False))
LANYARD_D = float(PARAM(lambda: lanyard_d, 3.0))
HANDLE_L = float(PARAM(lambda: handle_l, 60.0))
HANDLE_D = float(PARAM(lambda: handle_d, 12.0))
HANDLE_RISE = float(PARAM(lambda: handle_rise, 16.0))
CLIP_HOLE = as_bool(PARAM(lambda: clip_hole, False))
CLIP_D = float(PARAM(lambda: clip_d, 2.0))
CLIP_OFFSET = float(PARAM(lambda: clip_offset, 6.0))
THREAD_D = float(PARAM(lambda: thread_d, 0.0))
THREAD_L = float(PARAM(lambda: thread_l, 20.0))
BARREL_D = float(PARAM(lambda: barrel_d, 0.0))
BARREL_L = float(PARAM(lambda: barrel_l, 0.0))
BARREL_AF = float(PARAM(lambda: barrel_af, 0.0))
BARREL_FLATS = int(round(float(PARAM(lambda: barrel_flats, "6"))))
CHAMBER_D = float(PARAM(lambda: chamber_d, 0.0))
CHAMBER_L = float(PARAM(lambda: chamber_l, 0.0))
SHOULDER_D = float(PARAM(lambda: shoulder_d, 0.0))
SPRING_SOLID = float(PARAM(lambda: spring_solid, 10.0))
STEM_D = float(PARAM(lambda: stem_d, 6.0))
STEM_L = float(PARAM(lambda: stem_l, 5.0))
REST = as_bool(PARAM(lambda: rest, False))
REST_PIN_D = float(PARAM(lambda: rest_pin_d, 4.0))
REST_R = float(PARAM(lambda: rest_r, 0.0))
PART = str(PARAM(lambda: target_part, "pull_pin"))

EPS = 1.0                                   # through-cut overshoot
RP = max(1.0, (PIN_D - FIT) / 2.0)          # shank radius: the nominal hole less the fit
RC = max(COLLAR_D / 2.0, RP + 0.5)          # the collar always stands proud of the shank
CHAMFER = min(max(TIP_CHAMFER, 0.0), RP - 0.5)

# The plunger. 0 in the manifest asks for the size that follows from the pin.
THREAD = THREAD_D or PIN_D + 6.0
SHOULDER = SHOULDER_D or COLLAR_D           # the pin's collar, which runs in the chamber
CHAMBER = CHAMBER_D or SHOULDER + 1.0
DEPTH = CHAMBER_L or COLLAR_T + SPRING_SOLID + ENGAGE_L + 2.0       # leaves engage_l + 2 of travel
REST_WALL = REST_PIN_D / 2.0 + 1.4          # from the centre of a dowel's hole in the body to 1.2 mm past its edge
ROOM = max(CHAMBER + 4.0 * REST_WALL, 2.0 * (REST_R + REST_WALL)) if REST else 0.0     # across the flats, for the dowels
FLATS = BARREL_AF or (BARREL_D / 1.1 if BARREL_D else max(CHAMBER + 5.0, THREAD + 4.0, ROOM))
BARREL = BARREL_D or 1.1 * FLATS
HEIGHT = BARREL_L or DEPTH + 3.0
FLOOR = HEIGHT - DEPTH                      # the chamber's floor, where the collar rests when the pin is home
KNOB_Z = HEIGHT + STEM_L                    # underside of the knob
SCREW_L = 1.5 * STEM_D                      # length of stem inside the knob
REST_AT = REST_R or (CHAMBER + BARREL) / 4.0            # midway between the chamber and the corner of the body
TAP = 0.85 * STEM_D                         # tapping size of a coarse thread, M5 to M16, to 0.1 mm or so


def revolve_z(profile):
    """Revolve a closed (radius, z) profile about the pin axis."""
    body = cq.Workplane("XY").polyline(profile).close().revolve(360.0, (0, 0, 0), (0, 1, 0))
    return body.rotate((0, 0, 0), (1, 0, 0), 90)      # the profile's Y becomes Z


def cross_hole(d, z, length):
    """A hole along X through the axis at height z."""
    return (cq.Workplane("YZ").circle(d / 2.0).extrude(length)
            .translate((-length / 2.0, 0, z)))


def rest_holes(d, z0, z1):
    """The two holes of the rest position, from z0 to z1, on opposite corners of the hexagon (where two flats leave the body whole)."""
    return (cq.Workplane("XY").pushPoints([(0.0, REST_AT), (0.0, -REST_AT)]).circle(d / 2.0)
            .extrude(z1 - z0).translate((0, 0, z0)))


def shank_profile(tip=-ENGAGE_L, under=0.0, rc=RC):
    """The shank and the collar, from the tip up to the top of the collar, as (radius, z)."""
    pts = [(0.0, tip)]
    if CHAMFER > 0.05:
        pts += [(RP - CHAMFER, tip), (RP, tip + CHAMFER)]
    else:
        pts.append((RP, tip))
    return pts + [(RP, under), (rc, under), (rc, under + COLLAR_T)]


def with_clip(body):
    if not CLIP_HOLE:
        return body
    z = -ENGAGE_L + min(max(CLIP_OFFSET, CLIP_D), ENGAGE_L - CLIP_D)
    return body.cut(cross_hole(CLIP_D, z, 2.0 * RP + 2.0 * EPS))


def build_pull_pin():
    rg = max(GRIP_D / 2.0, RP + 1.0)
    rn = max(RP, 0.55 * rg)                           # the waist the fingers hook under
    if abs(rn - RC) < 0.05:
        rn -= 0.5
    neck_h = 0.3 * GRIP_H
    flare = min(rg - rn, 0.3 * GRIP_H)
    top = COLLAR_T + GRIP_H
    pts = shank_profile() + [(rn, COLLAR_T), (rn, COLLAR_T + neck_h), (rg, COLLAR_T + neck_h + flare),
                             (rg, top), (0.0, top)]
    pin = revolve_z(pts)
    if LANYARD:
        head_mid = (COLLAR_T + neck_h + flare + top) / 2.0
        pin = pin.cut(cross_hole(LANYARD_D, head_mid, 2.0 * rg + 2.0 * EPS))
    return with_clip(pin)


def build_tee_pin():
    rh = HANDLE_D / 2.0
    rs = max(1.5, min(max(RP, 3.0), rh - 1.0))        # the stem ends inside the handle bar
    if abs(rs - RC) < 0.05:
        rs -= 0.5
    axis_z = COLLAR_T + max(HANDLE_RISE, rh + 1.0)
    pts = shank_profile() + [(rs, COLLAR_T), (rs, axis_z), (0.0, axis_z)]
    pin = revolve_z(pts)
    bar = (cq.Workplane("YZ").circle(rh).extrude(HANDLE_L).translate((-HANDLE_L / 2.0, 0, axis_z)))
    return with_clip(pin.union(bar))


def build_plunger_body():
    body = revolve_z([(PIN_D / 2.0, -THREAD_L), (THREAD / 2.0, -THREAD_L), (THREAD / 2.0, 0.0),
                      (BARREL / 2.0, 0.0), (BARREL / 2.0, HEIGHT), (CHAMBER / 2.0, HEIGHT),
                      (CHAMBER / 2.0, FLOOR), (PIN_D / 2.0, FLOOR)])
    n = 2 if BARREL_FLATS == 2 else 6
    beyond = (cq.Workplane("XY").box(BARREL, 2.0 * BARREL, HEIGHT + 2.0 * EPS)
              .translate(((FLATS + BARREL) / 2.0, 0, HEIGHT / 2.0)))
    for i in range(n):
        body = body.cut(beyond.rotate((0, 0, 0), (0, 0, 1), i * 360.0 / n))
    if REST:                                          # home, the dowels end 0.5 mm above the bottom of these
        body = body.cut(rest_holes(REST_PIN_D + 0.4, HEIGHT - ENGAGE_L - 1.5, HEIGHT + EPS))
    return body


def build_plunger_pin():
    rs, top = STEM_D / 2.0, KNOB_Z + SCREW_L
    return revolve_z(shank_profile(-THREAD_L - ENGAGE_L, FLOOR, SHOULDER / 2.0)
                     + [(rs, FLOOR + COLLAR_T), (rs, top), (0.0, top)])


def build_plunger_knob():
    rg = GRIP_D / 2.0
    rn = 0.55 * rg                                    # the same waist as the loose pin's knob
    neck_h = 0.3 * GRIP_H
    flare = min(rg - rn, 0.3 * GRIP_H)
    end = SCREW_L + 1.0                               # the hole is 1 mm deeper than the stem reaches
    if not REST:
        pts = [(TAP / 2.0, 0.0), (rn, 0.0), (rn, neck_h), (rg, neck_h + flare), (rg, GRIP_H),
               (0.0, GRIP_H), (0.0, end), (TAP / 2.0, end)]
        return revolve_z([(r, KNOB_Z + z) for r, z in pts])
    rd = max(REST_AT + REST_PIN_D / 2.0 + 2.0, rn + 1.0)          # a disc under the waist carries the two dowels
    disc = REST_PIN_D + 2.0
    pts = [(TAP / 2.0, 0.0), (rd, 0.0), (rd, disc), (rn, disc), (rn, disc + neck_h), (rg, disc + neck_h + flare),
           (rg, disc + GRIP_H), (0.0, disc + GRIP_H), (0.0, end), (TAP / 2.0, end)]
    knob = revolve_z([(r, KNOB_Z + z) for r, z in pts])
    return knob.cut(rest_holes(REST_PIN_D, KNOB_Z - EPS, KNOB_Z + REST_PIN_D))


BUILDERS = {"pull_pin": build_pull_pin, "tee_pin": build_tee_pin, "plunger_body": build_plunger_body,
            "plunger_pin": build_plunger_pin, "plunger_knob": build_plunger_knob}
result = BUILDERS.get(PART, build_pull_pin)()
