"""Solar canopy head: a tilting post-top mount for a small framed solar panel. CadQuery.

Two lengths of standard PVC pipe and four printed parts make a small solar
canopy: a post (the pipe stands in the ground or a bucket of concrete), a cap
on its top with two hinge lugs, a hinge block that holds a cross-bar (a second
length of the same pipe) and tilts on one M6 bolt, and two end clamps that
slide along the cross-bar and hook over the ends of the panel's frame. The
panel rests on the clamps' shelves and is held at its edge border, clear of
the cells, the way rail end-clamps hold a module.

Parts, in one frame (mm; Z up; the panel tilts about X, its face turning
towards -Y, the south in the northern hemisphere; the origin is the centre of
the post's top):
  * "cap"         printed: sleeve on the post, two hinge lugs.      1 body
  * "hinge_block" printed: centre lug and the cross-bar saddle.     1 body
  * "clamps"      printed: the east and west end clamps.            2 bodies
  * "crossbar"    reference only, not printed: the cross-bar pipe.  1 body
  * "post"        reference only, not printed: the post pipe.       1 body
  * "panel"       reference only, not printed: the module.          1 body
Every printed part clears every other part and the references, so no two
bodies touch. The `tilt` animation walks the tilt from flat to 60 degrees.

Sandbox contract: `cq` and `math` are injected; parameters arrive as bare
globals, read through PARAM; the solid is assigned to `result`.
"""

import math

import cadquery as cq


def PARAM(getter, default):
    """An injected global if present, else the default."""
    try:
        value = getter()
        return default if value is None else value
    except Exception:
        return default


target_part = str(PARAM(lambda: target_part, "cap"))

tilt = float(PARAM(lambda: tilt, 20.0))             # degrees from flat
pipe_od = float(PARAM(lambda: pipe_od, 21.3))       # post and cross-bar
panel_l = float(PARAM(lambda: panel_l, 350.0))      # along the cross-bar
panel_w = float(PARAM(lambda: panel_w, 250.0))
frame_t = float(PARAM(lambda: frame_t, 25.0))       # the module's frame depth
fit = float(PARAM(lambda: fit, 0.3))                # radial clearance on pipes; gaps at the frame
bolt_d = float(PARAM(lambda: bolt_d, 6.0))          # hinge bolt
post_len = float(PARAM(lambda: post_len, 240.0))    # reference post shown

tilt = max(0.0, min(tilt, 60.0))
pipe_od = max(16.0, min(pipe_od, 34.0))
panel_l = max(200.0, min(panel_l, 700.0))
panel_w = max(150.0, min(panel_w, 550.0))
frame_t = max(15.0, min(frame_t, 40.0))
fit = max(0.1, min(fit, 0.8))
bolt_d = max(5.0, min(bolt_d, 8.0))
post_len = max(60.0, min(post_len, 600.0))

WALL = 3.0
R_T = pipe_od / 2.0 + fit + WALL       # outside radius of every pipe sleeve
CAP_DEPTH = 30.0
CAP_TOP = 2.0
LUG_T = 5.0
LUG_GAP = 12.0                         # between the cap's two lugs
LUG_R = 10.0                           # rounded lug ends about the hinge axis
H_AXIS = CAP_TOP + 13.0                # hinge axis above the post's top
D_SADDLE = R_T + LUG_R + 2.0           # hinge axis to the cross-bar's axis
E_PANEL = R_T + 2.0                    # cross-bar axis to the panel's back
SADDLE_L = 50.0
CLAMP_L = 24.0                         # a clamp's sleeve along the cross-bar
HOOK = 6.0                             # how far a hook reaches over the frame
WEB_W = 20.0
PIPE_WALL = 2.8                        # schedule-40 wall, for the references
GAP = 0.2                              # the reference panel floats this far above the shelves


def rod_x(x0, length, radius, y=0.0, z=0.0):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z).circle(radius).extrude(length)


def tilted(shape):
    """From the flat frame (hinge axis on X at the origin) into place."""
    return shape.rotate((0, 0, 0), (1, 0, 0), tilt).translate((0, 0, H_AXIS))


def cap():
    sleeve = (cq.Workplane("XY", origin=(0, 0, -CAP_DEPTH)).circle(R_T)
              .extrude(CAP_DEPTH + CAP_TOP))
    body = sleeve
    for side in (1, -1):
        x0 = side * (LUG_GAP / 2.0) + (0.0 if side > 0 else -LUG_T)
        plate = (cq.Workplane("XY", origin=(x0, 0, CAP_TOP - 0.5)).center(LUG_T / 2.0, 0)
                 .rect(LUG_T, 2.0 * LUG_R).extrude(H_AXIS - CAP_TOP + 0.5))
        end = rod_x(x0, LUG_T, LUG_R, 0.0, H_AXIS)
        body = body.union(plate).union(end)
    bore = (cq.Workplane("XY", origin=(0, 0, -CAP_DEPTH - 1.0)).circle(pipe_od / 2.0 + fit)
            .extrude(CAP_DEPTH + 1.0))
    bolt = rod_x(-LUG_GAP / 2.0 - LUG_T - 1.0, LUG_GAP + 2.0 * LUG_T + 2.0,
                 bolt_d / 2.0 + 0.2, 0.0, H_AXIS)
    return body.cut(bore).cut(bolt)


def hinge_block():
    half = LUG_GAP / 2.0 - 0.4
    lug = (rod_x(-half, 2.0 * half, LUG_R)
           .union(cq.Workplane("XY").rect(2.0 * half, 2.0 * LUG_R).extrude(D_SADDLE)))
    saddle = rod_x(-SADDLE_L / 2.0, SADDLE_L, R_T, 0.0, D_SADDLE)
    body = lug.union(saddle)
    body = body.cut(rod_x(-SADDLE_L, 2.0 * SADDLE_L, pipe_od / 2.0 + fit, 0.0, D_SADDLE))
    body = body.cut(rod_x(-half - 1.0, 2.0 * half + 2.0, bolt_d / 2.0 + 0.2))
    return tilted(body)


def clamp_east():
    x_end = panel_l / 2.0                 # the panel's east end
    x0 = x_end - 2.0 - CLAMP_L            # sleeve start
    z_back = D_SADDLE + E_PANEL           # the shelf: the panel's back rests here
    z_hook = z_back + GAP + frame_t + fit  # under the hook
    sleeve = rod_x(x0, CLAMP_L, R_T, 0.0, D_SADDLE)
    web = (cq.Workplane("XY", origin=(0, 0, D_SADDLE)).center((x0 + x_end + fit + 4.0) / 2.0, 0)
           .rect(x_end + fit + 4.0 - x0, WEB_W).extrude(E_PANEL))
    upright = (cq.Workplane("XY", origin=(0, 0, D_SADDLE)).center(x_end + fit + 2.0, 0)
               .rect(4.0, WEB_W).extrude(z_hook + 3.0 - D_SADDLE))
    hook = (cq.Workplane("XY", origin=(0, 0, z_hook)).center((x_end - HOOK + x_end + fit + 4.0) / 2.0, 0)
            .rect(HOOK + fit + 4.0, WEB_W).extrude(3.0))
    body = sleeve.union(web).union(upright).union(hook)
    body = body.cut(rod_x(x0 - 1.0, CLAMP_L + 2.0, pipe_od / 2.0 + fit, 0.0, D_SADDLE))
    # A pilot hole for an M5 set screw, from below into the sleeve.
    screw = (cq.Workplane("XY", origin=(x0 + CLAMP_L / 2.0, 0, D_SADDLE - R_T - 1.0))
             .circle(2.1).extrude(R_T + 1.0))
    return body.cut(screw)


def clamps():
    east = clamp_east()
    west = east.mirror("YZ")
    return cq.Workplane("XY").newObject(tilted(east).solids().vals() + tilted(west).solids().vals())


def crossbar():
    reach = panel_l / 2.0 - 4.0
    tube = rod_x(-reach, 2.0 * reach, pipe_od / 2.0, 0.0, D_SADDLE)
    return tilted(tube.cut(rod_x(-reach - 1.0, 2.0 * reach + 2.0, pipe_od / 2.0 - PIPE_WALL, 0.0, D_SADDLE)))


def post():
    tube = cq.Workplane("XY", origin=(0, 0, -post_len)).circle(pipe_od / 2.0).extrude(post_len - 0.3)
    return tube.cut(cq.Workplane("XY", origin=(0, 0, -post_len - 1.0))
                    .circle(pipe_od / 2.0 - PIPE_WALL).extrude(post_len + 2.0))


def panel():
    z_back = D_SADDLE + E_PANEL + GAP
    return tilted(cq.Workplane("XY", origin=(0, 0, z_back)).rect(panel_l, panel_w).extrude(frame_t))


result = {"cap": cap, "hinge_block": hinge_block, "clamps": clamps, "crossbar": crossbar,
          "post": post, "panel": panel}[target_part]()
