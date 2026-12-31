// CERN-OHL-W-2.0. X runs from the outer end toward the tip.
cap=24;
reach=60;
breadth=58;
height=56;
wall=6;
gap_um=150;
render_mode=0;
$fn=128;
function grid(x,lo,hi,s=1)=is_num(x)&&x>=lo&&x<=hi&&(x-lo)%s==0;
assert(grid(cap,20,90)&&grid(reach,30,100)&&grid(breadth,40,90));
assert(grid(height,40,90)&&grid(wall,3,8)&&grid(gap_um,50,500,50));
assert(render_mode==0);
t=wall+gap_um/1000;
union(){
    linear_extrude(height=height,center=true)
        intersection(){
            translate([cap/2,0])square([cap,breadth],center=true);
            translate([(cap+4)/2,0])offset(r=4)square([cap-4,breadth-8],center=true);
        }
    translate([cap-1,0,0]) rotate([0,90,0])
        linear_extrude(height=reach+1)
            offset(r=2.5)square([height-2*t-5,breadth-2*t-5],center=true);
}
