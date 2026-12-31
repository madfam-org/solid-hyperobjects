// CERN-OHL-W-2.0. Underside centre, notch at positive Y.
pitch=12;
offset=64;
thickness=12;
bore_tenths=82;
render_mode=0;
$fn=128;
function grid(x,a,b)=is_num(x)&&x>=a&&x<=b&&x%1==0;
assert(grid(pitch,10,24)&&grid(offset,44,86));
assert(grid(thickness,8,20)&&grid(bore_tenths,52,86));
assert(render_mode==0);
l=3*pitch+48;
w=2*offset+24;
module rounded(a,b){
    offset(r=5) square([a-10,b-10],center=true);
}
linear_extrude(height=thickness)
    difference(){
        rounded(l,w);
        for(i=[-3,-1,1,3])
            translate([i*pitch/2,0]) circle(d=bore_tenths/10);
        for(i=[-1,1],j=[-1,1]){
            translate([i*(1.5*pitch+6),j*offset]) circle(d=bore_tenths/10);
            translate([i*(l/2-8),j*offset]) circle(d=5.5);
        }
        for(j=[-1,1])
            translate([0,j*offset/2]) rounded(l-26,offset-26);
        translate([0,w/2]) circle(d=6);
    }
