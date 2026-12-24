# Index Pin

A parametric pull pin, generated with **CadQuery** (B-Rep): the loose half of
a pin-and-hole adjustment. The shank passes through a guide and into one of a
row of holes, a collar stops it at the right depth, and a grip lets a hand
pull it out again. A third mode makes the spring plunger that stays on the
machine: pull the knob, move, let go, and the spring drops the pin into the next
hole.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## What the shank decides

A pin holds by shear: the load tries to cut it where the moving part meets the
fixed one. Three numbers set how it behaves there.

- **`pin_d` is the hole, not the pin.** Enter the nominal diameter of the hole
  the pin has to enter; the shank is made `fit` smaller on the diameter. The
  two parts of the adjustment then carry the same number, and the pin always
  goes in.
- **`fit` is the play.** A loose pin drops in by itself and rattles; a close
  one has to be lined up. 0.2 mm suits a turned pin in a reamed hole; a printed
  pin wants more.
- **`engage_l` is everything under the collar**: the length of the guide the
  pin passes through plus the depth it enters the hole. A pin that reaches
  less than its own diameter into the hole bears on an edge.

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Knob Pin** | `pull_pin` | Shank, collar and a round knob with a waist the fingers hook under. An optional cross hole in the knob takes a lanyard or a ring. |
| **T-Handle Pin** | `tee_pin` | The same shank and collar under a T-handle, for a pin pulled against friction or with a gloved hand. |
| **Spring Plunger** | `plunger_body`, `plunger_pin`, `plunger_knob` | A threaded body, a pin that slides in it with its collar in a spring chamber, and a knob that screws on the pin's stem. The spring and the cap are bought. |

Either loose pin can carry a **clip hole**: a cross hole near the tip for a spring
clip, for a pin that passes right through both walls and must not work out.

## The spring plunger

The three parts are drawn together, with the pin home. Z = 0 is the **seat**: the
face under the wrench flats, which stands on the machine. The thread goes down
from it to Z = -`thread_l`, and the pin reaches `engage_l` past the end of the
thread. Above the seat the body holds the **chamber**, open at the top. The pin's
collar rests on the chamber's floor, the spring stands on the collar, and a cap
fixed to the body closes the chamber and holds the spring down.

**Why the knob is a part of its own.** The spring and the cap both go over the
stem, and neither passes a knob. So: drop the pin into the body from the top, put
the spring and then the cap over the stem, fix the cap to the body, and screw the
knob on the stem with thread locker. The cap has to be held by the body, as with a
threaded plug, a pressed ring or a retaining ring. A knob cannot stand in for it:
the knob moves with the pin, so a spring between the two would push on nothing.

**Choosing the spring.** It goes round a stem of `stem_d` and inside a chamber of
`chamber_d`. With the pin home it is as long as the chamber less the collar, and
it has to be longer than that when free, so that it pushes. Pulled, it is
`engage_l` + 1 mm shorter at least, and that must not be less than its solid
height, `spring_solid`. `chamber_l` is measured to the underside of the cap: if
the cap goes inside the body, make the body that much taller with `barrel_l` and
the chamber that much deeper with `chamber_l`.

**Sizes left at 0** follow from the pin: the thread is 6 mm larger than the pin,
the shoulder is the collar, the chamber 1 mm larger than the shoulder and deep
enough for 2 mm of travel to spare, the flats leave 2.5 mm of wall, and the body
is 3 mm taller than the chamber. Set any of them to use what is at hand.

### A rest position

Turn on `rest` and the plunger can be parked with the pin back, so that both hands
are free while something is moved. Two **dowels** stand down from the underside of
the knob. With the pin home they sit in two blind holes in the top of the body.
Pull the knob until they are out, turn it a quarter, and let go: they stand on the
body's top, and the pin's tip stays 1 mm inside the end of the thread. Turn it back
and the spring sends the pin home.

- **The dowels are bought**, `rest_pin_d` in diameter, and pressed into the knob. Their
  length is `rest_pin_d + stem_l + engage_l + 1`: from the bottom of the press hole down
  to 0.5 mm above the bottom of the body's hole with the pin home. The preset takes two
  4 × 24 mm dowels. The press hole is drawn at `rest_pin_d` and is as deep as that;
  ream it for the press fit, and add retaining compound for a long dowel.
- **The holes in the body** are `rest_pin_d` + 0.4 mm wide and `engage_l` + 1.5 mm deep.
  They stand at `rest_r` from the axis, on two opposite corners of the hexagon, where
  the wall is thickest; with two flats, midway between the flats. `rest_r` 0 puts them
  midway between the chamber and the outside of the body there.
- **The body grows** to make room, if its size is left at 0: across the flats it is at
  least the chamber + 2 × `rest_pin_d` + 5.6 mm. If `rest_r` is given, it is also at
  least 2 × `rest_r` + `rest_pin_d` + 2.8 mm.
- **The knob gets a disc** below the waist, `rest_pin_d` + 2 mm thick, and is that much
  taller. The disc's radius is `rest_r` + `rest_pin_d` / 2 + 2 mm, or 1 mm more than
  the waist if that is larger.
- **The cap must leave the ring clear** on which the dowels stand: put it inside the
  chamber, or make it no wider than the chamber + 2 mm.
- **Line the knob up** when it is screwed on. The stem does not reach the bottom of its
  hole in the knob, so turn the knob until the dowels drop into the body, and let thread
  locker hold it there.

The dowels hold only the spring. They are not a lock: a knock can turn the knob, so
do not rely on the rest position where a pin that drops would hurt someone.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `pin_d` | 4–20 mm | Nominal diameter of the hole the pin enters |
| `fit` | 0–1 mm | How much smaller than the hole the shank is, on the diameter |
| `engage_l` | 12–150 mm | Length of the shank under the collar |
| `tip_chamfer` | 0–1.5 mm | Lead-in chamfer on the tip |
| `collar_d`, `collar_t` | 8–40 mm, 2–12 mm | The collar that stops the pin against the guide |
| `grip_d`, `grip_h` | 24–50 mm, 15–60 mm | The knob (knob pin) |
| `lanyard`, `lanyard_d` | on / off, 2–4 mm | Cross hole through the knob |
| `handle_l`, `handle_d`, `handle_rise` | 50–150 mm, 8–25 mm, 14–40 mm | The T-handle bar and its height above the collar (T-handle pin) |
| `clip_hole`, `clip_d`, `clip_offset` | on / off, 1.5–6 mm, 3–30 mm | Cross hole for a spring clip, and its distance from the tip |

The plunger uses `pin_d`, `fit`, `engage_l`, `tip_chamfer`, `collar_d`, `collar_t`,
`grip_d` and `grip_h` as well, and adds:

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `thread_d`, `thread_l` | 0 or 8–36 mm, 8–60 mm | The body's thread, drawn as a plain cylinder at its nominal diameter |
| `barrel_af`, `barrel_flats` | 0–60 mm, 6 or 2 | Distance across the wrench flats, and how many |
| `barrel_d`, `barrel_l` | 0–66 mm, 0–150 mm | The body above the seat: diameter over the corners, and height |
| `chamber_d`, `chamber_l` | 0–50 mm, 0–150 mm | The spring chamber, open at the top |
| `shoulder_d` | 0–46 mm | The shoulder on the pin, if it is not to be the collar's diameter |
| `spring_solid` | 3–40 mm | Height of the spring pressed solid |
| `stem_d`, `stem_l` | 5–16 mm, 1–30 mm | The stem, and how much of it shows between body and knob: room for the cap |
| `rest`, `rest_pin_d`, `rest_r` | on / off, 2–8 mm, 0–33 mm | The rest position: its two dowels, and their distance from the axis |

## Constraints

- The collar stands at least 2 mm proud of the shank all round.
- The fit takes less than a quarter of the hole diameter, and the chamfer
  leaves half of the tip flat.
- The clip hole leaves 0.75 mm of shank on each side and sits inside the
  shank's length.
- The lanyard hole fits inside the head of the knob.
- The T-handle leaves 10 mm for the fingers and reaches past the collar.
- In the plunger the thread keeps 1.5 mm of wall round the pin, the chamber 1.5 mm
  inside the flats and 2 mm of floor, and the seat stands 1 mm proud of the thread.
- Pulling the knob clears the hole: the chamber, less the collar and the pressed
  spring, is at least 1 mm longer than `engage_l`.
- The shoulder has 0.2 mm all round in the chamber, and carries the spring on a
  ring at least 1 mm wide.

- With the rest position, the dowels' holes keep 1.2 mm of wall to the chamber and to the
  outside of the body, the dowels stand on the body with their centre at least 0.5 mm
  inside the flats, the travel takes them at least 0.5 mm clear of their holes, and the
  knob is no smaller than the disc.

## Making it

The pin is a turned part: one profile about its axis, plus a cross-drilled
hole or a pressed-in handle bar. Printed, it stands on the top of its knob or
lies on its side with supports; a printed pin is for light duty, because a
layered shank is weakest exactly in shear across the layers. For a pin that
carries a real load, turn it from steel or use the print as the knob on a
steel dowel.

This cartridge is a geometry family, not a rated component. What a pin can
carry depends on its material, the fit and the two parts it joins, and has to
be established by whoever builds and uses it.

The plunger's body is turned from hexagon bar or milled for two flats, threaded
outside, and bored through to `pin_d` and then to `chamber_d`. Thread the last
1.5 × `stem_d` of the stem, and tap the knob, whose hole is drawn at the tapping
size of a coarse thread (0.85 × `stem_d`: 5.1 mm for M6, 6.8 mm for M8).

## Interfaces

- **Shank** (`knob_pin_shank`, `tee_pin_shank`): a plain pin in a round hole
  of `pin_d`. The frame sits on the axis at the underside of the collar and
  points down the shank. Polarity male. It carries the size key `pin-10mm`
  when `pin_d` is 10, the key the bore of `index-carriage` carries, so the two
  mate in an assembly. At other diameters it has no key.
- **Plunger seat** (`plunger_seat`): the ring under the body, at Z = 0, facing down
  the thread. Male. It has no size key: the vocabulary has keys for screw joints
  but none for a threaded body of this kind.
- **Plunger shank** (`plunger_shank`): on the axis at the end of the thread, where
  the pin comes out, pointing the way it goes. Male, with the key `pin-10mm` when
  `pin_d` is 10. The shank runs on behind this point, into the body, which the
  render check cannot judge, so the interface is typed `custom` and reported as
  not verified.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
