"""CERN-OHL-W-2.0. Plain inset end spigot and shoulder, millimetres."""
import cadquery as cq

def param(getter, default, lo, hi, step=1):
    try:
        n = getter()
    except NameError:
        n = default
    if type(n) not in (float,int) or not lo <= n <= hi or (n-lo)%step:
        raise ValueError('Off-grid value')
    return n

try:
    requested = target_part
except NameError:
    requested = 'all'
if requested not in ('all','spigot'):
    raise ValueError('Unknown part')
A = param(lambda:cap,24,20,90)
L = param(lambda:reach,60,30,100)
W = param(lambda:breadth,58,40,90)
H = param(lambda:height,56,40,90)
T = param(lambda:wall,6,3,8)
G = param(lambda:gap_um,150,50,500,50)/1000
head = (cq.Workplane('XY').box(A,W,H).translate((A/2,0,0))
        .edges('|Z and <X').fillet(4))
stem = (cq.Workplane('XY').box(L+1,W-2*(T+G),H-2*(T+G))
        .edges('|X').fillet(2.5).translate((A+(L-1)/2,0,0)))
result = head.union(stem)
