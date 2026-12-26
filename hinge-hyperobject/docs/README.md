# Parametric Hinge Hyperobject

Choose the living hinge for a one-piece flexure, the pin hinge for single-axis rotation
or the ball joint for a swivel. Dimensions are in millimetres.

## Modes

| Mode | Description | Key Parameters |
|------|-------------|----------------|
| Living Hinge | Thin-web flex hinge between two flat leaves | `hinge_thickness`, `bend_angle` |
| Pin Hinge | Two leaves rotating around a shared pin | `pin_diameter`, `num_knuckles`, `clearance` |
| Ball Joint | Two bodies that swivel on a captive ball | `socket_diameter`, `clearance` |

All modes share `hinge_width` and `leaf_length` for consistent mounting dimensions.

## Living hinge

**Set `bend_angle` to 180° before exporting for print.** At 180° the entire underside
lies on the XY bed at Z = 0. The flat footprint is `hinge_width` by
`2 × leaf_length + 16`. The default 90° shows a right angle. At 0° the leaves
are folded back over one another. Use the bent poses to inspect the shape.

The two 3 mm leaves and the web form **one continuous body**. The web runs across
the full width along X. `hinge_thickness` sets its thickness normal to the surface,
from 0.3 to 2 mm. The fixed leaf ends at Y = −8. The moving leaf turns upward
about X. At 0° the facing surfaces of the leaves are `2 + hinge_thickness` apart.

The 16 mm web keeps the same centreline length in every pose. A circular arc of
4 mm centreline radius joins two straight tangent ends of equal length. For a
turn of `θ = (180 − bend_angle) × π / 180` radians each end measures `8 − 2θ`.
The straight ends meet directly in the flat pose. The model prescribes a shape.
It does not simulate bending forces, material strain or springback.

**Checking the fold.** Try 0°, 90° and 180° at both thickness limits. Look for
one closed solid at each setting and check that the fixed leaf stays on the bed.
The exact volume in mm³ remains
`hinge_width × (6 × leaf_length + 16 × hinge_thickness)`. OpenSCAD represents
the curved region with chords, so its volume approaches this value as `fn`
increases. The bend uses at least 16 segments per full turn.

## Pin hinge and ball joint

Both joints rest on the bed and export as **two separate bodies**. `clearance` sets the
radial gap around the pin or ball. Facets can make the gap slightly larger.

**Pin hinge**

- The even knuckles belong to the left leaf and are solid with the pin. The odd ones belong to the
  right leaf and turn on it.
- It opens and closes through 180°, from flat to closed.
- Three or more knuckles keep the leaves together. With **two**, the right leaf slides off the
  end of the pin to make a lift-off hinge.
- Leaves are 3 mm thick, and thinner with a pin of 2.5 mm or less, so that they can close.

**Ball joint**

- `socket_diameter` sets the ball diameter. The stem passes through a side slot to its own plate.
- In 1° steps at the defaults the ball swung 28° either way, with contact at 29°. Wider plates
  can meet sooner. The ball also tilts 90° up and down and rotates about its stem.
- The socket openings normally span three quarters of the ball diameter. With an 8 mm ball and
  1 mm clearance the centre drops 0.125 mm to give the ball a flat foot. The top and bottom
  openings then span about 6.32 mm before faceting. The side slot keeps its original width.
- The joint uses at least 16 segments even if `fn` is lower. Coarser facets shrink the ball.

**Checking the foot.** Export the 8 mm ball at 1 mm clearance with `fn=8`. In the STL, sum the
areas of the triangles on the bed directly beneath the ball, excluding the socket and plates.
The ball alone should cover about 1.21 mm². At `fn=64` it covers about 2.97 mm².

**Motion checks.** On 26 December 2026, 70 pin and 59 ball settings exported as two closed
bodies on the bed. The checks covered defaults, presets, slider limits and random combinations.
In 5° steps the pin folded through 180°, and the ball tilted 90° both ways and spun a full turn
about its stem. Each axis was tested separately. Axial shifts checked the pin's lift-off behavior.
For every ball, a sphere inside the moving body was too large to pass through the socket in any
direction. These checks used rigid meshes. Bed adhesion, material flex and wear remain untested.

## Before printing

- Check the sliced toolpaths across the web and both transitions to the leaves.
  A thin section may be omitted or rounded to whole layers. Test a sample with
  the intended process, material and loading before using a flexure.
- For the pin and ball joints, `clearance` starts at 0.4 mm per side. Check that
  the slicer keeps the bodies separate. The cartridge applies no automatic
  shrinkage correction or material-dependent tolerance.
- The geometry checks do not establish print success, load capacity or cycle life.

## Graph twin and sources

The living hinge has an OpenSCAD source and a graph-format 1.1 twin.
`living_hinge.scad` extrudes one closed side profile. The graph in
`living_hinge.graph.json` fuses both straight ends to an exact revolved
sector when bent. `fn` changes only the OpenSCAD facets. Every node has
English and Spanish labels.

For a repeatable comparison, use a version of hyperobjects-spec with
[`graph-sweep --seed`](https://github.com/madfam-org/hyperobjects-spec/blob/1cd2c7478d9097277b76de770261170e0800ecef/src/graph_census/sweep.py)
and run both commands from the repository root.

```sh
graph-sweep ./hinge-hyperobject --mode living_hinge --samples 200 --seed 20261225
graph-sweep ./hinge-hyperobject --mode living_hinge --samples 200 --seed 4242
```

Count refusals separately. The shared constraint
`num_knuckles × pin_diameter ≤ hinge_width` rejects widths below 16 mm
with the default pin values, even in a living hinge sweep. For a direct
10 mm width check, two knuckles at 4 mm satisfy that rule.

The pin hinge and ball joint use OpenSCAD with
[BOSL2](https://github.com/BelfrySCAD/BOSL2). They have no graph twins.

The industrial cartridge declares the `revolute_axis` interface for the pin and
the `mounting_surface` interface for the leaves. Licensed under CERN-OHL-W-2.0.
