# Pin Keeper

What stands behind a hole that a spring pin drops into, generated with
**CadQuery** (B-Rep): on folding furniture, a ladder, a jig, a hatch or an
adjustable stand.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## Why a hole needs one

A locking hole is empty half of its life. Then it takes sand, paint and
fingers, and one day the pin does not go home. Here a blind **cup**, bolted to
the far face of the plate, holds a **button** that a spring pushes into the
hole until it is flush with the near face.

- The hole is empty: the button fills it, and there is nothing to get into.
- The pin comes: it pushes the button back and takes its place.
- The pin is pulled: the button follows it out and fills the hole again.

The button is loose in its pocket by 0.5 mm all round, and its face has a chamfer
as wide as that, so it finds the hole again even after it was pushed right out of
the plate.

With a **stem** on its back the button also tells where the pin is: the stem
comes out through the **port** in the end of the cup and presses a switch.

## Modes

| Mode | Parts | Description |
| :--- | :--- | :--- |
| **Keeper** | `cup`, `button` | The cup with its flange, and the button. The spring and the screws are bought. |

## The frame

Both parts are drawn together, with the hole empty. The axis of the pin is Z.
Z = 0 is the **far face** of the plate, which the cup is bolted to. The hole runs
from there down to Z = -`plate_t`, the face the pin comes in by. The two bolts
stand at `bolt_r` from the axis, 60° to either side of +X.

[`hinge-lock-plate`](../../hinge-lock-plate/docs/README.md) can carry the matching
holes round its lock holes: give its `keeper_bolt_r` and `keeper_bolt_d` the values of
`bolt_r` and `bolt_d`, and turn the cup's +X axis toward the hinge pin. There the two
holes stand 60° to either side of that direction.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `hole_d`, `plate_t` | 5–40 mm, 3–50 mm | The hole, and the plate it is in |
| `fit` | 0.1–2 mm | How much smaller than the hole the button is, on the diameter |
| `flush` | 0–3 mm | How far the button's face stays inside the near face of the plate |
| `travel` | 2–60 mm | How far the pin can push the button back |
| `head_t`, `head_over` | 1.5–10 mm, 1–10 mm | The button's head: its thickness, and how far it reaches past the hole all round |
| `spring_solid` | 1.5–40 mm | Height of the spring pressed solid |
| `wall`, `end_t` | 1.5–10 mm, 1.5–12 mm | Side wall and end wall of the cup |
| `flange_t` | 2.5–12 mm | Thickness of the flange |
| `bolt_r`, `bolt_d` | 8–60 mm, 2.5–6.5 mm | The two bolts: their distance from the axis, and their clearance hole |
| `port_d` | 0 or 1–30 mm | Hole in the middle of the cup's end; 0 leaves it closed |
| `stem_d` | 0 or 2–20 mm | Stem on the back of the button; 0 leaves it out |

What follows from them:

| Size | Value |
| :--- | :--- |
| Radius of the pocket | `hole_d / 2 + head_over + 0.5` |
| Depth of the pocket | `travel + head_t + spring_solid` |
| Radius of the barrel | radius of the pocket + `wall` |
| Height of the cup | depth of the pocket + `end_t` |
| Outline of the flange | the convex line round a circle 1 mm larger in radius than the barrel and a circle of `bolt_d / 2 + 3` round each bolt |
| Seat of each bolt head | `1.75 × bolt_d` wide, 0.5 mm deep in the flange |
| End of the stem at rest | level with the outside of the cup's end |
| How far the pin can enter, from the near face | `flush + travel` |

## Choosing the spring

It stands between the button's head and the end of the cup. At rest it is
`travel + spring_solid` long and has to push, so it is longer than that when free.
Pushed back it is `spring_solid` long. Outside, it is smaller than the pocket; with a
stem or a port it goes round them.

It has to be **weaker than the spring behind the pin**, over the whole travel, or the
pin does not go home. A button only has to lift its own weight and push out dust.

## The stem and a switch

At rest the end of the stem is level with the outside of the cup. As the pin goes in,
the stem comes out by as much as the button moves: by the depth the pin enters past
`flush`. Put the switch so that it trips only near the end of that, when the pin is
through the plate. A switch with a plunger of its own can reach in through the port
instead, with `stem_d` 0.

A switch says that something pushed the button back. It does not say that the pin is
strong enough, or that nothing else was put in the hole.

## Constraints

- The button keeps 1.5 mm of shank in the plate, and the fit takes less than a
  quarter of the hole.
- The bolt heads keep 1.2 mm of wall to the pocket, and the side wall does not
  swallow the bolts.
- The port leaves a ring 2 mm wide for the spring, and the stem passes through it with
  0.2 mm to spare all round.
- The cup is at least 2 mm higher than its flange.
- A travel that stops the pin inside the plate is flagged.

## Making it

Print the cup on its closed end, with support under the flange, and the button on its head, or turn the button from
nylon, acetal or brass; it should slide and must not rust in the hole. A button with a
stem prints lying on its side. Socket cap screws M3 to M6 fit the seats without a
washer. Break the edges of the hole in the plate on both faces. Outdoors, set the port
low, so that water runs out.

This cartridge is a geometry family, not a safety device. It keeps a hole clean and
can press a switch; the pin and the plate carry the load. Whoever builds and uses it
has to establish that the lock is strong enough, and check that the pin is home.

## Interfaces

- **Cup seat** (`cup_seat`): the face of the flange that lies on the plate, on the pin
  axis, facing the plate, with the frame's x axis midway between the two bolts. Male;
  `m5-screw-joint` at a 5.5 mm hole, `m6-screw-joint` at 6.5. M3 and M4 have no key yet.
- **Button shank** (`button_shank`): on the axis at the far face of the plate, pointing
  into the hole. Male; `pin-10mm` when `hole_d` is 10.
- **Button face** (`button_face`): where the pin's tip pushes, facing the pin.
- **Cup end** (`cup_end`): the outside of the cup's end, where a switch or its bracket
  stands.

## Near relatives in this commons

- [`index-pin`](../../index-pin/docs/README.md) is the pin that drops into the hole.
- [`hinge-lock-plate`](../../hinge-lock-plate/docs/README.md) is a plate with two such
  holes.
- `strike-plate` and `locker-latch` take the latch of a door; neither closes the hole
  when the latch is out.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
