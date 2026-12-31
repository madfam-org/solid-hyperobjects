"""CERN-OHL-W-2.0. Z0 flange underside. +X points outward. Millimetres."""
import cadquery as cq
def parameter(f,default,low,high):
    try:v=f()
    except NameError:v=default
    if type(v) not in (int,float) or not low<=v<=high or v%1:raise ValueError('Parameter off grid')
    return v
t=parameter(lambda:throat,131,80,160)/2
h=parameter(lambda:rise,38,24,56)
r=parameter(lambda:reach,12,7,16)
d=parameter(lambda:bore_tenths,46,40,58)/10
try:part=target_part
except NameError:part='all'
if part not in ('saddle','all'):raise ValueError('Unknown part')
def block(x,y,z,w,l,a):
    return cq.Workplane('XY',origin=(x,y,z)).box(w,l,a,centered=(False,False,False))
result=block(35.5,-t-7,0,6.5,2*t+14,22)
for s in [-1,1]:
    y=lambda offset:t if s>0 else -t-offset
    result=result.union(block(-8,y(26.5),0,50,26.5,6.5))
    result=result.union(block(-8,y(7),6,18,7,h))
    result=result.union(block(-8,y(7)-(r if s>0 else 0),h,18,7+r,6))
    result=result.cut(cq.Workplane('XY',origin=(0,s*(t+18.5),-1)).circle(d/2).extrude(9))
