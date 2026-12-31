// CERN-OHL-W-2.0. Optical pivot reference, millimetres.
radius_mm=60;
extent_deg=10;
thickness_mm=4;
recess_mm=0.6;
target_part="all";
module reference(r,n,t,d){
  assert(r>=54 && r<=90 && floor(r)==r);
  assert(n>=8 && n<=16 && floor(n)==n);
  assert(t>=3 && t<=10 && floor(t)==t);
  assert(d>=0.4 && d<=1 && abs(10*d-round(10*d))<1e-7);
  h=max(20,ceil((r+6)*sin(n))+4);
  difference(){
    translate([-18,-h,0])cube([r+36,2*h,t]);
    translate([0,0,-1])cylinder(d=12.4,h=t+2,$fn=128);
    for(y=[h-6,6-h])translate([-11,y,-1])cylinder(d=4.2,h=t+2,$fn=96);
    for(a=[-n:n]){
      len_tick=a==0?16:abs(a)%5==0?10:6;
      rotate([0,0,a])translate([r+4-len_tick,-0.25,t-d])cube([len_tick,0.5,d+1]);
    }
  }
}
assert(target_part=="all" || target_part=="scale");
reference(radius_mm,extent_deg,thickness_mm,recess_mm);
