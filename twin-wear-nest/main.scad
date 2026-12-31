// Two open comparison lanes, floor at Z0. All dimensions in mm.
width_x = 20;
length_y = 35;
reference = 3;
loss = 0.4;
depth = 1.5;
gap = 0.3;
land = 8;
floor_z = 6;
render_mode = 0;
function valid(v, lo, hi) = is_num(v) && v>=lo && v<=hi;
assert(valid(width_x,6,55) && valid(length_y,10,110));
assert(valid(reference,1,10) && valid(loss,0,6));
assert(valid(depth,0.5,8) && valid(gap,0.1,2));
assert(valid(land,4,30) && valid(floor_z,3,20));
assert(reference-loss-depth >= 0.1-1e-8);
slot = width_x+2*gap;
span = length_y+2*gap;
pitch = slot+land;
outer = 2*slot+3*land;
if (render_mode==0) {
    difference(){
        translate([0,land/2,(depth-floor_z)/2])cube([outer,span+land,floor_z+depth],center=true);
        for(x=[-pitch/2,pitch/2])translate([x,-1,depth/2+1])cube([slot,span+2,depth+2],center=true);
    }
} else if (render_mode==1) {
    for(i=[0,1])let(h=reference-i*loss)translate([(i-0.5)*pitch,0,h/2])cube([width_x,length_y,h],center=true);
} else assert(false);
