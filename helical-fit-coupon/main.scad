// CERN-OHL-W-2.0. Single-start fit coupons with matching axial and angular motion.
diameter=6;
direction=1;
backoff=0;
render_mode=0;
assert(is_num(diameter)&&(diameter==4||diameter==6||diameter==8));
assert(is_num(direction)&&(direction==0||direction==1));
assert(is_num(backoff)&&backoff>=0&&backoff<=5&&floor(8*backoff)==8*backoff);
assert(render_mode==0||render_mode==1);
p=diameter==4?.7:diameter==6?1:1.25;
s=p/.7;
r=diameter/2;
signum=direction?1:-1;
function polar(t,radius)=[radius*cos(t*360),radius*sin(t*360)];
module thread(z0,nturns,major,minor){
    a=1/16;
    b=a+(major-minor)/(sqrt(3)*p);
    profile=concat(
        [for(i=[0:11]) polar(-a+2*a*i/12,major)],
        [for(i=[0:31]) polar(a+(b-a)*i/32,major+(minor-major)*i/32)],
        [for(i=[0:23]) polar(b+(1-2*b)*i/24,minor)],
        [for(i=[0:31]) polar(1-b+(b-a)*i/32,minor+(major-minor)*i/32)]
    );
    translate([0,0,z0]) rotate([0,0,signum*360*z0/p])
        linear_extrude(height=nturns*p,twist=-signum*360*nturns,slices=nturns*96,convexity=14) polygon(profile);
}
if(render_mode==0){
    thread(0,5,r-.02*s,r-.43*s);
}else{
    z=(.5+backoff)*p;
    difference(){
        translate([0,0,z]) rotate([0,0,signum*360*backoff])
            cylinder(h=3*p,d=(diameter+4*p)/cos(30),$fn=6);
        thread(z-p/4,3.5,r+.05*s,r-.34*s);
    }
}
