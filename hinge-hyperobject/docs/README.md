# Parametric Hinge Hyperobject

Parametric print-in-place hinges for mechanical assemblies. Three hinge types cover the most common rotary joint needs: living hinges for simple flex, pin hinges for structural rotation, and ball joints for multi-axis articulation.

## Modes

| Mode | Description | Key Parameters |
|------|-------------|----------------|
| Living Hinge | Thin-web flex hinge between two flat leaves | `hinge_thickness`, `bend_angle` |
| Pin Hinge | Two leaves rotating around a shared pin | `pin_diameter`, `num_knuckles`, `clearance` |
| Ball Joint | Two bodies that swivel on a captive ball | `socket_diameter`, `clearance` |

All modes share `hinge_width` and `leaf_length` for consistent mounting dimensions.

## How the joints move

Both joints lie flat on the bed and export as **two separate bodies**. `clearance` sets the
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

## Hyperobject Profile

- **Domain**: Industrial
- **CDG Interfaces**:
  - `revolute_axis` (rail) -- pin diameter and hinge width define the rotation axis
  - `mounting_surface` (surface) -- leaf dimensions define attachment geometry
- **Material Awareness**: Shrinkage compensation enabled, tolerance varies by material
- **Commons License**: CERN-OHL-W-2.0

## Print Tips

- **PLA**: Good for living hinges at low cycle counts (~200 flex cycles before fatigue). Use 0.5-0.8mm web thickness.
- **TPU/TPE**: Best for high-cycle living hinges (thousands of cycles). Web thickness can go down to 0.3mm.
- **PETG**: Good structural choice for pin hinges and ball joints. More heat-resistant than PLA.
- **Clearance**: Start with 0.4mm clearance for pin hinge and ball joint. It is the gap on each side of the pin or the ball, not the total play. Increase to 0.5-0.6mm if parts fuse during printing.
- **Layer height**: Use 0.15-0.2mm layers for ball joint socket to get smooth articulation.
- **Orientation**: Print all modes flat on the build plate. Living hinge web must be parallel to bed for proper layer adhesion.

## Graph twin

The living hinge has a node-graph twin, `living_hinge.graph.json` (graph format 1.1), with the
same parameters and derivations as the `.scad` beside it. `fn` changes nothing in a graph, whose
circles are exact. Every node has a name in English and Spanish.

- **Verification.** OpenSCAD builds circles from facets, so `graph-sweep` (hyperobjects-spec)
  renders the script at two facet counts and checks that it closes in on the graph's exact solid,
  and that the graph's mesh is closed: 24 of 24 settings agree (2026-12-24).
- **Which one renders.** The script stays the source the platform renders and the oracle the
  graph is checked against.
- **The other two modes have none yet.** Their scripts need a fix first. In `pin_hinge.scad` the
  rings sit half a ring off their bridges, which joins both leaves into one body. In
  `ball_joint.scad` the stem stays inside the ball. A graph would repeat both.

## OpenSCAD Libraries

Uses [BOSL2](https://github.com/BelfrySCAD/BOSL2) for geometry primitives (`cuboid`, `cyl`, `sphere`).
