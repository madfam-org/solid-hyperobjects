"""CERN-OHL-W-2.0. Open inspection ring with four relieved targets."""
import cadquery as cq

def grid(get, default, lo, hi):
    try:
        v=get()
    except NameError:
        v=default
    if type(v) not in (int,float) or v%1 or not lo<=v<=hi:
        raise ValueError('Parameter outside grid')
    return v

x=grid(lambda:pitch_x,100,60,200)
y=grid(lambda:pitch_y,100,60,200)
h=grid(lambda:thickness,6,5,12)
r=grid(lambda:bore_tenths,45,35,85)/20
try:
    part=target_part
except NameError:
    part='all'
if part not in ('all','gauge'):
    raise ValueError('Unknown part')

def rect(a,b,w,l):
    return cq.Solid.makeBox(w,l,h+2,(a,b,-1))
ring=cq.Workplane('XY',origin=(0,0,2)).rect(x+24,y+24).extrude(h-2).edges('|Z').fillet(8).val()
ring=ring.cut(rect(11-x/2,11-y/2,x-22,y-22))
for a in (-x/2,x/2):
    for b in (-y/2,y/2):
        ring=ring.fuse(cq.Solid.makeCylinder(9,2.25,(a,b,0)))
        ring=ring.cut(cq.Solid.makeCylinder(r,h+2,(a,b,-1)))
for s in (-1,1):
    ring=ring.cut(rect(s*(x/2+10)-3,-1,6,2))
    ring=ring.cut(rect(-1,s*(y/2+10)-3,2,6))
ring=ring.cut(rect(4,y/2+7,2,6))
result=cq.Workplane('XY').newObject([ring.clean()])
