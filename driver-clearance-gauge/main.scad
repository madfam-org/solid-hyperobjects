// CERN-OHL-W-2.0. Axial tool envelope with a central sight bore.
shaft_mm=8; holder_mm=20; reach_mm=35; body_mm=115; render_mode=0;
function grid(q,a,b)=is_num(q)&&q%1==0&&q>=a&&q<=b;
assert(grid(shaft_mm,6,12)&&grid(holder_mm,14,46));
assert(grid(reach_mm,8,110)&&grid(body_mm,20,140)&&render_mode==0);
$fn=126;
difference(){
    union(){
        cylinder(d=shaft_mm,h=reach_mm+1);
        translate([0,0,reach_mm])cylinder(d=holder_mm,h=body_mm);
    }
    translate([0,0,-1])cylinder(d=3,h=body_mm+reach_mm+2);
}
