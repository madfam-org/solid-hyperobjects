"""CERN-OHL-W-2.0. Nominal cylindrical bearing envelope, millimetres."""
import cadquery as cq

def read(get, default, low, high, step):
    try:
        x=get()
    except NameError:
        x=default
    if type(x) not in (int,float) or not low<=x<=high or x%step:
        raise ValueError("Off-grid dimension")
    return x

try:
    part=target_part
except NameError:
    part="all"
if part not in ("all","sleeve"):
    raise ValueError("Unknown part")
r=read(lambda:bore_mm,12,4,40,1)/2
t=read(lambda:wall_mm,1,.5,4,.5)
b=read(lambda:length_mm,15,4,60,1)
result=cq.Workplane("XY").circle(r+t).circle(r).extrude(b)
