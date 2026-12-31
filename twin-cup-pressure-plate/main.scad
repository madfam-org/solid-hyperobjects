// CERN-OHL-W-2.0. Paired blind tip seats. Units in mm.
width_mm=70; pitch_mm=40; thickness_mm=10; seat_mm=12; depth_mm=4; render_mode=0;
function valid(n,a,b,s)=is_num(n)&&n>=a&&n<=b&&n%s==0;
assert(valid(width_mm,40,110,5)&&valid(pitch_mm,30,80,5));
assert(valid(thickness_mm,8,18,1)&&valid(seat_mm,8,20,1)&&valid(depth_mm,2,6,1)&&render_mode==0);
w=width_mm; p=pitch_mm; t=thickness_mm; d=seat_mm; h=depth_mm;
$fn=160;
difference(){
    translate([-w/2,-p/2-20,0]) cube([w,p+40,t]);
    for(y=[-p/2,p/2]) translate([0,y,t-h]) cylinder(d=d,h=h+1);
}
