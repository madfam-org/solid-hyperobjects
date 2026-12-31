// Three internal cells in an L, open at each end. Millimetres.
span=70;
band=20;
wall=3;
rise=80;
render_mode=0;
function valid(v,a,b)=is_num(v) && a<=v && v<=b;
assert(valid(span,30,180)&&valid(band,12,50));
assert(valid(wall,2,8)&&valid(rise,25,220));
assert(band-2*wall>=5 && span-band-wall>=8);
assert(render_mode==0);
difference(){
    linear_extrude(height=rise)polygon([[0,0],[span,0],[span,band],[band,band],[band,span],[0,span]]);
    translate([wall,wall,-1])cube([band-2*wall,band-2*wall,rise+2]);
    translate([band,wall,-1])cube([span-band-wall,band-2*wall,rise+2]);
    translate([wall,band,-1])cube([band-2*wall,span-band-wall,rise+2]);
}
