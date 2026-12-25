// pin_hinge.scad — Parametric Multi-Knuckle Pin Hinge
// Two bodies that turn on each other, printed in place, flat on the bed.
//
// Knuckles alternate along the axis. The even ones (0, 2, …) belong to the left leaf and are
// solid with the pin. The odd ones belong to the right leaf and are bored to turn on it.
// `clearance` is the gap everywhere the two bodies face each other: around the pin, between
// neighbouring knuckles, and between a leaf and the other leaf's knuckles.

include <BOSL2/std.scad>

// Yantra4D Parameters
hinge_width   = 30;    // mm — total width along hinge axis
leaf_length   = 30;    // mm — length of each leaf plate
pin_diameter  = 4;     // mm — hinge pin diameter
clearance     = 0.4;   // mm — gap between moving parts
num_knuckles  = 4;     // number of knuckle segments
fn            = 0;     // quality override

$fn = fn > 0 ? fn : $preview ? 24 : 48;

knuckle_r = pin_diameter * 2.5 / 2;  // knuckle outer radius
foot      = 0.3;                     // flat cut off each knuckle, so it holds to the bed
axis_z    = knuckle_r - foot;        // height of the hinge axis over the bed
// Leaf thickness: 3 mm, less on a small barrel, so the closed leaves stay a clearance apart.
leaf_h    = min(3, axis_z - clearance / 2);
leaf_y    = knuckle_r + clearance;   // inner edge of a leaf, clear of the other's knuckles

knuckle_w = (hinge_width - (num_knuckles - 1) * clearance) / num_knuckles;
station   = knuckle_w + clearance;
start_x   = -hinge_width / 2 + knuckle_w / 2;

// A cylinder along the hinge axis, centred on x.
module along_axis(x, r, length, round_hole = false) {
    translate([x, 0, axis_z])
        rotate([0, 90, 0])
            cyl(r = r, h = length, circum = round_hole, anchor = CENTER);
}

// One leaf with its knuckles and the bridges that carry them. side: -1 = left, +1 = right
module leaf(side) {
    translate([0, side * (leaf_y + leaf_length / 2), leaf_h / 2])
        cuboid([hinge_width, leaf_length, leaf_h]);

    for (i = [side < 0 ? 0 : 1 : 2 : num_knuckles - 1]) {
        x = start_x + i * station;
        along_axis(x, knuckle_r, knuckle_w);
        // From under the axis to 1 mm inside the leaf: a real overlap, not a touching face
        translate([x, side * (leaf_y + 1) / 2, leaf_h / 2])
            cuboid([knuckle_w, leaf_y + 1, leaf_h]);
    }
}

// Everything above the bed
module on_bed() {
    difference() {
        children();
        translate([0, 0, -knuckle_r])
            cuboid([hinge_width * 2, knuckle_r * 4, knuckle_r * 2]);
    }
}

on_bed() {
    // Left leaf, solid with the pin
    leaf(-1);
    along_axis(0, pin_diameter / 2, hinge_width);
}

on_bed()
    // Right leaf, bored. The bore is drawn around its circle, so facets never eat the gap.
    difference() {
        leaf(1);
        along_axis(0, pin_diameter / 2 + clearance, hinge_width + 2, round_hole = true);
    }
