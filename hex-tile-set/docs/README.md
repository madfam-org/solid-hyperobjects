# Hex tile set

Hexagonal tiles joined by butterfly keys. Each tile is a hexagonal prism with a dovetail pocket under every one of its six edges, open to the underside. A bowtie key pressed into two facing pockets locks two tiles flush, edge to edge: pulled apart, the key's wide ends catch on the pockets' narrow necks. The tops stay clean, with an optional recess for a cork or felt inlay. One file makes coasters, a desk tray or wall tiles, and a set grows from a centre tile ring by ring, like a honeycomb.

It was made as a storytelling prop for the nauta.quest landing, where the hexagonal comb («Panal») comes together at the end of the voyage. It is a tile set first.

## Modes

| Mode | Part | What it is | Bodies |
| --- | --- | --- | ---: |
| `set` | `set` | The tiles of `rings` rings and the keys of every inner edge, spread by `explode` | 12·rings² + 6·rings + 1 (19 or 61) |
| `tile` | `tile` | One tile, underside at z = 0 | 1 |
| `key` | `key` | One key lying flat at z = 0 | 1 |

Millimetres, Z up. A tile's vertices point along ±X and its edges face 30° + 60°·i. In the set the tiles stand 0.1 mm apart and every key sits clear of its pockets, so no two bodies touch at any value of `explode`. As `explode` rises from 0 the keys first drop out of their pockets (up to 0.3), and only then do the tiles move apart, so a key never moves sideways while it is still in its pockets.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `tile_ff` | 90 | 40–150 | Across the flats; 90 mm makes a coaster about 104 mm point to point |
| `tile_t` | 6 | 4–12 | |
| `key_depth` | 3 | 2–10 | Pocket depth from the underside; at most `tile_t` − 1.5. The key is 0.4 mm thinner |
| `inlay_depth` | 1.0 | 0–3 | Top recess, 5 mm in from the edges; 0 for none. Pockets and recess keep 1.2 mm between them |
| `rings` | 1 | 1–2 | 7 or 19 tiles |
| `explode` | 0 | 0–1 | Set view only |
| `fit` | 0.15 | 0.08–0.4 | How much the key is undersized all round |

The key's waist is 0.12 × `tile_ff`, its ends 0.22 × `tile_ff`, and it reaches 0.12 × `tile_ff` into each tile.

## Assembling

Lay the tiles face down, butted together, and press a key into each pair of facing pockets. Raise `fit` if the keys are too tight for your printer and material; a drop of glue makes a joint permanent. For wall tiles, mount the assembled panel with removable adhesive strips on the back.

## Materials

PLA, PETG or ASA for a desk or a wall. For coasters under hot drinks, PETG or ASA: PLA softens near 55–60 °C. Print the keys in the same material as the tiles so that they shrink alike. Print tiles underside down; each pocket's ceiling is a short bridge.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `assemble` | `explode` 1 → 0 | 6 |

The endpoints are written `1.0` and `0.0`: the flipbook keeps integer endpoints integral, and `1` → `0` would round every frame to whole or exploded.

## Reproduction

```sh
y4d-spec check ./hex-tile-set --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest hex-tile-set/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
