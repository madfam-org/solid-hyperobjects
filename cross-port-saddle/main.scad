// CERN-OHL-W-2.0. Four computational partitions on the inward wall.
opening=98;reach=145;span=63;bore_tenths=66;render_mode=0;
assert(is_num(opening)&&opening>=85&&opening<=125&&opening%1==0);
assert(is_num(reach)&&reach>=105&&reach<=180&&reach%1==0);
assert(is_num(span)&&span>=50&&span<=70&&span%1==0);
assert(is_num(bore_tenths)&&bore_tenths>=63&&bore_tenths<=72&&bore_tenths%1==0&&render_mode==0);
$fn=96;
module port(y,z,d,h){translate([-1,y,z])rotate([0,90,0])cylinder(d=d,h=h);}
difference(){
    cube([opening+33,reach+50,56]);
    translate([21.5,12,-1])cube([opening,reach+39,58]);
    for(y=[9.4,73.4],z=[16,40])port(y,z,12,17);
    for(y=[29.4,reach+29.4]){
        port(y,37,bore_tenths/10,opening+35);
        port(y,37,12,11);
    }
    for(i=[-1,1])translate([21.5+(opening+i*span)/2,-1,37])rotate([-90,0,0])cylinder(d=bore_tenths/10,h=14);
}
