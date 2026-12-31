import cadquery as cq

def size(get,default,low,high):
    try:
        v=get()
    except NameError:
        v=default
    if isinstance(v,bool) or not isinstance(v,(float,int)) or not low<=v<=high or v!=int(v):
        raise ValueError("Use a whole number in the listed range")
    return int(v)
span=size(lambda:span,120,90,200)
rise=size(lambda:rise,80,50,130)
bridge=size(lambda:bridge,12,10,20)
hand=size(lambda:hand,1,0,1)
try:
    key=target_part
except NameError:
    key="spine"
if key!="spine":
    raise ValueError("Unknown output")
def slab(x,y,z,w,d,h):
    return cq.Workplane("XY").box(w,d,h,centered=(False,False,False)).translate((x,y,z))
cx=3+span*(.75 if hand else .25)
base=slab(0,0,0,span+6,60,8)
blade=slab(7,31-bridge/2,8,span-8,bridge-2,rise+2)
tongue=slab(cx-12,28,rise+10,24,4,6)
result=base.union(blade).union(tongue)
