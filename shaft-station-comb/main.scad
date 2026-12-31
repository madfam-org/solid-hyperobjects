// CERN-OHL-W-2.0. Top witness marks, units in millimetres.
pitch_mm=14.5; height_mm=16; lip_mm=5; render_mode=0;
function valid(n,a,b,s)=is_num(n)&&n>=a&&n<=b&&n%s==0;
assert(valid(pitch_mm,8,24,0.5)&&valid(height_mm,10,24,1));
assert(valid(lip_mm,3,9,1)&&render_mode==0);
p=pitch_mm; h=height_mm; d=lip_mm; l=p+9;
union(){
   translate([-l,-3,-d]) cube([2*l,3,d+1]);
   translate([0,8,0]) rotate([90,0,0])
      linear_extrude(height=11)
      polygon([[-l,0],[l,0],[l,h],[p+2,h],[p,h-2],[p-2,h],
               [3,h],[0,h-3],[-3,h],[-p+2,h],[-p,h-2],[-p-2,h],[-l,h]]);
}
