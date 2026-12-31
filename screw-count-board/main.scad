// Three rows of screw families at a fixed underhead datum.
stops=2;
feet=4;
caps=2;
reach=50;
grip=20;
stub=10;
render_mode=0;
function valid(v,a,b)=is_num(v)&&floor(v)==v&&a<=v&&v<=b;
assert(valid(stops,1,5)&&valid(feet,1,10)&&valid(caps,1,6));
assert(valid(reach,40,80)&&valid(grip,14,35)&&valid(stub,6,12));
assert(render_mode==0);
difference(){
    cube([reach+20,16*(stops+feet+caps)+4,10]);
    for(i=[0:stops+feet+caps-1]){
        y=10+16*i;
        r=i<stops?7:i<stops+feet?5:3.5;
        d=i<stops+feet?3:2;
        h=i<stops+feet?6:4;
        l=i<stops?reach:i<stops+feet?grip:stub;
        translate([12-h-.5,y-r-.5,8.5-r])cube([h+1,2*r+1,3+r]);
        translate([12,y-d-.5,8.5-d])cube([l+1,2*d+1,3+d]);
    }
}
