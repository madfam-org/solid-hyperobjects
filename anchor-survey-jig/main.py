"""CERN-OHL-W-2.0. Anchor survey jig in millimetres."""
import cadquery as cq
def dim(read,default,a,b):
    try:n=read()
    except NameError:n=default
    if type(n) not in (int,float) or not a<=n<=b or n%1:raise ValueError('Off-grid')
    return n
try:part=target_part
except NameError:part='all'
if part not in ('all','plate'):raise ValueError('Unknown part')
x=dim(lambda:span_mm,160,90,260)/2
y=dim(lambda:pitch_mm,140,90,240)/2
h=dim(lambda:height_mm,6,4,10)
a=x+18;b=y+18
profile=[(-a,-b+12),(-a+12,-b),(a,-b),(a,b),(-a,b)]
plate=cq.Workplane('XY').polyline(profile).close().extrude(h)
plate=plate.faces('>Z').workplane().rect(2*x-36,2*y-36).cutThruAll()
plate=plate.faces('>Z').workplane().pushPoints([(i,j) for i in (-x,x) for j in (-y,y)]).hole(14)
plate=plate.faces('>Z').workplane().pushPoints([(0,-y)]).hole(8)
result=plate.faces('>Z').workplane().pushPoints([(-x,0)]).hole(6)
