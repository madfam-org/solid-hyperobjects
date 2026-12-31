// Single dry gauge. Origin at center, opening along X, dimensions in mm.
beam_size = 30;
face_gap = 0.6;
outer_size = 46;
span_x = 56;
corner_r = 3;
render_mode = 0;

function in_range(x,a,b) = is_num(x) && x >= a && x <= b;
assert(render_mode == 0);
assert(in_range(beam_size, 10, 80));
assert(in_range(face_gap, 0.1, 4));
assert(in_range(outer_size, 18, 120));
assert(in_range(span_x, 12, 200));
assert(in_range(corner_r, 1, 12));
opening = beam_size + 2 * face_gap;
assert(outer_size >= opening + 2 * corner_r + 2);
center_offset = outer_size / 2 - corner_r;

rotate([0,90,0]) linear_extrude(height=span_x, center=true)
    difference() {
        hull()
            for (a=[-1,1], b=[-1,1])
                translate([a*center_offset, b*center_offset])
                    circle(r=corner_r, $fn=128);
        square([opening,opening], center=true);
    }
