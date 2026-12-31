// CERN-OHL-W-2.0. Swept disk with semicircular ends.
radius_mm=42; half_deg=8.15; width_mm=5.78; depth_mm=46; render_mode=0;
function grid(q,a,b,s)=is_num(q)&&abs(q/s-round(q/s))<1e-7&&q>=a&&q<=b;
assert(grid(radius_mm,24,64,1)&&grid(half_deg,5,35,.05));
assert(grid(width_mm,4,10,.02)&&grid(depth_mm,6,64,1)&&render_mode==0);
function pt(r,a)=[r*cos(a),r*sin(a)];
n=96;
r=radius_mm;
h=half_deg;
q=width_mm/2;
linear_extrude(height=depth_mm,convexity=4)
    polygon(concat(
      [for(i=[0:n-1])pt(r+q,-h+2*h*i/n)],
      [for(i=[0:n-1])pt(r,h)+pt(q,h+180*i/n)],
      [for(i=[0:n-1])pt(r-q,h-2*h*i/n)],
      [for(i=[0:n-1])pt(r,-h)+pt(q,-h+180+180*i/n)]
    ));
