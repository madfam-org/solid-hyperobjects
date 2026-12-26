// ball_joint.scad — Print-in-Place Ball-and-Socket Joint
// Two bodies that swivel on each other, printed in place, flat on the bed.
//
// The ball's stem leaves through a slot in the side of the socket and stands on the ball's own
// plate. Socket and ball are cut flat where they meet the bed, and the socket is open at the
// top, so there is no ceiling to print over the ball. Every opening is narrower than the ball
// in any position, its flat foot included, which is what keeps it in.

include <BOSL2/std.scad>

// Yantra4D Parameters
socket_diameter = 15;   // mm — diameter of the ball the socket holds
clearance       = 0.4;  // mm — gap between ball and socket
hinge_width     = 30;   // mm — width of mounting base
leaf_length     = 30;   // mm — length of each base plate
fn              = 0;    // quality override

// At least 16 segments: facets shrink the ball, and at 8 the smallest one barely holds.
$fn = fn > 0 ? max(fn, 16) : $preview ? 32 : 64;

ball_r       = socket_diameter / 2;
socket_r     = ball_r + clearance;
shell_t      = max(2, ball_r * 0.3);   // socket wall thickness
socket_outer = socket_r + shell_t;
stem_d       = ball_r * 0.6;           // stem connecting ball to base
base_h       = 3;                      // base plate thickness

opening_r    = ball_r * 0.75;          // target radius of the openings
// With an 8 mm ball and 1 mm clearance, the usual height puts only a point on the bed.
// Lower the ball and socket together to cut a flat foot, keeping the radial gap.
min_foot     = 0.125;                  // mm cut off the bottom of the ball
center_z     = min(ball_r - min_foot, sqrt(socket_r * socket_r - opening_r * opening_r));
slot_angle   = asin(opening_r / socket_r);
plate_y      = socket_outer + clearance;  // inner edge of the ball's plate, clear of the socket
slot_reach   = socket_outer * 2;       // longer than the socket wall is far
post_w       = stem_d + 2;             // post that carries the stem
post_h       = center_z + stem_d / 2 + 1;
neck_w       = min(hinge_width, socket_outer);  // joins the socket to its plate

// Ball, stem, post and plate: one body
module ball_side() {
    difference() {
        translate([0, 0, center_z])
            spheroid(r = ball_r);
        // Flat foot on the bed
        translate([0, 0, -ball_r])
            cuboid([ball_r * 4, ball_r * 4, ball_r * 2]);
    }

    // Stem, from the middle of the ball to the middle of the post
    translate([0, 0, center_z])
        rotate([90, 0, 0])
            cyl(d = stem_d, h = plate_y + post_w / 2, anchor = BOTTOM);

    translate([0, -plate_y - post_w / 2, post_h / 2])
        cuboid([post_w, post_w, post_h]);

    translate([0, -plate_y - leaf_length / 2, base_h / 2])
        cuboid([hinge_width, leaf_length, base_h]);
}

// Socket, neck and plate: the other body
module socket_side() {
    difference() {
        union() {
            intersection() {
                translate([0, 0, center_z])
                    spheroid(r = socket_outer);
                // From the bed to the same height above the middle: open below and above
                translate([0, 0, center_z])
                    cuboid([socket_outer * 4, socket_outer * 4, center_z * 2]);
            }
            translate([0, (socket_outer + 1) / 2, base_h / 2])
                cuboid([neck_w, socket_outer + 1, base_h]);
        }

        // The cavity is drawn around its sphere, so facets never eat the gap.
        translate([0, 0, center_z])
            spheroid(r = socket_r, circum = true);

        // Slot for the stem: a wedge from the middle of the ball, through the full height
        translate([0, 0, -1])
            linear_extrude(center_z * 2 + 2)
                polygon([[0, 0],
                         [-slot_reach * tan(slot_angle), -slot_reach],
                         [ slot_reach * tan(slot_angle), -slot_reach]]);
    }

    translate([0, socket_outer + leaf_length / 2, base_h / 2])
        cuboid([hinge_width, leaf_length, base_h]);
}

ball_side();
socket_side();
