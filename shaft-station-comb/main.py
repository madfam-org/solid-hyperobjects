"""CERN-OHL-W-2.0. Top witness marks, units in millimetres."""
import cadquery as cq
def read(get,default,lo,hi,step):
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
if part not in ("all","comb"):
    raise ValueError("Unknown part")
p=read(lambda:pitch_mm,14.5,8,24,0.5)
h=read(lambda:height_mm,16,10,24,1)
d=read(lambda:lip_mm,5,3,9,1)
l=p+9
profile=[(-l,0),(l,0),(l,h)]
for x in (p,0,-p):
    t=3 if x==0 else 2
    profile.extend([(x+t,h),(x,h-t),(x-t,h)])
profile.append((-l,h))
marks=cq.Workplane("XZ",origin=(0,8,0)).polyline(profile).close().extrude(11)
lip=cq.Solid.makeBox(2*l,3,d+1,(-l,-3,-d))
result=cq.Workplane("XY").newObject([marks.val().fuse(lip).clean()])
