// CERN-OHL-W-2.0. Integral land beam. Millimetres. Datum at lower near left corner.
length = 868;
breadth = 58;
height = 56;
left_land = 24;
right_land = 80;
flange = 4;
web = 4;
radius = 8;
render_mode = 0;
$fn=128;
function allowed(v,l,h,step)=is_num(v)&&v>=l&&v<=h&&(v-l)%step==0;
assert(allowed(length,400,1000,2)&&allowed(breadth,48,80,2)&&allowed(height,48,80,2));
assert(allowed(left_land,20,100,2)&&allowed(right_land,20,100,2));
assert(allowed(flange,4,10,1)&&allowed(web,4,10,1)&&allowed(radius,6,12,1));
assert(render_mode==0);
module profile(x,y,r){
    translate([r,r])offset(r=r)square([x-2*r,y-2*r]);
}
depth=(breadth-web)/2;
difference(){
    linear_extrude(height=height) profile(length,breadth,4);
    for(entry=[depth,breadth+1]){
        translate([left_land,entry,flange])
            rotate([90,0,0])
            linear_extrude(height=depth+1)
            profile(length-left_land-right_land,height-2*flange,radius);
    }
}
