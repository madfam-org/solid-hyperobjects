// A standing spine keyed at a quarter of the card width.
span=120;
rise=80;
bridge=12;
hand=1;
render_mode=0;
function valid(v,a,b)=is_num(v)&&floor(v)==v&&a<=v&&v<=b;
assert(valid(span,90,200)&&valid(rise,50,130));
assert(valid(bridge,10,20)&&valid(hand,0,1));
assert(render_mode==0);
cx=3+span*(hand?.75:.25);
union(){
    cube([span+6,60,8]);
    translate([7,31-bridge/2,8])cube([span-8,bridge-2,rise+2]);
    translate([cx-12,28,rise+10])cube([24,4,6]);
}
