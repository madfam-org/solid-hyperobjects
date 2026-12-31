// CERN-OHL-W-2.0. Z0 is the common face of four witness lands.
pitch_x=100; pitch_y=100; thickness=6; bore_tenths=45; render_mode=0;
function grid(q,a,b)=is_num(q)&&q%1==0&&q>=a&&q<=b;
assert(grid(pitch_x,60,200)&&grid(pitch_y,60,200));
assert(grid(thickness,5,12)&&grid(bore_tenths,35,85)&&render_mode==0);
$fn=128;
module stations(){
    for(a=[-1,1],b=[-1,1]) translate([a*pitch_x/2,b*pitch_y/2,0]) children();
}
module rect(a,b,w,l){translate([a,b,-1])cube([w,l,thickness+2]);}
difference(){
    union(){
        hull() for(a=[-1,1],b=[-1,1])
            translate([a*(pitch_x/2+4),b*(pitch_y/2+4),2])cylinder(r=8,h=thickness-2);
        stations() cylinder(r=9,h=2.25);
    }
    stations() translate([0,0,-1])cylinder(d=bore_tenths/10,h=thickness+2);
    rect(11-pitch_x/2,11-pitch_y/2,pitch_x-22,pitch_y-22);
    for(s=[-1,1]){
        rect(s*(pitch_x/2+10)-3,-1,6,2);
        rect(-1,s*(pitch_y/2+10)-3,2,6);
    }
    rect(4,pitch_y/2+7,2,6);
}
