"""CERN-OHL-W-2.0. Optical pivot reference, millimetres."""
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
if part not in ("all","scale"):
    raise ValueError("Unknown part")

r=value(lambda:radius_mm,60,54,90,1)
n=int(value(lambda:extent_deg,10,8,16,1))
t=value(lambda:thickness_mm,4,3,10,1)
d=value(lambda:recess_mm,.6,.4,1,.1)
h=max(20,math.ceil((r+6)*math.sin(math.radians(n)))+4)
face=cq.Solid.makeBox(r+36,2*h,t,(-18,-h,0))
cuts=[cq.Solid.makeCylinder(dia/2,t+2,(x,y,-1)) for (x,y,dia) in [(0,0,12.4),(-11,h-6,4.2),(-11,6-h,4.2)]]
for a in range(-n,n+1):
    length=16 if a==0 else (10 if abs(a)%5==0 else 6)
    tick=cq.Solid.makeBox(length,.5,d+1,(r+4-length,-.25,t-d))
    cuts.append(tick.rotate((0,0,0),(0,0,1),a))
result=cq.Workplane("XY").newObject([face.cut(*cuts).clean()])
