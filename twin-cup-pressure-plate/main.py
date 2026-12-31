"""CERN-OHL-W-2.0. Paired blind tip seats. Units in mm."""
import cadquery as cq

def read(get, default, lo, hi, step):
    try:
        n=get()
    except NameError:
        n=default
    if type(n) not in (int,float) or not lo<=n<=hi or n%step:
        raise ValueError("Off-grid dimension")
    return n

try:
    part=target_part
except NameError:
    part="all"
if part not in ("all","plate"):
    raise ValueError("Unknown part")

w=read(lambda:width_mm,70,40,110,5)
p=read(lambda:pitch_mm,40,30,80,5)
t=read(lambda:thickness_mm,10,8,18,1)
d=read(lambda:seat_mm,12,8,20,1)
h=read(lambda:depth_mm,4,2,6,1)
body=cq.Solid.makeBox(w,p+40,t,(-w/2,-p/2-20,0))
holes=[cq.Solid.makeCylinder(d/2,h+1,(0,y,t-h)) for y in (-p/2,p/2)]
result=cq.Workplane("XY").newObject([body.cut(*holes).clean()])
