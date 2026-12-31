"""CERN-OHL-W-2.0. Two 90-degree supports, millimetres."""
import cadquery as cq

def read(get, default, lo, hi, step):
    try:
        x=get()
    except NameError:
        x=default
    if type(x) not in (int,float) or not lo<=x<=hi or x%step:
        raise ValueError("Off-grid dimension")
    return x

try:
    part=target_part
except NameError:
    part="all"
if part not in ("all","cradle"):
    raise ValueError("Unknown part")
d=read(lambda:diameter_mm,12,8,24,1)
p=read(lambda:pitch_mm,56,36,90,2)
w=read(lambda:width_mm,8,5,12,1)
b=2*d+12
l=p+w+8
body=cq.Solid.makeBox(l,b,6,(-l/2,-b/2,0))
profile=[(-b/2,5),(b/2,5),(b/2,6+d),(d/2,6+d),(0,6+d/2),(-d/2,6+d),(-b/2,6+d)]
for side in (-1,1):
    land=cq.Workplane("YZ",origin=(side*p/2-w/2,0,0)).polyline(profile).close().extrude(w)
    body=body.fuse(land.val())
result=cq.Workplane("XY").newObject([body.clean()])
