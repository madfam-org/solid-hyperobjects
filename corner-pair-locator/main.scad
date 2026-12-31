// Orthogonal fences and removable stepped transfer pins. Millimetres.
offset_x=40;
pitch=70;
setback=32;
opposite=0;
pilot=5;
shoulder=10;
reach=14;
step_z=4;
render_mode=0;
$fn=126;
function valid(a,lo,hi)=is_num(a) && a>=lo && a<=hi;
assert(valid(offset_x,22,200)&&valid(pitch,26,360)&&valid(setback,22,160));
assert(valid(opposite,0,1)&&floor(opposite)==opposite);
assert(valid(pilot,3,9)&&valid(shoulder,7,16)&&valid(reach,6,22)&&valid(step_z,2,12));
assert(shoulder-pilot>=2 && reach-step_z>=3);
w=offset_x+pitch+18;
h=setback+18;
scale([1-2*opposite,1,1]){
    if(render_mode==0){
        difference(){
            translate([-6,-6,0])cube([w+6,h+6,8]);
            for(x=[offset_x,offset_x+pitch])translate([x,setback,-1])cylinder(d=shoulder+.2,h=10);
        }
        translate([10,-6,-11])cube([w-10,6,11]);
        translate([-6,10,-11])cube([6,h-10,11]);
    } else if(render_mode==1){
        for(x=[offset_x,offset_x+pitch])translate([x,setback,0]){
            translate([0,0,-reach])cylinder(d=pilot,h=reach);
            translate([0,0,-step_z])cylinder(d=shoulder,h=8+step_z);
            translate([0,0,8])cylinder(d=shoulder+6,h=5);
        }
    } else assert(false);
}
