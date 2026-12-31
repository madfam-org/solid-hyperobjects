// CERN-OHL-W-2.0. Three discrete indexing stations.
radius_mm=60; pitch_deg=8; width_mm=44; index_mm=5; shaft_mm=12; render_mode=0;
function grid(q,a,b)=is_num(q)&&q%1==0&&q>=a&&q<=b;
assert(grid(radius_mm,60,76)&&grid(pitch_deg,8,12)&&grid(width_mm,12,56));
assert(grid(index_mm,4,6)&&grid(shaft_mm,8,16)&&render_mode==0);
$fn=126;
difference(){
    translate([-44,-26,0]) cube([radius_mm+54,52,width_mm]);
    translate([0,0,-1])cylinder(d=shaft_mm,h=width_mm+2);
    for(a=[-pitch_deg,0,pitch_deg])
      translate([radius_mm*cos(a),radius_mm*sin(a),-1])cylinder(d=index_mm,h=width_mm+2);
}
