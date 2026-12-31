// CERN-OHL-W-2.0. Open spacer, bottom face Z0. All dimensions in mm.
width=220;
pitch_x=60;
pitch_y=90;
rise=6;
relief=9;
render_mode=0;
function grid(v,lo,hi,step)=is_num(v)&&v>=lo&&v<=hi&&(v-lo)%step==0;
assert(grid(width,150,300,10)&&grid(pitch_x,40,80,5)&&grid(pitch_y,64,116,2));
assert(grid(rise,5,10,.5)&&grid(relief,8,10,.5)&&render_mode==0);
$fn=96;
module panel(x,y){offset(r=8)square([x-16,y-16],center=true);}
linear_extrude(height=rise)difference(){
    panel(width,pitch_y+14);
    panel(width-36,pitch_y-30);
    for(x=[-1,1],y=[-1,1])translate([x*pitch_x/2,y*pitch_y/2])circle(d=relief);
}
