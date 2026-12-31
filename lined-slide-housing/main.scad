// Lined square guide. The liner set contains eight separate pads. Units are mm.
beam_size = 30;
face_gap = 0.25;
outer_size = 46;
span_x = 56;
corner_r = 3;
port_d = 8;
pad_len = 12;
pad_w = 22;
pad_t = 1.5;
inset = 4;
render_mode = 0;

function in_range(x,a,b) = is_num(x) && x >= a && x <= b;
assert(in_range(beam_size, 10, 80));
assert(in_range(face_gap, 0.05, 2));
assert(in_range(outer_size, 20, 120));
assert(in_range(span_x, 24, 200));
assert(in_range(corner_r, 1, 12));
assert(in_range(port_d, 3, 24));
assert(in_range(pad_len, 4, 40));
assert(in_range(pad_w, 4, 78));
assert(in_range(pad_t, 0.5, 5));
assert(in_range(inset, 1, 30));
assert(outer_size >= beam_size + 2 * (face_gap + pad_t + corner_r + 1), "Leave at least the outer radius plus 1 mm of wall.");
assert(beam_size >= pad_w + 2, "Keep a 1 mm edge margin on the guide.");
assert(span_x >= 2 * (pad_len + inset + 1) + port_d, "Keep both pad stations at least 1 mm from the radial port.");
assert(beam_size >= port_d + 2, "Keep the bore on the flat wall.");
assert(render_mode == 0 || render_mode == 1 || render_mode == 2);
opening = beam_size + 2 * (face_gap + pad_t);
station = span_x / 2 - inset - pad_len / 2;
offset = (opening - pad_t) / 2;
center_offset = outer_size / 2 - corner_r;

if (render_mode == 0)
    difference() {
        rotate([0,90,0]) linear_extrude(height=span_x,center=true)
            hull()
                for (a=[-1,1],b=[-1,1])
                    translate([a*center_offset,b*center_offset])
                        circle(r=corner_r,$fn=128);
        cube([span_x+2,opening,opening],center=true);
        rotate([90,0,0]) cylinder(h=outer_size/2+1,d=port_d,$fn=128);
    }
else if (render_mode == 1)
    for(x=[-station,station],v=[-offset,offset]) {
        translate([x,0,v]) cube([pad_len,pad_w,pad_t],center=true);
        translate([x,v,0]) cube([pad_len,pad_t,pad_w],center=true);
    }
else
    cube([pad_len,pad_w,pad_t],center=true);
