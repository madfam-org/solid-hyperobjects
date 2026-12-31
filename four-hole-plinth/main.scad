// CERN-OHL-W-2.0. Four-hole plinth. Units in mm.
pitch_x_mm=160; pitch_y_mm=140; edge_mm=30; thickness_mm=16; bore_mm=14; render_mode=0;
function valid(n,a,b,s)=is_num(n)&&n>=a&&n<=b&&n%s==0;
assert(valid(pitch_x_mm,100,240,10)&&valid(pitch_y_mm,100,240,10));
assert(valid(thickness_mm,8,24,2)&&valid(edge_mm,20,50,5)&&valid(bore_mm,10,22,2)&&render_mode==0);
x=pitch_x_mm; y=pitch_y_mm; e=edge_mm; t=thickness_mm; d=bore_mm;
$fn=160;
difference(){
    translate([-x/2-e,-y/2-e,0]) cube([x+2*e,y+2*e,t]);
    for(a=[-x/2,x/2], b=[-y/2,y/2]) translate([a,b,-1]) cylinder(d=d,h=t+2);
}
