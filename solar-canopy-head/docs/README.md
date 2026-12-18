# Solar canopy head

A tilting post-top mount that turns two lengths of standard PVC pipe and a small framed solar panel into a solar canopy. Four printed pieces:

- a **cap** that slips over the post and carries two hinge lugs;
- a **hinge block** that holds a cross-bar of the same pipe and tilts on one M6 bolt with a wing nut;
- two **end clamps** that slide along the cross-bar and hook over the two ends of the panel's frame.

The panel rests on the clamps' shelves and is held at its frame border, clear of the cells, the way rail end-clamps hold a module. An M5 set screw through each clamp's sleeve fixes it on the cross-bar once it is at the panel's length.

It was made as a storytelling prop for the nauta.quest landing, whose coast stands under solar canopies. It is a panel mount first.

## Parts

| Part | What it is | Bodies |
| --- | --- | ---: |
| `cap` | Sleeve on the post, two hinge lugs | 1 |
| `hinge_block` | Centre lug on the bolt, saddle for the cross-bar | 1 |
| `clamps` | East and west end clamps (mirror images) | 2 |
| `crossbar` | **Reference, not printed:** the cross-bar pipe | 1 |
| `post` | **Reference, not printed:** the post pipe | 1 |
| `panel` | **Reference, not printed:** the module | 1 |

One frame for all of them: millimetres, Z up, the origin at the centre of the post's top. The hinge axis runs along X, 15 mm above the post. The panel tilts about it, its face turning towards −Y, which is south in the northern hemisphere. The reference panel floats 0.2 mm above the shelves, and every printed part clears every other part and every reference at every tilt, so no two bodies touch.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `tilt` | 20 | 0–60 | A tilt near your latitude collects the most over a year |
| `panel_l` | 350 | 200–700 | Along the cross-bar; cut the cross-bar 8 mm shorter |
| `panel_w` | 250 | 150–550 | |
| `frame_t` | 25 | 15–40 | Depth of the module's aluminium frame |
| `pipe_od` | 21.3 | 16–34 | 1/2 in PVC (IPS) is 21.3 mm; 3/4 in is 26.7 mm |
| `bolt_d` | 6 | 5–8 | The hinge bolt |
| `post_len` | 240 | 60–600 | Only the reference post shown |
| `fit` | 0.3 | 0.1–0.8 | Radial on the pipes, and at the frame's end and face |

Each hook reaches 6 mm over the frame's front lip; most small modules keep at least that much frame border clear of cells. Check yours before printing.

## Limits

This is a mount for small panels on a light post. Over 0.2 m² of panel the manifest warns: wind on a PVC post wants bracing, a metal post, or a lower canopy. The cartridge carries no wind, load or electrical rating. Run the wiring down inside the post, and fuse it as the panel's maker specifies.

## Materials

ASA first for UV resistance, PETG second; not PLA, which creeps and goes brittle outdoors. Print with at least four walls, the clamps on their side with the hook flat.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `tilt` | `tilt` 0 → 60 | 7 |

## Reproduction

```sh
y4d-spec check ./solar-canopy-head --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest solar-canopy-head/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
