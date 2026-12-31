// CERN-OHL-W-2.0. Nominal cylindrical bearing envelope.
bore_mm=12; wall_mm=1; length_mm=15; render_mode=0;
function grid(v,a,b,s)=is_num(v)&&v% s==0&&v>=a&&v<=b;
assert(grid(bore_mm,4,40,1)&&grid(wall_mm,.5,4,.5));
assert(grid(length_mm,4,60,1)&&render_mode==0);
$fn=126;
difference(){
    cylinder(d=bore_mm+2*wall_mm,h=length_mm);
    translate([0,0,-1]) cylinder(d=bore_mm,h=length_mm+2);
}
