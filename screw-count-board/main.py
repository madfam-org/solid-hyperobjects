"""Separate three screw envelopes into one horizontal pocket per item."""
import cadquery as cq

def size(get,default,low,high):
    try:
        v=get()
    except NameError:
        v=default
    if isinstance(v,bool) or not isinstance(v,(float,int)) or not low<=v<=high or v!=int(v):
        raise ValueError("Use a whole number in the listed range")
    return int(v)
stops=size(lambda:stops,2,1,5)
feet=size(lambda:feet,4,1,10)
caps=size(lambda:caps,2,1,6)
reach=size(lambda:reach,50,40,80)
grip=size(lambda:grip,20,14,35)
stub=size(lambda:stub,10,6,12)
try:
    key=target_part
except NameError:
    key="board"
if key!="board":
    raise ValueError("Unknown output")
result=cq.Workplane("XY").box(reach+20,16*(stops+feet+caps)+4,10,centered=(False,False,False))
for i in range(stops+feet+caps):
    y=10+16*i
    r,d,h,l=(7,3,6,reach) if i<stops else ((5,3,6,grip) if i<stops+feet else (3.5,2,4,stub))
    for x,w,b,a in [(12-h-.5,h+1,r+.5,8.5-r),(12,l+1,d+.5,8.5-d)]:
        pocket=cq.Workplane("XY").box(w,2*b,11-a,centered=(False,False,False)).translate((x,y-b,a))
        result=result.cut(pocket)
