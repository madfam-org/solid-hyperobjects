"""CERN-OHL-W-2.0. Four-hole plinth. Units in mm."""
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
if part not in ("all","plinth"):
    raise ValueError("Unknown part")

x=read(lambda:pitch_x_mm,160,100,240,10)
y=read(lambda:pitch_y_mm,140,100,240,10)
e=read(lambda:edge_mm,30,20,50,5)
t=read(lambda:thickness_mm,16,8,24,2)
d=read(lambda:bore_mm,14,10,22,2)
body=cq.Solid.makeBox(x+2*e,y+2*e,t,(-x/2-e,-y/2-e,0))
holes=[cq.Solid.makeCylinder(d/2,t+2,(a,b,-1)) for a in (-x/2,x/2) for b in (-y/2,y/2)]
result=cq.Workplane("XY").newObject([body.cut(*holes).clean()])
