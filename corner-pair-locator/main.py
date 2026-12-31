"""Orthogonal fences and two removable stepped transfer pins, mm."""
import cadquery as cq

def number(get,default,low,high):
    try:
        v=get()
    except NameError:
        v=default
    if isinstance(v,bool) or not isinstance(v,(float,int)) or not low<=v<=high:
        raise ValueError("Parameter outside gauge range")
    return float(v)

offset_x=number(lambda:offset_x,40,22,200)
pitch=number(lambda:pitch,70,26,360)
setback=number(lambda:setback,32,22,160)
opposite=number(lambda:opposite,0,0,1)
pilot=number(lambda:pilot,5,3,9)
shoulder=number(lambda:shoulder,10,7,16)
reach=number(lambda:reach,14,6,22)
step_z=number(lambda:step_z,4,2,12)
if opposite!=int(opposite) or shoulder-pilot<2 or reach-step_z<3:
    raise ValueError("Check hand, shoulder and pilot extension")
try:
    key=target_part
except NameError:
    key="locator"
s=1-2*opposite
w=offset_x+pitch+18
h=setback+18
if key=="locator":
    result=cq.Workplane("XY").box(w+6,h+6,8).translate((s*(w-6)/2,(h-6)/2,4))
    # Interrupted fences avoid seating against a burred corner.
    result=result.union(cq.Workplane("XY").box(w-10,6,11).translate((s*(w+10)/2,-3,-5.5)))
    result=result.union(cq.Workplane("XY").box(6,h-10,11).translate((-3*s,(h+10)/2,-5.5)))
    for x in [offset_x,offset_x+pitch]:
        tool=cq.Workplane("XY").circle(shoulder/2+.1).extrude(10).translate((s*x,setback,-1))
        result=result.cut(tool)
elif key=="pins":
    parts=[]
    for x in [offset_x,offset_x+pitch]:
        a=cq.Workplane("XY").circle(pilot/2).extrude(reach).translate((0,0,-reach))
        a=a.union(cq.Workplane("XY").circle(shoulder/2).extrude(8+step_z).translate((0,0,-step_z)))
        a=a.union(cq.Workplane("XY").circle(shoulder/2+3).extrude(5).translate((0,0,8)))
        parts.append(a.translate((s*x,setback,0)).val())
    result=cq.Workplane("XY").newObject([cq.Compound.makeCompound(parts)])
else:
    raise ValueError("Unknown output")
