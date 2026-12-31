"""Open web beam with integral end lands. Blank before drilling. Units millimetres."""
import cadquery as cq

def dimension(query, default, low, high, step):
    try:
        value = query()
    except NameError:
        value = default
    if type(value) not in (int, float) or not low <= value <= high or (value-low)%step:
        raise ValueError("Invalid dimension")
    return value

try:
    selection = target_part
except NameError:
    selection = 'all'
if selection not in ('all', 'blank'):
    raise ValueError("Unknown part")
L = dimension(lambda:length,868,400,1000,2)
W = dimension(lambda:breadth,58,48,80,2)
H = dimension(lambda:height,56,48,80,2)
A = dimension(lambda:left_land,24,20,100,2)
B = dimension(lambda:right_land,80,20,100,2)
F = dimension(lambda:flange,4,4,10,1)
T = dimension(lambda:web,4,4,10,1)
R = dimension(lambda:radius,8,6,12,1)
blank = cq.Workplane('XY').box(L,W,H,centered=(False,False,False)).edges('|Z').fillet(4)
result = blank
for side in (-1,1):
    depth = (W-T)/2
    mid = W/2 + side*(T+depth+1)/2
    cutter = (cq.Workplane('XY').box(L-A-B,depth+1,H-2*F)
              .edges('|Y').fillet(R).translate(((L+A-B)/2,mid,H/2)))
    result = result.cut(cutter)
