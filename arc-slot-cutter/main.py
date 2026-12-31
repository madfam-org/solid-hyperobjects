"""CERN-OHL-W-2.0. Positive swept disk on a circular arc, millimetres."""
import math
import cadquery as cq

def value(get, default, minimum, maximum, step):
    try:
        x=get()
    except NameError:
        x=default
    if type(x) not in (int,float) or not minimum<=x<=maximum or abs(x/step-round(x/step))>1e-7:
        raise ValueError("Off-grid dimension")
    return x

try:
    part=target_part
except NameError:
    part="all"
if part not in ("all","cutter"):
    raise ValueError("Unknown part")

radius=value(lambda:radius_mm,42,24,64,1)
half=value(lambda:half_deg,8.15,5,35,.05)
width=value(lambda:width_mm,5.78,4,10,.02)
depth=value(lambda:depth_mm,46,6,64,1)
s=math.sin(math.radians(half))
c=math.cos(math.radians(half))
q=width/2
outer=radius+q
inner=radius-q
result=(cq.Workplane("XY").moveTo(outer*c,-outer*s)
        .threePointArc((outer,0),(outer*c,outer*s))
        .threePointArc((radius*c-q*s,radius*s+q*c),(inner*c,inner*s))
        .threePointArc((inner,0),(inner*c,-inner*s))
        .threePointArc((radius*c-q*s,-radius*s-q*c),(outer*c,-outer*s))
        .close().extrude(depth))
