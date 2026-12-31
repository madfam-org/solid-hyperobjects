// CERN-OHL-W-2.0. Independent instrument insert with centre index.
pitch=12;
breadth=14;
thickness=12;
bore_tenths=41;
render_mode=0;
$fn=128;
function grid(x,a,b)=is_num(x)&&x>=a&&x<=b&&x%1==0;
assert(grid(pitch,9,24)&&grid(breadth,12,26));
assert(grid(thickness,6,20)&&grid(bore_tenths,32,52));
assert(render_mode==0);
linear_extrude(height=thickness)
    difference(){
        offset(r=2) square([3*pitch+14,breadth-4],center=true);
        for(i=[-3,-1,1,3]) translate([i*pitch/2,0]) circle(d=bore_tenths/10);
        for(i=[-1,1]) translate([i*(1.5*pitch+5.5),0]) circle(d=3.2);
        translate([0,breadth/2]) circle(d=4);
    }
