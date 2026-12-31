"""CERN-OHL-W-2.0. Five-pitch test pin and three-pitch collar in mm."""
import math
import cadquery as cq


def parameter(get, default, lo, hi, step):
    try:
        v = get()
    except NameError:
        v = default
    if isinstance(v, bool) or not isinstance(v, (float, int)) or not lo <= v <= hi or (v-lo) % step:
        raise ValueError("Use a listed parameter point")
    return v


diameter = parameter(lambda: diameter, 6, 4, 8, 2)
direction = parameter(lambda: direction, 1, 0, 1, 1)
backoff = parameter(lambda: backoff, 0, 0, 5, .125)
try:
    key = target_part
except NameError:
    key = "all"

pitch = {4:.7, 6:1., 8:1.25}[diameter]
hand = "RH" if direction else "LH"
scale = pitch/.7
r = diameter/2
def finite(*values):
    if any(isinstance(x, bool) or not isinstance(x, (float, int)) or not math.isfinite(x)
           for x in values):
        raise ValueError("Expected finite numeric dimensions")


def positive(*values):
    finite(*values)
    if min(values) <= 0:
        raise ValueError("Expected positive dimensions")


def helix(z, height, major, minor, phase, pitch, hand="RH"):
    """Twisted radial section. Major and minor are radii, phase is axial travel."""
    finite(z, phase)
    positive(height, major, minor, pitch)
    a = 1 / 16
    b = a + (major - minor) / (math.sqrt(3) * pitch)
    if not a < b < .5 or hand not in ("RH", "LH"):
        raise ValueError("Degenerate flank or unknown hand")

    def polar(turn, radius):
        angle = math.tau * turn
        return radius * math.cos(angle), radius * math.sin(angle)

    w = cq.Workplane("XY").moveTo(*polar(-a, major)).threePointArc(polar(0, major), polar(a, major))
    w = w.spline([polar(a + (b-a)*j/28, major + (minor-major)*j/28)
                  for j in range(1, 29)], includeCurrent=True)
    w = w.threePointArc(polar(.5, minor), polar(1-b, minor))
    w = w.spline([polar(1-b + (b-a)*j/28, minor + (major-minor)*j/28)
                  for j in range(1, 29)], includeCurrent=True)
    angle = 360 if hand == "RH" else -360
    return (w.close().twistExtrude(height, angle * height / pitch)
            .rotate((0, 0, 0), (0, 0, 1), angle * phase / pitch).translate((0, 0, z)))


def pin():
    return helix(0, 5*pitch, r-.02*scale, r-.43*scale, 0, pitch, hand)


def collar():
    z = (.5+backoff)*pitch
    angle = (360 if direction else -360)*backoff
    blank = (cq.Workplane("XY", origin=(0, 0, z))
             .polygon(6, (diameter+4*pitch)/math.cos(math.pi/6))
             .extrude(3*pitch).rotate((0, 0, 0), (0, 0, 1), angle))
    z0 = z - pitch/4
    return blank.cut(helix(z0, 3.5*pitch, r+.05*scale, r-.34*scale, z0, pitch, hand))


if key == "pin":
    result = pin()
elif key == "collar":
    result = collar()
elif key == "all":
    result = cq.Workplane("XY").newObject([cq.Compound.makeCompound([pin().val(),collar().val()])])
else:
    raise ValueError("Unknown output")
