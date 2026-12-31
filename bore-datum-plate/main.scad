// CERN-OHL-W-2.0. Bore datum plate in millimetres.
span_mm=56; pitch_mm=16; height_mm=8; render_mode=0;
function valid(n,a,b)=is_num(n)&&n>=a&&n<=b&&n%1==0;
assert(valid(span_mm,32,96)&&valid(pitch_mm,16,48));
assert(valid(height_mm,5,16)&&render_mode==0);
x=span_mm/2;y=pitch_mm/2;h=height_mm;a=x+12;b=y+12;
difference(){
 linear_extrude(height=h)polygon([[-a,-b+6],[-a+6,-b],[a,-b],[a,b],[-a,b]]);
 for(i=[-x,x],j=[-y,y]) translate([i,j,-1]) cylinder(d=12,h=h+2,$fn=144);
}
