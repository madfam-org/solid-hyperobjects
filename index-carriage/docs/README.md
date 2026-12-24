# Index Carriage

A parametric sleeve that slides on a rectangular column and locks at a height
with an index pin, generated with **CadQuery** (B-Rep). The pin passes through a
guide boss on the sleeve into one of a row of holes in the column. Below the
boss, a yoke of two ears hangs a block, a hook or an arm from a pivot pin. It is
the moving part of a height-adjustable stand, rack, jig or cable machine. In place
of the yoke it can carry one lug with a vertical bore, for a stem that turns.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## What the sleeve height decides

A sleeve on a column is held square only by its own length. A load hung in front
of it tips it until the top edge bears on one face of the column and the bottom
edge on the opposite face. With `slide_clr` of clearance on each side, the sleeve
can tilt by about

```
tilt ≈ 2 × slide_clr ÷ sleeve_h        (radians)
```

and the two edge forces that resist a load `F` hung at a distance `a` in front
of the column are each about `F × a ÷ sleeve_h`. A longer sleeve tilts less,
presses less on the column and slides more freely under load. The manifest warns
when the sleeve is shorter than the column is deep.

The index pin carries the load along the column in shear. The boss keeps the pin
square to the column, so a longer boss guides the pin better and gives a spring
plunger more thread to hold, if one is fitted in place of a plain pin.

## Parts

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Carriage with Yoke** | `carriage` | The sleeve, its pin boss and its two-ear yoke, as one body. |
| **Carriage with Swivel Lug** | `carriage_swivel` | The same sleeve and pin boss, with one lug and a vertical bore instead of the yoke, as one body. |

The lug's underside is 3 mm above the lower end of the sleeve. A stem dropped
through its bore turns freely and rests on the lug's top face by a collar; a
retaining ring under the lug keeps it from lifting out. Whatever turns there
sweeps a circle in front of the sleeve: `swivel_reach` has to be more than the
radius of that circle, and the boss above must clear it too.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `column_w`, `column_d` | 20–120 mm | Outside width and depth of the column; the index holes are in the face `column_w` wide |
| `slide_clr` | 0.2–2 mm | Gap between the column and the sleeve on each side |
| `sleeve_wall` | 3–12 mm | Wall thickness of the sleeve |
| `sleeve_h` | 30–200 mm | Length of the sleeve along the column |
| `pin_d` | 4–16 mm | Index pin diameter; the bore is 0.4 mm larger |
| `boss_l` | 8–40 mm | How far the guide boss stands out from the sleeve |
| `boss_d` | 0–44 mm | Outer diameter of the pin boss; 0 makes it `pin_d` + 12 |
| `boss_bore` | 0–30 mm | Bore through the boss and the sleeve wall; 0 makes it the pin plus 0.4 mm. Set it to a tap drill to screw in the body of a spring plunger |
| `ear_h`, `ear_t` | 20–100 mm, 4–12 mm | Height of each ear where it meets the sleeve, and its thickness |
| `yoke_gap` | 8–80 mm | Clear width between the two ears |
| `ear_reach` | 10–80 mm | Distance from the sleeve face to the centre of the pivot bore |
| `pivot_d` | 4–16 mm | Bore through both ears for the pivot pin |
| `swivel_d`, `swivel_fit` | 8–50 mm, 0–1 mm | Diameter of the stem that turns in the lug, and what is added to it to give the bore; 0 for a bush pressed in (swivel mode) |
| `swivel_reach` | 8–100 mm | Distance from the sleeve face to the axis of the bore (swivel mode) |
| `swivel_wall`, `lug_h` | 3–15 mm, 10–100 mm | Wall of the lug around the bore, and its height (swivel mode) |

The pin axis is 3 mm plus half the boss diameter below the top of the sleeve,
centred on the column width. The wall of the eye around the pivot bore is 6 mm.

## Constraints

- The sleeve is tall enough to stack the pin boss above the yoke
  (`sleeve_h ≥ ear_h + boss + 10`, where `boss` is `boss_d`, or `pin_d` + 12
  when that is 0).
- Neither the pin boss nor the yoke is wider than the sleeve.
- The boss keeps at least 5 mm of material around its bore, and the bore is never
  smaller than the pin.
- The ears are at least as tall as the eye around the pivot bore, and the pivot
  stands far enough out for that eye to clear the sleeve face.
- The sleeve is tall enough to stack the pin boss above the swivel lug
  (`sleeve_h ≥ lug_h + boss + 10`), the lug is no wider than the sleeve, and at
  least 2 mm of lug stays between the bore and the sleeve face.
- The configurator reads every rule in both modes, at the default of a parameter
  the mode does not show. In swivel mode the yoke's two rules therefore still ask
  for a sleeve at least `boss` + 60 mm tall and 44 mm wide.
- Warnings: a clearance under 0.3 mm per side can bind a printed sleeve, and a
  sleeve shorter than the column is deep tilts and binds under an offset load.

## Making it

The column axis is vertical, so the sleeve prints upright with no supports
inside it; the boss and the ears overhang and want supports, or the part can be
printed lying on its back face. Welded from plate and tube it is a sleeve, a
turned boss and two profiled ears. Every added feature is let into the sleeve
wall by half its thickness, so the model has a real overlap at each join.

This cartridge is a geometry family, not a rated component. The hung load goes
through the pivot, the ears, the sleeve and one index pin in shear. The safe
working load depends on the material, the process, the pin and the column, and
has to be established by whoever builds and uses it.

## Interfaces

- **Column section and sliding fit** (`column_sleeve`): `column_w`, `column_d`, `slide_clr`.
- **Index pin bore** (`index_pin`): `pin_d`, `boss_l`, `boss_d`, `boss_bore`.
- **Yoke pivot** (`yoke_pivot`): `yoke_gap`, `pivot_d`, `ear_reach`.
- **Swivel bore** (`swivel_bore`): `swivel_d`, `swivel_fit`, `swivel_reach`, `swivel_wall`, `lug_h`.

## Mating frames (assemblies)

Three interfaces of the `carriage` carry a SEM-1 frame, so the carriage can be placed in an
assembly: riding a column, with a block hung in its yoke and a pin in its boss.

- **`column_sleeve`**: the inner face of the sleeve's rear wall, the face that
  bears on the column when the yoke is loaded. Origin
  `(0, -(column_d/2 + slide_clr), sleeve_h/2 - 3 - boss/2)`, at the height
  of the index pin; normal `+y`, out of the wall into the opening; `x_axis` `+z`,
  along the column. Symmetry 1. Polarity female. Size key
  `{param: column_w, map: {"80": square-tube-80mm}}`.
- In both frames that name it, `boss` is `boss_d`, or `pin_d` + 12 when that is 0.
- **`yoke_pivot`**: the pivot bore, framed where it opens in the inner face of
  one ear. Origin
  `(-yoke_gap/2, column_d/2 + slide_clr + sleeve_wall + ear_reach, -sleeve_h/2 + 3 + ear_h/2)`,
  normal `+x`, into the gap; `x_axis` `-z`, the way a block hangs. Symmetry 0.
  Polarity neutral, because the partner is another bore on the same pin. Size
  key `{param: pivot_d, map: {"8": shaft-8mm}}`. It declares `travel` along its
  normal from 0 to `yoke_gap`, so a mate can state where between the ears the
  partner sits.

- **`index_pin`**: the pin bore, framed where it opens in the front face of the
  boss. Origin
  `(0, column_d/2 + slide_clr + sleeve_wall + boss_l, sleeve_h/2 - 3 - boss/2)`,
  normal `+y`, out of the boss toward the hand that holds the pin. Symmetry 0.
  Polarity female: the partner is the pin. Size key
  `{param: pin_d, map: {"10": pin-10mm}}`.

Three more place the `carriage_swivel`:

- **`swivel_bore`**: on the axis of the bore, in the lug's top face. Origin
  `(0, column_d/2 + slide_clr + sleeve_wall + swivel_reach, -sleeve_h/2 + 3 + lug_h)`,
  normal `+z`, out of the bore; `x_axis` `+x`. Symmetry 0: the stem turns freely.
  Polarity female. It has no size key, because the shared vocabulary has none for
  a plain round swivel of this kind; a mate that needs one cannot be made yet.
- **`swivel_column_sleeve`** and **`swivel_index_pin`**: the same frames and keys as
  `column_sleeve` and `index_pin`, on this part.

All six frames are verified against the rendered parts at the defaults and
every preset (`y4d-spec check --render`).

Limits:

- **The sleeve sits against one face.** Mated on `column_sleeve`, the carriage
  bears on the column's rear face and the whole sliding clearance is at the front.
- **Sizes.** Each size key resolves at one value (`column_w` = 80, `pivot_d` = 8,
  `pin_d` = 10).
  Elsewhere the interface has no size key.
- **The pin's key names the pin, not the bore.** With `boss_bore` set, `pin_d` = 10
  still resolves to `pin-10mm`: that is the pin that reaches the column, and
  whatever is screwed into the boss has to guide it.
- **The key reads the width.** As on the column, a sleeve 80 mm wide and another
  depth would still resolve to the square's key.
- **The pin frame says where the pin enters, not where it locks.** A mate on
  `index_pin` puts a pin in the boss. That the pin drops only when the carriage
  stands at a hole of the column is not something a frame states: the sliding
  mate on `column_sleeve` is continuous.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
