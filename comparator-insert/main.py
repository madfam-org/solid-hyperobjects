"""CERN-OHL-W-2.0. Four inline instrument seats and two independent support holes."""
import cadquery as cq

def grid(getter, default, lo, hi):
    try:
        v=getter()
    except NameError:
        v=default
    if type(v) not in (int,float) or not lo<=v<=hi or v%1:
        raise ValueError('Outside parameter grid')
    return v

try:
    part=target_part
except NameError:
    part='all'
if part not in ('all','insert'):
    raise ValueError('Unknown part')
p=grid(lambda:pitch,12,9,24)
w=grid(lambda:breadth,14,12,26)
t=grid(lambda:thickness,12,6,20)
d=grid(lambda:bore_tenths,41,32,52)/10
base=cq.Workplane('XY').box(3*p+18,w,t,centered=(True,True,False)).edges('|Z').fillet(2)
bar=base.faces('>Z').workplane().pushPoints([(i*p/2,0) for i in [-3,-1,1,3]]).hole(d)
bar=bar.faces('>Z').workplane().pushPoints([(s*(1.5*p+5.5),0) for s in [-1,1]]).hole(3.2)
result=bar.faces('>Z').workplane().center(0,w/2).hole(4)
