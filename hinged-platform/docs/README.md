# Hinged Platform

A load-bearing panel that folds on a pin along one edge, and the block it
turns on, generated with **CadQuery** (B-Rep): a fold-down platform, a step, a
bench seat, a table leaf, a ramp or a tailgate.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## What the hinge line decides

Both parts are drawn about the same line: the hinge axis. Three numbers on it
are shared, and the two parts fit because they read the same three.

- **`panel_t` is also the barrel.** The hinge edge of the panel is rounded to
  half its thickness about the pin, and the barrel of each block has the same
  radius. Open, the top of the panel and the top of the barrels are one
  surface with no step to trip on.
- **`pin_d` is the pin.** Every bore is made 0.4 mm larger so the panel turns.
- **`block_w` is the notch.** The panel is cut away where each block sits,
  `side_gap` wider on each side, and deep enough for the barrel to turn in.

The panel folds from flat to vertical: 90 degrees. Open, it rests on the
**skid** under its free edge, which is as high as the hinge axis stands above
the floor less half the panel thickness; set `skid_h` to that figure and the
panel lies level.

## The fold lock

With `lock` on, a second, smaller hole runs parallel to the pin, midway
between the pin bore and the surface of the barrel. In the panel it enters
from the side edge and runs to the first block; in each block it passes
through the barrel above the pin. The two line up only when the panel stands
at 90 degrees. A pull pin pushed in from the side then holds the panel
folded, and pulling it lets the panel down.

The lock pin is small because it has to fit inside the barrel. It keeps a
folded panel from falling open; it is not what carries the panel in use.

## The cored panel

With `cored` on, the underside is pocketed and the panel becomes a ribbed tray:

- a **top skin** of `skin_t`;
- **ribs** along X, `rib_t` thick and as deep as the panel. `rib_pitch` is the
  largest distance between two ribs: the pockets are all equal, so the actual
  pitch is that or a little less;
- two **side rails** along Y, `rail_w` wide, that go down to the bottom of the
  skid. Behind `rail_start` they are only as deep as the panel, which keeps
  them clear of what the blocks are bolted to.

The hinge edge stays solid from the barrel to 8 mm past the notches, and the
skid stays solid too. Every pocket is open at the bottom.

## The side bolts

`side_bolts` puts a row of blind holes in each side edge, the same on both
sides: an arm, a stay, a handle or a side wall bolts on there. The first hole
is `side_bolt_first` from the hinge axis, the rest follow at `side_bolt_pitch`.
`side_bolt_z` lowers the row below the mid-plane of the panel. In a solid panel
the row has to stay inside the edge; in a cored one it can go down into the
deep part of the rails.

## The pad screws

A skid is one long edge and a floor is not flat, so the panel can rock on two
points. `pad_screws` puts one, two or three vertical holes near each end of the
skid, right through the panel, in the middle of `skid_d`. Tapped, they take set
screws that are turned from above, with the panel down, and press a **foot
strip** (a flat bar or a rubber-faced slat under the skid) on the floor until the
panel stands still and level. The first hole is `pad_first` from the side edge, the
rest follow at `pad_pitch` toward the middle. A skid that carries a strip has to be
lower by the strip's thickness.

Choose set screws shorter than the hole, so that none stands proud of the top.

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Panel** | `panel` | The platform: rounded hinge edge, a notch per block, the pin bore across its width, and a skid under the free edge. |
| **Hinge Block** | `hinge_block` | One fixed block: a barrel on a flange that bolts down behind the hinge line. Make one per notch. |

Both parts are drawn in the same frame, so a block placed at a notch centre
sits in the panel as modelled.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `panel_t` | 12–60 mm | Panel thickness and barrel diameter |
| `pin_d` | 4–16 mm | Hinge pin |
| `block_w` | 20–120 mm | Width of each block along the pin |
| `lock`, `lock_d` | on / off, 3–8 mm | The fold lock and its pin |
| `panel_w`, `panel_l` | 150–1200 mm, 150–1500 mm | Width along the hinge, and length from the axis to the free edge |
| `blocks`, `block_inset` | 2–4, 30–400 mm | Number of blocks, and the distance from each side edge to the nearest one |
| `side_gap` | 0.3–3 mm | Clearance between a block and each wall of its notch |
| `skid_h`, `skid_d` | 0–150 mm, 15–120 mm | The skid under the free edge (0 leaves the underside flat) |
| `axis_h` | 10–120 mm | Height of the hinge axis above the face the block is bolted to |
| `flange_l`, `flange_t`, `bolt_d` | 20–150 mm, 4–20 mm, 3.4–12.5 mm | The block's flange and its bolt holes |
| `cored`, `skin_t` | on / off, 2–30 mm | Pocket the underside, and the skin left on top |
| `rail_w`, `rail_start` | 8–100 mm, 10–400 mm | Width of each side rail, and the distance from the hinge axis to where it goes down to the skid |
| `rib_t`, `rib_pitch` | 2–30 mm, 20–300 mm | Thickness of the ribs and the largest distance between their centres |
| `side_bolts`, `side_bolt_d` | 0–6, 3.3–14 mm | Blind holes in each side edge, and their diameter (the tap drill: 5 for M6, 6.8 for M8, 8.5 for M10) |
| `side_bolt_first`, `side_bolt_pitch` | 15–600 mm, 10–300 mm | Distance from the hinge axis to the first side hole, and between holes |
| `side_bolt_z`, `side_bolt_l` | 0–60 mm, 5–60 mm | How far the row sits below the mid-plane, and the depth of each hole |
| `pad_screws`, `pad_screw_d` | 0–3, 3.3–14 mm | Vertical through holes at each end of the skid, and their diameter (the tap drill, as above) |
| `pad_first`, `pad_pitch` | 6–300 mm, 10–300 mm | Distance from the side edge to the first pad screw, and between them |

## Constraints

- The panel keeps 3 mm of material round the pin.
- With the lock on, the lock hole fits between the pin and the barrel surface.
- The outer notches keep 12 mm of panel to the side edge, and all notches
  keep 20 mm between them.
- The panel is long enough for its skid and its hinge edge.
- The axis stands 4 mm above the flange, and the flange reaches far enough
  behind the barrel for its bolts.
- A cored panel keeps 5 mm of pocket under the skin, 20 mm between its rails and
  20 mm between the hinge edge and the skid; the ribs keep room between them;
  the rails go down somewhere between the hinge edge and the skid.
- Each side hole keeps 3 mm of edge round it, 4 mm to its neighbour, to the free
  edge and to the notches, and 2 mm of rail behind it.
- Pad screws need a skid. Each hole keeps 3 mm of skid on every side, 4 mm to its
  neighbour and 2 mm to the side holes, and the rows of the two ends do not meet.
- A lock on a block set more than 150 mm in from the edge is flagged: the
  lock pin has to be that long.

## Making it

The panel is a board: plywood or a composite sheet with the hinge edge rounded
over, the notches cut, and the pin bore drilled through the knuckles (drill it
before cutting the notches, from both edges, so it runs true). A flat panel
with a metal or printed hinge strip glued to its edge gives the same shape.
The blocks print lying on a side, or are milled from bar.

This cartridge is a geometry family, not a rated platform. A panel that
carries a person is a structure: its span, the board, the pin, the blocks and
their bolts decide what it holds, and a folding edge is a place where a hand
can be caught. Whoever builds and uses it has to establish that it is strong
enough and guard the gap at the hinge.

## Interfaces

- **Panel hinge bore** (`panel_hinge`) and **block hinge bore**
  (`block_hinge`): the pin bore, an 8 mm ground shaft (`shaft-8mm`) when `pin_d`
  is 8 and a pin of its own size at 10, 12, 14 and 16 (`pin-10mm` to `pin-16mm`).
- **Panel hinge at the outer blocks** (`panel_hinge_a`, `panel_hinge_b`): the
  same axis, framed where a block's own `block_hinge` frame falls when the block
  sits centred in its notch. A block mates the panel here directly, with no
  offset to work out. The frame lies in the plane of the block's side face, so
  it stands in the open notch, `side_gap` away from the panel's own wall. Its
  type is `custom` for that reason: there is no face of the panel in that plane
  for the frame gate to measure, and it reports the two as unverified.
- **Side bolt rows** (`side_row_a` at -X, `side_row_b` at +X): the side edge at
  the middle of the row, facing out, with the frame's x axis along the row.
  Polarity female; `m8-screw-joint` at a 6.8 mm hole, `m5-screw-joint` at 4.2,
  `m6-screw-joint` at 5, `m10-screw-joint` at 8.5. The frame is on the edge
  whether or not the holes are drilled. The key does not check that a partner's
  row has the same count and pitch.
- **Deck face** (`deck_face`): the top of the panel.
- The pad screws have no interface: they press on a loose strip and mate nothing.
- **Block flange bolts** (`block_mount`): the underside of the block at the
  centre of its bolt pair (mid-way along the flange, behind the barrel), so a
  seat framed on its own hole pair puts the holes in line. Its
  size key follows `bolt_d`: an M5 screw joint at 5.5, M6 at 6.5 (the default),
  M8 at 8.5. Symmetry 2: the bolt pair reads the same after a half turn about
  the frame's normal, so the block bolts to a two-hole seat either way round,
  with the barrel on one side of the seat or on the other. An assembly's mate
  states which with `rotation_index` 0 or 1. The block itself is not
  symmetric; the number describes the bolt pattern, as it does on the other
  bolt-down feet in this commons.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
