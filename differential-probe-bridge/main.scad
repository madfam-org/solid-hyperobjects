// CERN-OHL-W-2.0. Datum at the underside, notch on the positive Y edge.
pitch=12;
breadth=44;
thickness=12;
bore_tenths=82;
render_mode=0;
$fn=128;
function grid(x,a,b)=is_num(x)&&x>=a&&x<=b&&x%1==0;
assert(grid(pitch,12,40)&&grid(breadth,36,70));
assert(grid(thickness,8,22)&&grid(bore_tenths,62,92));
assert(render_mode==0);
l=3*pitch+32;
linear_extrude(height=thickness)
    difference(){
        offset(r=4) square([l-8,breadth-8],center=true);
        for(i=[-3,-1,1,3])
            translate([i*pitch/2,0]) circle(d=bore_tenths/10);
        for(i=[-1,1],j=[-1,1])
            translate([i*(l/2-8),j*(breadth/2-10)]) circle(d=5.5);
        translate([0,breadth/2]) circle(d=5);
    }
