"""CERN-OHL-W-2.0. Three symmetric indexing stations, millimetres."""
import cadquery as cq
import math

def value(get, default, minimum, maximum):
    try:
        x=get()
    except NameError:
        x=default
    if type(x) not in (int,float) or not minimum<=x<=maximum or x%1:
        raise ValueError("Off-grid dimension")
    return x

try:
    part=target_part
except NameError:
    part="all"
if part not in ("all","sector"):
    raise ValueError("Unknown part")
radius=value(lambda:radius_mm,60,60,76)
pitch=value(lambda:pitch_deg,8,8,12)
thick=value(lambda:width_mm,44,12,56)
drive=value(lambda:index_mm,5,4,6)
axle=value(lambda:shaft_mm,12,8,16)
height=52
body=cq.Solid.makeBox(44+radius+10,height,thick,(-44,-height/2,0))
def bore(d,x,y):
    return cq.Solid.makeCylinder(d/2,thick+2,(x,y,-1))
body=body.cut(bore(axle,0,0))
for angle in (-pitch,0,pitch):
    r=math.radians(angle)
    body=body.cut(bore(drive,radius*math.cos(r),radius*math.sin(r)))
result=cq.Workplane('XY').newObject([body.clean()])
