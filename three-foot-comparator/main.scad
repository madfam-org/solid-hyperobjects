// CERN-OHL-W-2.0. Single bridge body. Foot plane Z0.
span=42; guide_tenths=84; stand_off=4; thick=8; render_mode=0;
assert(is_num(span)&&span>=36&&span<=60&&span%2==0);
assert(is_num(guide_tenths)&&guide_tenths>=60&&guide_tenths<=120&&guide_tenths%1==0);
assert(is_num(stand_off)&&stand_off>=3&&stand_off<=10&&stand_off%1==0);
assert(is_num(thick)&&thick>=6&&thick<=14&&thick%1==0&&render_mode==0);
$fn=96;
difference(){
    union(){
        translate([0,0,stand_off])linear_extrude(thick)offset(r=4)square([span+6,18],center=true);
        for(p=[[-span/2,-7],[-span/2,7],[span/2,0]])translate(p)cylinder(r=3,h=stand_off+1);
    }
    cylinder(d=guide_tenths/10,h=stand_off+thick+1);
}
