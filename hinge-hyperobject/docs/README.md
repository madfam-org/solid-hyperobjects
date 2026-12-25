# Parametric Hinge Hyperobject

Parametric print-in-place hinges for mechanical assemblies. Three hinge types cover the most common rotary joint needs: living hinges for simple flex, pin hinges for structural rotation, and ball joints for multi-axis articulation.

## Modes

| Mode | Description | Key Parameters |
|------|-------------|----------------|
| Living Hinge | Thin-web flex hinge between two flat leaves | `hinge_thickness`, `bend_angle` |
| Pin Hinge | Multi-knuckle revolute joint; two bodies that turn on each other | `pin_diameter`, `num_knuckles`, `clearance` |
| Ball Joint | Print-in-place ball-and-socket; two bodies that swivel on each other | `socket_diameter`, `clearance` |

All modes share `hinge_width` and `leaf_length` for consistent mounting dimensions.

## How the joints move

Both joints lie flat on the bed and come out as **two separate bodies**. `clearance` is the gap
everywhere the two face each other.

**Pin hinge**

- The even knuckles belong to the left leaf and are solid with the pin. The odd ones belong to the
  right leaf and turn on it.
- It opens and closes through 180°, from flat to closed.
- With three knuckles or more it cannot slide apart. With **two** it is a lift-off hinge: the right
  leaf slides off the end of the pin.
- Leaves are 3 mm thick, and thinner with a pin of 2.5 mm or less, so that they can close.

**Ball joint**

- The stem leaves through a slot in the side of the socket and stands on the ball's own plate.
- It swings 22° to 30° to either side, at least 90° up and down, and spins freely around its stem.
  Plates much wider than the socket meet sooner: 12° with an 8 mm ball on 100 mm plates.
- Circles have at least 16 segments, whatever `fn` says: with 8, the smallest ball barely holds.
- Every opening in the socket is three quarters of the ball's diameter, so the ball stays in.

**Checked** on the exported meshes at 72 settings (2026-12-24): the defaults, the presets, the slider
ends the constraints allow, random settings and extreme combinations. Each gives two closed bodies
on the bed with the clearance between them. Then one body was moved against the other to look for
collisions, the hinge was pushed along its pin, and the ball was pulled in 26 directions from six
positions to see that it stays. Nobody has printed this version yet.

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

## OpenSCAD Libraries

Uses [BOSL2](https://github.com/BelfrySCAD/BOSL2) for geometry primitives (`cuboid`, `cyl`, `sphere`).
