// CERN-OHL-W-2.0. Z0 flange underside. +X outward.
throat=131;rise=38;reach=12;bore_tenths=46;render_mode=0;
assert(is_num(throat)&&throat>=80&&throat<=160&&throat%1==0);
assert(is_num(rise)&&rise>=24&&rise<=56&&rise%1==0);
assert(is_num(reach)&&reach>=7&&reach<=16&&reach%1==0);
assert(is_num(bore_tenths)&&bore_tenths>=40&&bore_tenths<=58&&bore_tenths%1==0&&render_mode==0);
t=throat/2;
$fn=96;
module seat(){
    translate([-8,t,0])cube([50,26.5,6.5]);
    translate([-8,t,6])cube([18,7,rise]);
    translate([-8,t-reach,rise])cube([18,7+reach,6]);
}
difference(){
    union(){
        translate([35.5,-t-7,0])cube([6.5,2*t+14,22]);
        seat();
        mirror([0,1,0])seat();
    }
    for(s=[-1,1])translate([0,s*(t+18.5),-1])cylinder(d=bore_tenths/10,h=9);
}
