// SPDX-License-Identifier: CERN-OHL-W-2.0
// Miniature workstation. Dimensions in mm, feet at Z=0, operator facing +Y.
// Mode 0 fuses the entire diorama. Modes 1–6 share its coordinates and
// overlap at the joins so each material can be rendered in isolation.
desk_width = 48;
desk_depth = 24;
desk_height = 16;
monitor_width = 26;
render_mode = 0;

// Soft corners with a flat bevel to catch light even at small display sizes.
// Local origin at the centre of the lower face.
module workstation_slab(w, d, h, radius, bevel) {
    hull()
        for (x = [-1, 1], y = [-1, 1])
            translate([x * (w/2 - radius), y * (d/2 - radius), 0]) {
                cylinder(h=h, r=radius-bevel, $fn=12);
                translate([0, 0, bevel])
                    cylinder(h=h-2*bevel, r=radius, $fn=12);
            }
}

module mini_workstation(part=0, desk_width=48, desk_depth=24,
                        desk_height=16, monitor_width=26) {
    assert(part == floor(part) && part >= 0 && part <= 6, "Unknown material");
    assert(desk_width >= 32 && desk_depth >= 20 && desk_height >= 12);
    assert(monitor_width >= 20 && monitor_width + 6 <= desk_width);

    underside = desk_height - 2.8;
    leg_x = desk_width/2 - 4;
    leg_y = desk_depth/2 - 4;
    display_y = desk_depth * 5/24;
    display_h = monitor_width * 8/13;
    display_z = desk_height + 4 + display_h/2;
    input_y = -desk_depth/4;
    // Broader key pitch on desks with space for a full-size keyboard.
    key_scale = min(1.25, max(1, desk_width/48));
    face = display_y - 1.2;

    if (part == 0 || part == 1)
        color("#E4A960")
            translate([0, 0, underside])
                workstation_slab(desk_width, desk_depth, 2.8, 2.2, 0.5);

    // A continuous apron joins the four splayed legs into a single frame.
    if (part == 0 || part == 2)
        color("#9F5B31") {
            for (x = [-1, 1], y = [-1, 1])
                hull() {
                    translate([x*(leg_x+0.8), y*(leg_y+0.8), 0])
                        cylinder(h=0.6, r=1.3, $fn=12);
                    translate([x*leg_x, y*leg_y, underside-0.8])
                        cylinder(h=1, r=1.85, $fn=12);
                }
            translate([0, 0, underside-1.1])
                for (side = [-1, 1]) {
                    translate([0, side*leg_y, 0])
                        cube([2*leg_x, 2, 2.6], center=true);
                    translate([side*leg_x, 0, 0])
                        cube([2, 2*leg_y, 2.6], center=true);
                }
        }

    // Three separate bodies until seated on the desktop. The monitor's
    // shallow open recess receives the screen with overlap around its rim.
    if (part == 0 || part == 3)
        color("#E6DECA") {
            translate([0, display_y, desk_height-0.2])
                workstation_slab(12, 6, 1.4, 1.4, 0.3);
            translate([0, display_y, desk_height+0.8])
                workstation_slab(4, 2, 4, 0.6, 0.2);
            translate([0, face, display_z])
                rotate([90, 0, 0])
                    difference() {
                        translate([0, 0, -2.4])
                            workstation_slab(monitor_width, display_h, 2.4, 1.5, 0.4);
                        translate([0, 0.35, -1])
                            workstation_slab(monitor_width-2.8, display_h-3.5, 2, 0.8, 0.2);
                    }
            translate([-2, input_y, desk_height-0.2])
                workstation_slab(18.5*key_scale, 6.6, 1.3, 0.85, 0.3);
            translate([11*key_scale, input_y, desk_height-0.2])
                workstation_slab(3.5, 5, 1.9, 1.7, 0.8);
        }

    if (part == 0 || part == 4)
        color("#17455A")
            translate([0, face+1.2, display_z+0.35])
                rotate([90, 0, 0])
                    workstation_slab(monitor_width-2.4, display_h-3.1, 0.95, 0.85, 0.15);

    // Two eight-key rows and a five-key row with an elongated space bar.
    if (part == 0 || part == 5)
        color("#40535C")
            translate([-2, input_y, desk_height+0.95]) scale([key_scale, 1, 1]) {
                for (y = [-1.9, 0, 1.9], x = [-7:2:7])
                    if (y >= 0 || abs(x) >= 5)
                        translate([x, y, 0])
                            cylinder(r=0.82, h=1.5, center=true, $fn=10);
                translate([0, -1.9, -0.75])
                    workstation_slab(7.6, 1.6, 1.5, 0.6, 0.2);
            }

    // Five independent relief bars sit proud of the glass.
    if (part == 0 || part == 6)
        color("#70D1BA")
            translate([0, face+0.9, display_z+0.35])
                rotate([90, 0, 0]) {
                    pitch = (monitor_width-5)/5;
                    heights = [0.32, 0.56, 0.44, 0.78, 1];
                    for (i = [0:4]) {
                        height = heights[i]*(display_h-6);
                        translate([(i-2)*pitch, (height-display_h+6)/2, 0])
                            workstation_slab(pitch*0.65, height, 1.3, 0.4, 0.1);
                    }
                }
}

mini_workstation(render_mode, desk_width, desk_depth, desk_height, monitor_width);
