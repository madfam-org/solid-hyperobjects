"""CERN-OHL-W-2.0. Three-point comparator bridge. Probe axis at XY zero, feet on Z zero."""
import cadquery as cq
def value(f,default,lo,hi,step):
    try:n=f()
    except NameError:n=default
    if type(n) not in (int,float) or not lo<=n<=hi or (n-lo)%step:raise ValueError('Outside parameter grid')
    return n
span=value(lambda:span,42,36,60,2)
guide=value(lambda:guide_tenths,84,60,120,1)/10
gap=value(lambda:stand_off,4,3,10,1)
thick=value(lambda:thick,8,6,14,1)
try:part=target_part
except NameError:part='all'
if part not in ('bridge','all'):raise ValueError('Unknown output')
plate=cq.Workplane('XY',origin=(0,0,gap)).rect(span+14,26).extrude(thick).edges('|Z').fillet(4)
for x,y in ((-span/2,-7),(-span/2,7),(span/2,0)):
    plate=plate.union(cq.Workplane('XY',origin=(x,y,0)).circle(3).extrude(gap+1))
result=plate.cut(cq.Workplane('XY').circle(guide/2).extrude(gap+thick+1))
