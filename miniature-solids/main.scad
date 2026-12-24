// SPDX-License-Identifier: CERN-OHL-W-2.0
// A miniature model maker's stock. Centred, millimetres, Z up.
// The ring's diamond section is useful as a visible rim at small scales.
render_mode = 0;
span = 20;
depth = 12;
height = 8;
rim = 3;
sides = 16;

assert(sides == floor(sides) && sides >= 6 && sides <= 32 && sides % 2 == 0);
assert(span > 0 && depth > 0 && height > 0);
assert(rim > 0 && 2 * rim < span);
assert(render_mode == floor(render_mode) && render_mode >= 0 && render_mode <= 9);

module gem() {
    // Three perpendicular golden rectangles define an icosahedron.
    phi = (1 + sqrt(5)) / 2;
    v = [for (a=[-1,1], b=[-1,1])
        each [[0,a,b*phi],[a,b*phi,0],[b*phi,0,a]]];
    // Each edge has length two. OpenSCAD faces run clockwise from outside.
    polyhedron(points=v, faces=[
        for (a=[0:9], b=[a+1:10], c=[b+1:11])
            let (p=v[a], q=v[b], r=v[c])
            if (norm(p-q)<2.01 && norm(q-r)<2.01 && norm(r-p)<2.01)
                cross(q-p,r-p)*p < 0 ? [a,b,c] : [c,b,a]
    ]);
}

if (render_mode==0) cube([span, depth, height], center=true);
if (render_mode==1) cylinder(d=span, h=height, center=true, $fn=8);
if (render_mode==2) cylinder(d=span, h=height, center=true, $fn=6);
if (render_mode==3) resize([span, depth, height]) gem();
if (render_mode==4)
    rotate_extrude($fn=sides)
        translate([(span-rim)/2,0]) circle(d=rim,$fn=4);

// Detailed counterparts for close-ups. Four parallel octagons leave a
// constant-width highlight even when a board is just a millimetre thick.
// The middle rings set the exact outside dimensions. The two end rings are
// inset by 70% of the bevel. The winding faces out in OpenSCAD.
module bevelled_block(w, d, h) {
    a = w/2;
    b = d/2;
    e = min(0.52, min(w,d,h)*0.18);
    rim_points = [[a-e,b], [-a+e,b], [-a,b-e], [-a,-b+e],
                  [-a+e,-b], [a-e,-b], [a,-b+e], [a,b-e]];
    levels = [-h/2,-h/2+e,h/2-e,h/2];
    polyhedron(
        points = [for (i=[0:3], p=rim_points)
            let (inset = i==0 || i==3 ? e*0.7 : 0)
            [p[0]*(1-inset/a), p[1]*(1-inset/b), levels[i]]],
        faces = concat(
            [[for (i=[0:7]) i], [for (i=[31:-1:24]) i]],
            [for (l=[0,8,16], i=[0:7]) let(u=l+i, v=l+(i+1)%8)
                [u,u+8,v+8,v]]
        )
    );
}

// Detailed round stock uses a chord error below 0.05 mm, including
// elongated beads. A multiple of four puts vertices on both axes.
function finish_sides(d) = max(32, 4*ceil(45/acos(1-0.09/d)));
if (render_mode==5) bevelled_block(span, depth, height);
if (render_mode==6) cylinder(d=span, h=height, center=true, $fn=finish_sides(span));
if (render_mode==7) resize([span, depth, height]) sphere(d=20, $fn=finish_sides(max(span,depth,height)));
if (render_mode==8)
    rotate_extrude($fn=finish_sides(span))
        translate([(span-rim)/2,0]) circle(d=rim,$fn=finish_sides(rim));

// A selectable facet count between a gem and the detailed bead. Resizing
// the native sphere keeps all three extents exact even for thin ellipsoids.
if (render_mode==9) resize([span, depth, height]) sphere(d=20, $fn=sides);
