"""CERN-OHL-W-2.0. Datum at minimum XYZ. The four 12 mm windows are partitions only."""
import cadquery as cq
def value(f,n,a,b):
    try:v=f()
    except NameError:v=n
    if type(v) not in (int,float) or v%1 or not a<=v<=b:raise ValueError('Parameter outside grid')
    return v
w=value(lambda:opening,98,85,125)
p=value(lambda:reach,145,105,180)
s=value(lambda:span,63,50,70)
r=value(lambda:bore_tenths,66,63,72)/20
try:part=target_part
except NameError:part='all'
if part not in ('all','saddle'):raise ValueError('Unknown part')
def box(x,y,z,l,b,h):return cq.Solid.makeBox(l,b,h,(x,y,z))
x=(1,0,0)
a=box(0,0,0,w+33,p+50,56).cut(box(21.5,12,-1,w,p+39,58))
for y in (9.4,73.4):
    for z in (16,40):a=a.cut(cq.Solid.makeCylinder(6,17,(-1,y,z),x))
for y in (29.4,p+29.4):
    a=a.cut(cq.Solid.makeCylinder(r,w+35,(-1,y,37),x))
    a=a.cut(cq.Solid.makeCylinder(6,11,(-1,y,37),x))
for i in (-1,1):a=a.cut(cq.Solid.makeCylinder(r,14,(21.5+(w+i*s)/2,-1,37),(0,1,0)))
result=cq.Workplane('XY').newObject([a])
