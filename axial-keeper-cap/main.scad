// CERN-OHL-W-2.0. Blind pocket and two through holes. Units in mm.
pocket_mm=15; recess_mm=1.25; thickness_mm=4; land_mm=5.5; render_mode=0;
function valid(n,a,b,s)=is_num(n)&&n>=a&&n<=b&&n%s==0;
assert(valid(pocket_mm,10,28,1)&&valid(recess_mm,0.5,2,0.25));
assert(valid(thickness_mm,4,10,1)&&valid(land_mm,5,9,0.5)&&render_mode==0);
d=pocket_mm; r=recess_mm; t=thickness_mm; a=d/2+land_mm; h=d/2+2.5;
$fn=160;
difference(){
    translate([-a-6,-h,0]) cube([2*a+12,2*h,t]);
    for(x=[-a,a]) translate([x,0,-1]) cylinder(d=4.5,h=t+2);
    translate([0,0,t-r]) cylinder(d=d,h=r+1);
}
