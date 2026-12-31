"""An open-ended, three-cell corner column. Millimetres, Z up."""
import cadquery as cq

def number(get,default,low,high):
    try:
        v=get()
    except NameError:
        v=default
    if isinstance(v,bool) or not isinstance(v,(float,int)) or not low<=v<=high:
        raise ValueError("Dimension outside column range")
    return float(v)

span=number(lambda:span,70,30,180)
band=number(lambda:band,20,12,50)
wall=number(lambda:wall,3,2,8)
rise=number(lambda:rise,80,25,220)
if band-2*wall<5 or span-band-wall<8:
    raise ValueError("Allow room for the three through cells.")
try:
    key=target_part
except NameError:
    key="column"
if key!="column":
    raise ValueError("Unknown output")
outline=[(0,0),(span,0),(span,band),(band,band),(band,span),(0,span)]
result=cq.Workplane("XY").polyline(outline).close().extrude(rise)
for x,y,w,d in [(wall,wall,band-2*wall,band-2*wall),
                (band,wall,span-band-wall,band-2*wall),
                (wall,band,band-2*wall,span-band-wall)]:
    cell=cq.Workplane("XY").box(w,d,rise+2,centered=(False,False,False))
    result=result.cut(cell.translate((x,y,-1)))
