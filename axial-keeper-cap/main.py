"""CERN-OHL-W-2.0. Blind pocket and two through holes. Units in mm."""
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
if part not in ("all","cap"):
    raise ValueError("Unknown part")

d=read(lambda:pocket_mm,15,10,28,1)
r=read(lambda:recess_mm,1.25,.5,2,.25)
t=read(lambda:thickness_mm,4,4,10,1)
s=read(lambda:land_mm,5.5,5,9,.5)
a=d/2+s
h=d/2+2.5
body=cq.Solid.makeBox(2*a+12,2*h,t,(-a-6,-h,0))
holes=[cq.Solid.makeCylinder(2.25,t+2,(x,0,-1)) for x in (-a,a)]
seat=cq.Solid.makeCylinder(d/2,r+1,(0,0,t-r))
result=cq.Workplane("XY").newObject([body.cut(seat,*holes).clean()])
