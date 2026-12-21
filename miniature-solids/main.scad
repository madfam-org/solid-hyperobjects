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
assert(render_mode == floor(render_mode) && render_mode >= 0 && render_mode <= 4);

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
