// CERN-OHL-W-2.0. Anchor survey jig in millimetres.
span_mm=160; pitch_mm=140; height_mm=6; render_mode=0;
function valid(n,a,b)=is_num(n)&&n>=a&&n<=b&&n%1==0;
assert(valid(span_mm,90,260)&&valid(pitch_mm,90,240));
assert(valid(height_mm,4,10)&&render_mode==0);
x=span_mm/2;y=pitch_mm/2;h=height_mm;a=x+18;b=y+18;
difference(){
 linear_extrude(height=h)polygon([[-a,-b+12],[-a+12,-b],[a,-b],[a,b],[-a,b]]);
 translate([0,0,h/2])cube([2*x-36,2*y-36,h+2],center=true);
 for(i=[-x,x],j=[-y,y]) translate([i,j,-1]) cylinder(d=14,h=h+2,$fn=144);
 translate([0,-y,-1]) cylinder(d=8,h=h+2,$fn=144);
 translate([-x,0,-1]) cylinder(d=6,h=h+2,$fn=144);
}
