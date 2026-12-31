"""CERN-OHL-W-2.0. Open spacer with two perforated cross rails. Dimensions in mm."""
import cadquery as cq

def parameter(query,default,low,high,step):
    try:value=query()
    except NameError:value=default
    if type(value) not in (int,float) or not low<=value<=high or (value-low)%step:
        raise ValueError('Off-grid dimension')
    return value

w=parameter(lambda:width,220,150,300,10)
px=parameter(lambda:pitch_x,60,40,80,5)
py=parameter(lambda:pitch_y,90,64,116,2)
h=parameter(lambda:rise,6,5,10,.5)
hole=parameter(lambda:relief,9,8,10,.5)
try:key=target_part
except NameError:key='all'
if key not in ('frame','all'):raise ValueError('Unknown part')

def rounded(x,y,z,depth):
    return (cq.Workplane('XY',origin=(0,0,z)).rect(x,y).extrude(depth)
            .edges('|Z').fillet(8))

part=rounded(w,py+14,0,h).cut(rounded(w-36,py-30,-1,h+2))
for x in [-px/2,px/2]:
    for y in [-py/2,py/2]:
        part=part.cut(cq.Workplane('XY',origin=(x,y,-1)).circle(hole/2).extrude(h+2))
result=part
