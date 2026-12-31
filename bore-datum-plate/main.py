"""CERN-OHL-W-2.0. Bore datum plate in millimetres."""
import cadquery as cq
def dim(read,default,a,b):
    try:n=read()
    except NameError:n=default
    if type(n) not in (int,float) or not a<=n<=b or n%1:raise ValueError('Off-grid')
    return n
try:part=target_part
except NameError:part='all'
if part not in ('all','plate'):raise ValueError('Unknown part')
x=dim(lambda:span_mm,56,32,96)/2
y=dim(lambda:pitch_mm,16,16,48)/2
h=dim(lambda:height_mm,8,5,16)
a=x+12;b=y+12
profile=[(-a,-b+6),(-a+6,-b),(a,-b),(a,b),(-a,b)]
plate=cq.Workplane('XY').polyline(profile).close().extrude(h)
result=plate.faces('>Z').workplane().pushPoints([(i,j) for i in (-x,x) for j in (-y,y)]).hole(12)
