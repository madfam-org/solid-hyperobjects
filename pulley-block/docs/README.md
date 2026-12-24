# Pulley Block

A parametric enclosed housing for a cable or rope sheave, generated with
**CadQuery** (B-Rep). Two cheeks cover the sides of the sheave and a rim guard
follows its edge at a fixed gap, open only at the mouth where the cable enters
and leaves. It is the turning point of a hoist, a tackle, a cable-driven machine
or a clothes airer.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## What the gap decides

Where a cable runs onto a sheave is an in-running nip: it draws in whatever
touches it. The block cannot close the mouth, because the cable has to pass, but
it closes everything else. The rule the manifest enforces is on the gap that is
left around the rim:

```
rim_gap < 9.5 mm
```

A gap that does not change beside a moving part is safe for fingers only while a
fingertip cannot enter it, and 9.5 mm (3/8 in) is the limit equipment-safety
rules commonly set for that case. It is an error here, not a warning. Whether it
is the right limit for a given machine is decided by the standard that governs
that machine, not by this cartridge.

The mouth is derived, not chosen. It opens a chord as wide as the sheave plus
half the rim gap on each side, which is what two parallel legs of cable leaving
the sheave need (a wrap of 180° or more). With the default 90 mm sheave and 4 mm
gap the mouth spans 147° and the guard covers the other 213°.

A block that turns the cable less than a half turn needs a wider mouth, because
its legs no longer leave parallel. `flare_a` and `flare_b` state how far the leg
on the +Y side and on the −Y side leans outward from parallel, up to 45° each,
and the mouth opens by exactly that angle on that side: a leg that leans by an
angle is tangent to the sheave that much further round. With both at 45° the two
legs meet at a right angle (a quarter turn), the default block's mouth spans 237°
and the guard covers the other 123°. Both default to 0, which is the half-turn
mouth above. The guard that remains is still what keeps a hand off the rim, so
state the flare the cable needs and no more.

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Hanging Block** | `block` | A rounded lug above the guard with a pivot bore parallel to the axle, so the block swings in a yoke or a shackle. |
| **Fixed Block** | `block_fixed` | The same guard under a mounting plate with one bolt hole at each end, for a beam, a wall or a bench. |
| **Swivel Block** | `block_swivel` | The same guard on a hollow stem that turns in a round bore. The rope comes up through the stem, goes over the sheave and leaves on the other side. |
| **Corner Block** | `block_corner` | A quarter-turn redirect on a foot plate, under the guard or beside a cheek. |

### The swivel block

The rope runs up the middle of the stem, and the stem's axis is the rope's own
line, so the block can turn to follow the rope without changing the length of
rope below it. The incoming leg is the vertical line y = -`pitch_d`/2; the
outgoing one leaves toward +Y anywhere from `exit_up` degrees above horizontal
down to straight down. The guard covers the rest of the rim, and its lip above the
outgoing leg is rounded to 1.25 × `wall`, so a rope that swings up past `exit_up`
bends over a curve and not over an edge.

The block rests on its seat, the plane `sheave_d/2 + rim_gap + wall + 1` below
the axle: a round collar 4.1 mm wider all round than the stem bears on whatever
the stem passes through. A groove for an external retaining ring keeps the stem
from lifting out: `ring_at` is measured from the seat to the near edge of the
groove, `ring_w` is its width and `ring_d` the diameter at its bottom. Take the
last two from the ring's own standard; the defaults suit a 16 mm shaft ring.

### The corner block

One leg runs toward -Y at z = -`pitch_d`/2 and the other toward +Z at
y = +`pitch_d`/2. The guard covers the outer corner, where the rope bears on the
sheave; the inner side is open between the cheeks.

A leg that swings outward, because the rope lays itself along a drum or follows a
moving load, needs room there too. `flare_a` lets the leg toward +Z lean over to +Y
and `flare_b` lets the leg toward -Y lean down to -Z, each by the angle it states;
the guard gives way on that side by the same angle. With the foot under the rim, a
leg that leans down comes closer to the foot plate. The automatic height (`foot_h` =
0) leaves room for it. A height you set yourself has to: the source refuses one at
which the leg's lane would come within 2 mm of the plate, and the configurator warns.
Leave the bolt heads out of the lane as well, with a `foot_pa` wider than the rope.

- `foot` = rim puts the foot plate under the guard, its underside at z = -`foot_h`.
- `foot` = cheek puts it beside the -X cheek, its underside at x = -`foot_h`. The
  axle bore then stops just behind that cheek: the axle goes in from the +X side.

`foot_h` = 0 leaves two hole diameters between the plate and the block, for the bolt
heads.

The holes are `foot_pa` apart across the block (along the axle, or up the cheek)
and `foot_pb` apart along Y; a pitch of 0 gives one row. `foot_shift` moves the
plate and its holes together along +Y. The plate reaches one hole diameter past the
centres of its outer holes, or 1 mm past what stands on it where that is wider, so
something else can stand close beside it.

One web (rim) or post (cheek) joins the plate to the block. It stands between the
bolt heads and keeps one hole diameter from the centre of every hole: that is why
one of the two pitches has to be at least four hole diameters. Every hole passes
through the plate.

Look at how a screw and its tool reach the holes that lie under the block: the clear
height there is `foot_h - foot_t` less the block. Do not count on nuts there. The web or
post stands one hole diameter from the holes, and an open spanner needs a 60° swing to
its next grip on a nut, or 30° if its head is set at an angle and it is turned over each
time. Beside that wall it can have less than either.

#### Two halves, bolted down from inside

The mouth is narrower than the sheave, so a machined corner block is made as two
halves that close round it. `half` gives each one, split at x = 0.

With `foot` = cheek the foot is on the −X half alone, and that half can be bolted down
before the sheave goes in:

1. `foot_access_d` opens a hole through the −X cheek over each foot hole. A socket
   screw goes down through it and its key stands straight in it. Make it a little wider
   than the screw's head: 1.65 × `foot_bolt_d` passes a socket head from M5 to M10.
2. The sheave goes on its axle, then the +X half goes over it.
3. Nothing but the axle holds the +X half on, because no foot bolt reaches it. `axle_tap_d`
   carries the axle's bore on through the post and the plate at a smaller diameter, to
   be tapped: the axle's threaded end screws in there and seats on the step, and a nut
   or a screw at its other end clamps the +X cheek. Fill the pocket's width with the
   sheave's bearing and spacers, or the clamp bends the cheeks.
4. `half_pin_d` puts two dowel holes in the guard's wall, in both halves, so the +X half
   can neither turn about the axle nor go on askew. Each is 2.5 dowel diameters deep and
   0.5 mm more.

With `foot` = rim each half has its own share of the foot and of its holes, so the
foot bolts hold both; `foot_access_d` and `axle_tap_d` do nothing there.

The access holes leave openings on the foot's side of the block, facing the plate. Each
opens on the flat of the sheave and never in the guard's wall: the source refuses that.
Judge whether a finger can get behind the block to reach them. On a whole block they
are drawn too, but the +X cheek is then in the way of the key.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `sheave_d` | 30–200 mm | Outside (rim) diameter of the sheave the block houses |
| `sheave_w` | 8–40 mm | Width of the sheave along its axle |
| `axle_d` | 4–20 mm | Bore through both cheeks for the sheave axle |
| `rim_gap` | 1–12 mm | Fixed gap between the sheave rim and the guard (must stay under 9.5 mm) |
| `side_gap` | 0.5–3 mm | Clearance between each face of the sheave and its cheek |
| `wall` | 2.5–8 mm | Thickness of the cheeks and of the rim guard |
| `flare_a` | 0–45° | How far the leg on the +Y side leans outward from parallel; opens the mouth on that side (hanging, fixed and corner modes; on the corner block, the leg toward +Z) |
| `flare_b` | 0–45° | The same for the leg on the −Y side (on the corner block, the leg toward −Y) |
| `pitch_d` | 0–200 mm | Diameter of the rope's centre line on the sheave; 0 takes `sheave_d` − 10 (swivel and corner modes) |
| `exit_up` | 0–80° | Highest angle above horizontal at which the rope leaves (swivel mode) |
| `stem_d`, `stem_bore`, `stem_l` | 8–50 mm, 3–40 mm, 8–100 mm | Outside diameter, bore and length of the hollow stem (swivel mode) |
| `collar_t` | 4–20 mm | Thickness of the collar above the seat (swivel mode) |
| `ring_w`, `ring_d`, `ring_at` | 0.8–4 mm, 5–50 mm, 3–95 mm | Width, bottom diameter and position of the retaining-ring groove (swivel mode) |
| `foot` | rim, cheek | Where the foot plate is (corner mode) |
| `foot_h`, `foot_t` | 0–110 mm, 3–20 mm | Height of the foot's underside from the axis of the block, and thickness of its plate (corner mode) |
| `foot_bolt_d`, `foot_pa`, `foot_pb` | 2.5–13 mm, 0–150 mm, 0–150 mm | Foot holes: diameter, pitch across the block and pitch along Y (corner mode) |
| `foot_shift` | −60–60 mm | Moves the foot plate and its holes along +Y (corner mode) |
| `foot_access_d`, `axle_tap_d` | 0–24 mm, 0–18 mm | Hole through the −X cheek over each foot hole, and thread hole on from the axle bore; 0 for none (corner mode, `foot` = cheek) |
| `half`, `half_pin_d` | whole, minus_x, plus_x; 0–6 mm | Whole block or one half, and the dowel holes between the halves; 0 for none (corner mode) |
| `pivot_d`, `lug_rise` | 4–16 mm, 6–40 mm | Pivot bore, and its height above the outside of the guard (hanging mode) |
| `mount_bolt_d`, `plate_t` | 3.5–10.5 mm, 3–12 mm | Bolt clearance hole and plate thickness (fixed mode) |

The block is `sheave_w + 2 × side_gap + 2 × wall` wide: that is the opening a
yoke needs between its ears.

## Constraints

- The rim gap stays under 9.5 mm (error), and a gap under 1.5 mm is flagged
  because a sheave that runs slightly out of true can rub the guard (warning).
- The axle leaves at least 6 mm of sheave around it.
- The pivot bore clears the guard by at least 2 mm.
- The bolt hole is at most half the width of the block, so the plate keeps a
  wall on both sides of it.
- The rope's centre line runs at least 2.5 mm under the rim, and no deeper than
  0.65 of the sheave diameter.
- The stem bore opens into the sheave pocket without touching the guard or the
  cheeks, and the stem stays clear of the leg that hangs straight down.
- The stem keeps 2 mm of wall under the ring groove and 1 mm below it, and the
  collar stays below the axle.
- The foot plate stands clear of the block, and two foot holes keep 4 mm between
  them. The configurator's rules cannot read a choice such as `foot`, so its rule
  on `foot_h` is the looser of the two; the exact one is in the source, which
  refuses to build a foot that would touch the guard (rim: `foot_h − foot_t` ≥
  `sheave_d/2 + rim_gap + wall + 2`; cheek: `foot_h − foot_t` ≥
  `sheave_w/2 + side_gap + wall + 4`).
- One foot pitch is at least four hole diameters, and the foot shifts by at most
  three quarters of the guard's outer radius, so its web or post always meets the
  block with real volume. A web too narrow to reach the cheeks also has to meet the
  guard past the lane of the −Y leg; the source refuses a foot shifted too far that way.
- An access hole is at most 2 × `foot_bolt_d` − 1 wide, so it misses the post, and it
  opens inside the sheave pocket, 2 mm or more from the axle's bore. The axle's thread
  hole is at least 1 mm under the bore, and a dowel hole at most `wall` − 2.

## Making it

The body is a prism along the axle, so it prints lying on one cheek; the pocket
then bridges across the sheave diameter and needs supports, or the block can be
split at mid-width and bolted through the axle. Machined from plate it is two
cheeks and a spacer. The sheave is not part of this cartridge: any wheel whose
rim diameter and width match the pocket fits.

This cartridge is a geometry family, not a rated component. The whole pull on
the cable goes through the axle, the cheeks and the lug or the plate, at up to
twice the cable tension for a 180° wrap. The safe working load depends on the
material, the process and the fasteners, and has to be established by whoever
builds and uses it.

## Interfaces

- **Sheave pocket and axle** (`sheave_pocket`): `sheave_d`, `sheave_w`, `rim_gap`, `side_gap`, `axle_d`, `flare_a`, `flare_b`.
- **Hanging pivot** (`hang_pivot`): `pivot_d`, `lug_rise`, `wall`.
- **Mounting plate bolts** (`mount_plate`): `mount_bolt_d`, `plate_t`.
- **Swivel stem and seat** (`swivel_stem`): `stem_d`, `stem_l`, `collar_t` and the ring groove.
- **Axles of the new blocks** (`swivel_axle`, `corner_axle`): as `sheave_pocket`; the swivel block has no flares.
- **Corner foot** (`corner_foot`): `foot`, `foot_h`, `foot_t`, `foot_bolt_d`, `foot_pa`, `foot_pb`, `foot_shift`, `foot_access_d`, `half`, `flare_b`.

## Mating frames (assemblies)

Two interfaces of the hanging `block`, two of `block_swivel` and two of
`block_corner` carry a SEM-1 frame, so each can be placed in an assembly.

- **`hang_pivot`**: the pivot bore of the lug, framed where it enters the lug's
  side face. Origin `(-(sheave_w + 2*side_gap + 2*wall)/2, 0, sheave_d/2 + rim_gap + wall + lug_rise)`,
  normal `-x` (out of the face), `x_axis` `-z` (the way the block hangs).
  Symmetry 0: the block turns freely on the pin. Polarity neutral, because the
  partner is another bore on the same pin. Size key
  `{param: pivot_d, map: {"8": shaft-8mm}}`.
- **`sheave_pocket`**: the axle bore, framed on the inner face of one cheek, where
  the axle leaves the cheek and enters the pocket. Origin
  `(-(sheave_w + 2*side_gap)/2, 0, 0)`, normal `+x` (into the pocket), `x_axis`
  `-z` (toward the mouth). Symmetry 0. Polarity female: the bore takes the axle.
  Size key `{param: axle_d, map: {"8": shaft-8mm, "10": pin-10mm}}`.
- **`swivel_axle`**, **`corner_axle`**: the same frame and key on `block_swivel`
  and on `block_corner`.
- **`swivel_stem`**: on the stem's axis in the seat plane. Origin
  `(0, -pitch/2, -(sheave_d/2 + rim_gap + wall + 1))`, where `pitch` is `pitch_d`,
  or `sheave_d - 10` when `pitch_d` is 0; normal `-z`, down the stem; `x_axis`
  `+x`. Symmetry 0: the block turns freely. Polarity male. It has no size key: the
  shared vocabulary has none for a plain round swivel of this kind, so a mate that
  needs one cannot be made yet.
- **`corner_foot`**: in the middle of the hole pattern, on the underside of the
  foot. Rim: origin `(0, foot_shift, -foot_h)`, normal `-z`. Cheek: origin
  `(-foot_h, foot_shift, 0)`, normal `-x`. With `foot_h` = 0 both use the height it stands for, which on the rim foot grows with `flare_b`. `x_axis` `+y` on both. Symmetry 2. Polarity male
  (the clearance side of a screw joint). Size key by `foot_bolt_d`: 5.5, 6.5, 8.5
  and 10.5 mm are the M5, M6, M8 and M10 screw joints.

The frames are verified against the rendered part at the defaults and every
preset (`y4d-spec check --render`).

Limits:

- **Bore sizes.** `pivot_d` has a size key only at exactly 8 mm, and `axle_d` only
  at 8 and 10 mm. At any other value the interface has no size key, so a mate that needs one
  fails and names the slider value.
- **The sheave is not mated to the block.** A sheave rides on a bearing on the
  axle; the assembly places the axle in this bore and the rest follows from it.
- **The +X half of a corner block with its foot beside a cheek has no foot.** Both of the
  corner block's frames belong to the whole block and to its −X half.
- **`block_fixed` has no frame yet.** Its mounting plate (`mount_plate`) is
  declared without one.
- **Side play.** The frame of `hang_pivot` is on the lug's face. A yoke wider
  than the block states the side clearance as a station on the mate.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
