// One continuous strip. Export flat at 180°; smaller angles preview a fold.
// The pose is geometric. It does not predict material strain or fatigue.

hinge_width     = 30;    // mm along X
hinge_thickness = 0.6;   // mm across the web, normal to its centreline
leaf_length     = 30;    // mm per leaf
bend_angle      = 90;    // degrees between leaves, 0 folded to 180 flat
fn              = 0;     // facet override for the bend

$fn = fn > 0 ? fn : $preview ? 24 : 48;

module living_hinge() {
    leaf_h = 3;
    span = 16;  // developed web length
    radius = 4; // web centreline
    turn = 180 - bend_angle;
    tail = (span - radius * turn * PI / 180) / 2;
    outer = radius + hinge_thickness / 2;
    inner = radius - hinge_thickness / 2;

    // Work in YZ about the bend centre. Each straight end is tangent to
    // the arc. At 180° the two ends meet directly, each 8 mm long.
    function posed(y, z) = [y*cos(turn) - z*sin(turn), y*sin(turn) + z*cos(turn)];
    function arc(r, a) = [r*sin(a), -r*cos(a)];
    // Keep the quadrant extremum and both end stations even at low quality.
    quarter = max(4, ceil($fn / 4));
    angles = [for (i = [0 : 2*quarter]) if (90*i/quarter < turn) 90*i/quarter, turn];
    end_y = tail + leaf_length;
    top_z = leaf_h - outer;
    section = [
        [-end_y, -outer],
        for (a = angles) arc(outer, a),
        posed(end_y, -outer),
        posed(end_y, top_z),
        posed(tail, top_z),
        posed(tail, -inner),
        for (i = [len(angles)-1 : -1 : 0]) arc(inner, angles[i]),
        [-tail, -inner],
        [-tail, top_z],
        [-end_y, top_z]
    ];

    // A single extrusion has no internal walls. The fixed leaf stays
    // on z=0 with its inner edge at y=-8, regardless of the pose.
    translate([0, tail - span/2, outer])
        rotate([90, 0, 90])
        linear_extrude(height=hinge_width, center=true, convexity=4)
        polygon(section);
}

living_hinge();
