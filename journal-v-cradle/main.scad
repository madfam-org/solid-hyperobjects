// CERN-OHL-W-2.0. Two 90-degree supports, millimetres.
diameter_mm=12; pitch_mm=56; width_mm=8; render_mode=0;
function valid(n,a,b,s)=is_num(n)&&n>=a&&n<=b&&n%s==0;
assert(valid(diameter_mm,8,24,1)&&valid(pitch_mm,36,90,2));
assert(valid(width_mm,5,12,1)&&render_mode==0);
d=diameter_mm; p=pitch_mm; w=width_mm;
b=2*d+12; l=p+w+8;
union(){
   translate([-l/2,-b/2,0]) cube([l,b,6]);
   for(side=[-1,1])
       translate([side*p/2-w/2,0,0]) rotate([90,0,90])
       linear_extrude(height=w)
         polygon([[-b/2,5],[b/2,5],[b/2,6+d],[d/2,6+d],[0,6+d/2],[-d/2,6+d],[-b/2,6+d]]);
}
