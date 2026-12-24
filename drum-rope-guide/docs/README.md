# Drum Rope Guide

The ring that lays the rope on a grooved drum, generated with **CadQuery**
(B-Rep). A rib inside it rides in the drum's groove like the thread of a nut, and a
rod parallel to the axis keeps it from turning. Each turn of the drum therefore
moves the ring by one pitch, and its exit slot is always in front of the groove the
rope is leaving. It is the part that keeps the rope from jumping a groove on a
hoist, a winch or a cable-driven axis.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## How it works

```
travel of the ring = groove_pitch × turns of the drum
```

The rope winds on the +z side of the ring; the groove on the -z side is empty, and
that is where the rib runs. The ring does not carry the load: the rope goes straight
from the drum out through the slot. What the ring does is refuse to be anywhere but
in front of the right groove, so a slack rope cannot climb onto its neighbour.

## Modes

The ring is split in two, so it goes on a drum that already has its flanges.

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Half with Rod Ear** | `half_plain` | The half with the ear that slides along the rod. |
| **Half with Exit Slot** | `half_slot` | The half with the slot the rope leaves through. |

Give both halves the same numbers. They meet on two lugs, with one bolt and nut
through each, and the rib runs on from one into the other.

`joint_angle` says where the ring is split. At 0 the split is along x, the slot half
is on the +y side and the rod half on the -y side. The slot has to be 75 to 145° past
the joint, and the rod on the other half, clear of the lugs. Turn the joint until both
hold; the rules say which one does not. At the defaults and at every preset a joint
exists for any rod 70 to 245° past the slot. A rod nearer the slot than that has none.

## Fitting it to a drum

The groove is the one `cable-spool` cuts with `grooved` on, and four parameters have
the same names and meanings there: `drum_d` (at the bottom of the groove),
`cable_d`, `groove_pitch` and `groove_depth`. The axis is z on both and both helices
are right-handed: they climb one pitch toward +z for each turn from +x toward +y.

For another drum, measure those four on it. A left-hand drum needs the mirror image
of this part.

**Where the ring stops.** In the ring's own frame, whose lower face is z = 0, the
rib's centre line starts at `f` = min(0.53 × `cable_d`, 0.49 × `groove_pitch`) -
`run_clr` + 0.5, and the middle of the slot is at `f` + 1.2 × `groove_pitch`. The rope
can therefore be wound down to 1.2 turns from the end of the groove on that side. The
ring reaches `ring_w` less that height to the other side: keep it narrow where the
drum is short, and keep the turns there as the dead turns every drum needs.

**Angles** are all measured about the drum's axis from +x toward +y. On a winch whose
shaft is drawn along x and stands over a base, put the ring's z along the shaft and its
x along the frame's y: the angles then count from the frame's y up toward its z.

**Where the rope leaves.** At the angle `slot_angle`, measured from +x toward +y, on
the rope's centre radius `drum_d`/2 + `cable_d`/2, in the direction
(sin `slot_angle`, -cos `slot_angle`). The slot opens from there round to where the
rope has passed the outside of the ring, plus 5° before and 8° after. Its outer edges
are rounded to `exit_r`.

**The rod** has to pass outside the drum's flanges, and the ear and the lugs have to
clear whatever stands beside the drum: the lugs reach `drum_d`/2 + `cable_d` +
`run_clr` + `wall` + 2 × `joint_bolt_d` + 2 mm from the axis along the joint. If the drum is
wound with its anchor at the lower flange, turn the ring over: a right-hand helix
stays right-handed.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `drum_d` | 20–200 mm | Drum diameter at the bottom of its groove |
| `cable_d` | 2–10 mm | Rope diameter |
| `groove_pitch`, `groove_depth` | 2–14 mm, 0.5–5 mm | The drum's groove |
| `ring_w` | 8–60 mm | Width of the ring along the drum |
| `wall` | 3–15 mm | Wall of the ring outside the wound rope |
| `run_clr` | 0.1–1 mm | Gap on each side between the ring and the drum, the groove, the rope and the rod |
| `joint_bolt_d` | 2.5–8.5 mm | Clearance hole of the two joint bolts |
| `joint_angle` | 0–360° (default 0) | Where the ring is split; the slot half lies past it |
| `slot_angle` | 0–360° | Where on the drum the rope leaves |
| `exit_r` | 1–10 mm | Radius of the slot's outer edges |
| `rod_d`, `rod_r`, `rod_angle` | 4–25 mm, 15–200 mm, 0–360° | The rod: diameter, distance from the drum's axis, and angle |

## Constraints

- The groove follows the rules of `cable-spool`: pitch at least 1.05 × `cable_d`,
  depth between 0.25 and 0.5 of it.
- The clearance is at most half the groove's depth and 0.12 of the rope, so the rib
  still fills the groove.
- The ring is wide enough for one turn of rib, the slot and 2 mm of wall beside it,
  and at least 2 mm of ring stays below the slot.
- The slot is 75 to 145° past the joint and stays clear of both lugs, the leaving rope
  clears the lug and its bolt head, and the ring is not so thick for its drum that
  the slot would cut more than 65° round it.
- The rod is on the half opposite the slot, at least 20° from the joint, and the rod's
  ear clears the lugs and their bolts.
- The bolts and the edge radius suit the ring, and the rod passes outside it.
- A drum under 8 rope diameters is flagged, as on `cable-spool` (warning).

The configurator's rules have no trigonometry, so those on angles are a little
stricter than the geometry needs.

## Making it

Each half prints on its lower face. The rib and the stairs of the upper bore are
short overhangs; the slot bridges. Use a material that slides on the drum and is
softer than it, such as a polyamide or an acetal, or cast iron on a steel drum: the
guide is the part meant to wear. Break the sharp ends of the rib with a file so it
finds the groove.

This cartridge is a geometry family, not a rated component. It does not hold a load
and it is not a safety device: what a rope may do when the guide wears out or breaks
has to be considered by whoever builds and uses the machine.

## Interfaces

- **Drum axis and groove** (`guide_face`, `slot_guide_face`): `drum_d`, `cable_d`, `groove_pitch`, `groove_depth`, `run_clr`.
- **Joint** (`plain_joint`, `slot_joint`): `joint_bolt_d`, `ring_w`, `wall`, `joint_angle`.
- **Rod** (`rod_bore`): `rod_d`, `rod_r`, `rod_angle`, `run_clr`.

## Mating frames (assemblies)

- **`guide_face`** (on `half_plain`) and **`slot_guide_face`** (on `half_slot`): on the
  drum's axis, in the plane of the ring's lower face. Origin `(0, 0, 0)`, normal `-z`,
  `x_axis` `+x`. Symmetry 1. Polarity female.
- **`plain_joint`** and **`slot_joint`**: on the drum's axis, in the plane where the
  halves meet. Origin `(0, 0, ring_w/2)`; normal
  `(-sin(joint_angle), cos(joint_angle), 0)` on `half_plain` and its opposite on
  `half_slot` (`+y` and `-y` at 0); `x_axis` `+z`. Symmetry 1. Polarity neutral. Mated to each other they
  close the ring.
- **`rod_bore`** (on `half_plain`): the bore for the rod, where it opens in the ear's
  upper face. Origin `(rod_r·cos(rod_angle), rod_r·sin(rod_angle), ring_w - 1)`,
  normal `+z`, `x_axis` `+x`. Symmetry 0. Polarity female. Size key
  `{param: rod_d, map: {"8": shaft-8mm, "10": pin-10mm}}`.

The frames are verified against the rendered parts at the defaults and every preset
(`y4d-spec check --render`).

Limits:

- **No size key for a rope groove or for a split joint.** The shared vocabulary has
  none, so `guide_face`, `slot_guide_face` and the two joints declare none, and a mate
  that needs one cannot be made yet.
- **The frame does not know the phase.** The rib is in the groove only at heights
  that follow the drum's angle; the assembly has to place the ring there.
- **Rod sizes.** `rod_d` has a size key only at 8 and 10 mm.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
