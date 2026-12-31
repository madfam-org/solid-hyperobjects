"""CERN-OHL-W-2.0. Axial tool envelope with a central sight bore."""
import cadquery as cq

def grid(get, default, lo, hi):
    try:
        value=get()
    except NameError:
        value=default
    if type(value) not in (int,float) or value%1 or not lo<=value<=hi:
        raise ValueError('Dimension outside grid')
    return value

shaft=grid(lambda:shaft_mm,8,6,12)
body=grid(lambda:holder_mm,20,14,46)
reach=grid(lambda:reach_mm,35,8,110)
length=grid(lambda:body_mm,115,20,140)
try:
    part=target_part
except NameError:
    part='all'
if part not in ('all','gauge'):
    raise ValueError('Unknown part')

def cylinder(d,z,height):
    return cq.Solid.makeCylinder(d/2,height,(0,0,z))

blank=cylinder(shaft,0,reach+1).fuse(cylinder(body,reach,length))
gauge=blank.cut(cylinder(3,-1,length+reach+2)).clean()
result=cq.Workplane('XY').newObject([gauge])
