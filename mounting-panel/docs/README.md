# Mounting Panel

A flat rectangular panel that carries one or two devices and is screwed down
along its two long edges, generated with **CadQuery** (B-Rep): a back plate for a
cabinet, a shelf over an opening, an equipment plate.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## What it needs to know

A panel joins two things that already have holes: what it is screwed to, and what
it carries. So the parameters are those holes.

- **The edge rows.** One row runs along X near the rear edge (toward -Y) and one
  near the front edge. Each has its own number of holes, its own inset from the
  edge and its own pitch. With the pitch at 0 the holes are **spread**: the two end
  holes sit as far from the short edges as the row sits from its long edge, and the
  rest divide the space between them evenly. One hole alone sits in the middle.
  Give a pitch when the row must match holes that exist; it is centred on the
  panel.
- **The device patterns.** Up to two rectangles of four holes, each with its centre
  measured from the middle of the panel. A pitch of 0 folds the rectangle into one
  line of two holes, for a device held by two screws.

The panel stands on Z = 0, centred on the origin, width along X and depth along Y.
Devices stand on top.

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `panel_w`, `panel_d`, `panel_t` | 60–1200 mm, 40–600 mm, 1.5–10 mm | Width, depth and thickness |
| `corner_r` | 0–50 mm | Radius of the corners |
| `edge_hole_d` | 2.5–12 mm | Clearance hole for every screw along the edges |
| `rear_holes`, `front_holes` | 0–12 | Holes in each row; 0 leaves the row out |
| `rear_inset`, `front_inset` | 3–100 mm | From the edge to its row |
| `rear_pitch`, `front_pitch` | 0–600 mm | Distance between holes; 0 spreads them over the width |
| `devices` | 0–2 | How many device patterns are drilled |
| `dev_a_x`, `dev_a_y`, `dev_b_x`, `dev_b_y` | ±600 mm, ±300 mm | Centre of each pattern |
| `dev_a_px`, `dev_a_py`, `dev_b_px`, `dev_b_py` | 0–1000 mm, 0–560 mm | Its pitches, across and front to back |
| `dev_a_d`, `dev_b_d` | 2.5–12 mm | Its clearance hole |
| `vents`, `vent_w`, `vent_l` | on / off, 4–9 mm, 15–80 mm | Rows of slots, and the width and length of each |

## Ventilation

With `vents` on, slots fill the space between the two rows of screws, wherever no
device stands. A slot that would reach within 3 mm of a device's rectangle is left
out whole, so a panel its devices fill has none. Slots are under 9.5 mm wide, which
keeps a finger out but not a wire or a tool: behind live parts, use a panel without
vents or a proper enclosure. A large panel spreads its slots, at most 40 across and
8 deep, instead of adding more.

## Constraints

- Every hole keeps 2 mm of panel to the edges, to the rounded corners and to the
  next hole.
- A row at a given pitch fits the width of the panel.
- Each device pattern stands between the two rows of screws, and the rectangles of
  the two devices do not overlap.
- Near a rounded corner the rules use a straight line instead of the arc. They can
  refuse a hole that would just fit; they do not accept one that would not.

## Making it

Cut it from sheet on a laser, a waterjet or a router, or mark the holes from the
drawing and drill them. Deburr both faces: cables run over them. Under a device,
use a nut and washer or a rivet nut; a panel this thin holds little thread.

This cartridge is a geometry family, not a rated support. A wide thin panel bends:
what it carries depends on its material, its thickness and how it is fixed, and has
to be established by whoever builds and uses it.

## Interfaces

- **Seat** (`seat`): the underside, facing down.
- **Edge rows** (`rear_row`, `front_row`): the underside at the middle of each row,
  facing down, with the frame's x axis along the row. Male.
- **Device patterns** (`device_a`, `device_b`): the top at the centre of each
  rectangle, facing up. Female. The frame is on the face whether or not the pattern
  is drilled; `devices` decides that.

The rows and the patterns carry the screw's size key by clearance hole:
`m3-screw-joint` at 3.4 mm, `m5-screw-joint` at 5.5, `m6-screw-joint` at 6.5,
`m8-screw-joint` at 8.5 and `m10-screw-joint` at 10.5. M4, at 4.5 mm, has no key in
the vocabulary yet. The key says nothing about pitches or the number of holes: a
partner has to match those too.

## Near relatives in this commons

- `sensor-mount-plate` is a small base, up to 100 mm, for one camera or sensor.
- `flange-plate` is round, with a bolt circle. `motor-mount` and `vesa-mount` carry
  one standard pattern each.
- `psu-mount` is a bracket for one family of power supplies, and `devboard-tray`
  holds a development board on standoffs.
- `outlet-plate` covers a wall box.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
