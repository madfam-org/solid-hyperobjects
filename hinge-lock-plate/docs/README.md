# Hinge Lock Plate

Two flat plates that make a hinge rigid at two angles with one pull pin on each
side, generated with **CadQuery** (B-Rep): for a folding bench, a table leaf, a
ramp or a platform.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## How it holds

Both plates turn on the hinge pin. The **fixed plate** stands on whatever the
hinge is bolted to; the **swing arm** is bolted along the side edge of what
folds. They share one circle round the pin, the lock circle. The plate has two
holes on it, `swing` degrees apart; the arm has one. Push a pin through the arm
and the first hole and the panel is held down; through the second, it is held
folded.

A lock beside the hinge pin has only the radius of the barrel to work with. Here
the pin sits `lock_r` away from the axis, so it holds the same turning load with
less force.

## The frame

Both parts are drawn in one frame, as assembled with the panel down:

- the hinge axis is X through the origin;
- the panel lies toward +Y, and folding turns +Y toward +Z;
- the fixed plate runs from X = 0 to `plate_t`, its foot reaching on toward +X;
- the arm runs from X = -`arm_gap` - `arm_t` to -`arm_gap`, and the panel's
  side edge is beyond it, toward -X.

That is the right-hand pair. `hand` = left is its mirror image, X for -X.

The face the foot stands on is Z = `foot_z`, from Y = -`foot_start` back. It can
be above the hinge axis or below it. Neither plate reaches into it: the fixed
plate is trimmed to it, and the arm is trimmed to stay 2 mm above it, panel down
and panel folded.

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Fixed Plate** | `fixed_plate` | The pivot bore, two lock holes and a foot flange with one row of bolts. |
| **Swing Arm** | `swing_arm` | The pivot bore, one lock hole and a tail with a row of bolts along the panel. |

Make a right-hand and a left-hand pair for the two sides of a panel. Give both
modes the same lock values.

The lock can be a loose pull pin through both plates, or a spring plunger that
stays on the arm: give the arm a larger hole for its body with `arm_lock_d`, and
leave `lock_d` in the plate for its pin.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `hand` | right / left | Which side edge of the panel the pair stands at |
| `pivot_d` | 4–20 mm | The hinge pin; the bores are made 0.4 mm larger |
| `lock_d` | 4–24 mm | Each lock hole as drilled, for the pull pin or for its bushing |
| `lock_r`, `lock_a` | 60–300 mm, 20–80° | Radius of the lock circle, and the angle of the first hole above +Y |
| `swing` | 60–130° | Angle between the two locked positions |
| `plate_t` | 3–20 mm | Thickness of the fixed plate |
| `foot_z`, `foot_start` | -150–60 mm, 0–100 mm | Height of the face the foot stands on, from the axis, and how far behind the axis it begins |
| `foot_l`, `foot_w`, `foot_t` | 40–400 mm, 20–120 mm, 4–20 mm | The foot: length, width from the inner face of the plate, and thickness |
| `foot_bolts`, `foot_bolt_d` | 1–6, 3.4–14 mm | One row of clearance holes. The foot is divided in that many equal lengths with a hole in the middle of each, so the pitch is `foot_l / foot_bolts` |
| `keeper_bolt_d`, `keeper_bolt_r` | 0 or 2.5–8 mm, 8–40 mm | Two holes round each lock hole of the plate, and their distance from its centre. 0 leaves them out |
| `arm_lock_d` | 0–30 mm | The lock hole in the arm. 0 makes it the same as `lock_d`; larger, it takes the body of a spring plunger whose pin enters the plate |
| `arm_t`, `arm_gap` | 3–20 mm, 0.2–10 mm | Thickness of the arm, and its gap to the fixed plate |
| `side_bolts`, `side_bolt_d` | 2–6, 3.4–14 mm | The row of clearance holes that fixes the arm to the panel |
| `side_bolt_first`, `side_bolt_pitch` | 15–600 mm, 10–300 mm | Distance from the axis to the first bolt, and between bolts |
| `side_bolt_z` | 0–60 mm | How far the row sits below the axis with the panel down |

The bolt row has the same names and meaning as the side bolts of
[`hinged-platform`](../../hinged-platform/docs/README.md), with one difference:
there `side_bolt_d` is a tapped hole, here it is the clearance hole for the same
screw. For M8 that is 6.8 there and 8.5 here; for M10, 8.5 and 10.5.

## Holes for a keeper behind the plate

A lock hole that is empty is open from behind: grit and fingers get in, and
nothing tells whether the pin is home. Set `keeper_bolt_d` and the fixed plate
gets two bolt holes round each of its two lock holes, for a cover, a keeper or a
switch on the plate's far face, the side the foot is on. They stand at
`keeper_bolt_r` from the centre of the lock hole, 60° to either side of the
direction from that hole to the hinge pin. There the plate is widest, so its
outline stays as it is. The pattern is the same at both lock holes and in both
hands.

[`pin-keeper`](../../pin-keeper/docs/README.md) is such a part: its flange has the
same two holes, at the same radius and 60° to either side of its own +X axis. Turn
that axis toward the hinge pin.

Whatever is bolted there shares the plate's face with the foot. Folded, the lock
hole comes down near the foot: check that the part clears it.

## Constraints

- Every hole keeps one hole radius plus 4 mm of material round it. The outlines
  are built from circles of that size; the rules keep the holes far enough from
  each other, the foot long and wide enough for its bolts, and the trimming away
  from the holes.
- The two lock holes do not overlap, and neither meets the pivot or the bolt row.
- Folded, the lock hole stays above the foot. With the panel down, it stays above
  the face the foot stands on.
- The pivot eye keeps 2 mm to that face: the foot starts behind the eye, or lies
  below it.
- A keeper hole keeps 2 mm of plate to its lock hole, to the outline and to the foot,
  and stays clear of the keeper holes of the other position. Beside the lock hole the
  outline is the line that runs on toward the pivot eye, so a hole a little outside
  the circle round the lock hole still has its 2 mm.
- The arm is trimmed for the whole swing, not only for its two ends. At every angle
  it stays 2 mm above the face the foot stands on, and 1 mm in front of that face's
  edge, as long as the face begins no nearer to the pivot than `pivot_d` + 6 mm.
- A lock hole of its own in the arm is at least as large as the plate's, so the
  pin passes, and keeps the same land and clearances.
- The manifest's rules have no trigonometry, so some of them use a close lower
  bound for the sine. They can refuse a tight arrangement that would just fit;
  they do not accept one that would not.

## Making it

The arm is flat: cut it from sheet on a laser, a waterjet or a router and drill
it. The fixed plate is a flat plate and a strip welded or bolted on as its foot.
Drill the pivot and the lock holes of the plate and the arm clamped together, so
the pin goes in at both angles. Open the arm's hole to `arm_lock_d` afterwards.

This cartridge is a geometry family, not a rated lock. What the pair holds
depends on the sheet, the pins, the bolts and what they are fixed to, and a
folding edge is a place where a hand can be caught. Whoever builds and uses it
has to establish that it is strong enough, use a pair on both sides, and check
that each pin is home before trusting it.

## Interfaces

- **Pivot bores** (`plate_pivot`, `arm_pivot`): the hinge pin, on the faces that
  look at each other. `shaft-8mm` at `pivot_d` 8, `pin-10mm` at 10, as on
  `hinged-platform`.
- **Lock holes in the plate** (`plate_lock_down`, `plate_lock_folded`): on the
  plate's face away from the arm, the side the foot is on. Female; `pin-10mm` when `lock_d` is 10.
  Other sizes have no key yet.
- **Keeper holes** (`plate_keeper_down`, `plate_keeper_folded`): on the same face, at
  the centre of the lock hole, with the frame's x axis toward the hinge pin and the
  two holes 60° to either side of it. Female; `m5-screw-joint` at a 5.5 mm hole,
  `m6-screw-joint` at 6.5, none at other sizes. With `keeper_bolt_d` 0 the frames
  stand on the plain face and there are no holes.
- **Lock hole in the arm** (`arm_lock` on the face toward the plate,
  `arm_lock_outer` on the face away from it, where a plunger's body goes in).
  Female. The key follows `arm_lock_d`: `pin-10mm` when it is 10, none when it is
  0, even if `lock_d` is 10, because a key can follow only one parameter.
- **Foot** (`plate_foot`): the underside at the middle of the bolt row, facing
  down, with the frame's x axis along the row. Male; `m5-screw-joint` at a 5.5 mm
  hole, `m6-screw-joint` at 6.5, `m8-screw-joint` at 8.5, `m10-screw-joint` at
  10.5.
- **Arm bolt row** (`arm_row`): the face that lies on the panel, at the middle of
  the row. Male, with the same keys. The key does not check that the partner's
  row has the same count and pitch.

## Near relatives in this commons

- [`hinged-platform`](../../hinged-platform/docs/README.md) is the panel and the
  hinge blocks. Its own fold lock is a small pin inside the barrel that holds
  one position; this pair holds two, further out.
- [`index-pin`](../../index-pin/docs/README.md) is the pull pin.
- [`pin-keeper`](../../pin-keeper/docs/README.md) closes a lock hole from behind.
- `hinge-hyperobject`, `living-hinge` and `folding-board` are hinges that bend or
  turn and do not lock. `hasp`, `camlock-latch`, `locker-latch` and `sash-lock`
  hold a door or a window shut, at one position. `corner-bracket` and
  `bracket-generator` hold one fixed angle.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
