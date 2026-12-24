# Terrace planter

Stacking planters that step back into terraces. Each tier is a square planter, `step` narrower on every side than the one below. Four posts inside a tier carry the tier above on pins that pass through holes in its floor. The upper tier therefore sits inside the lower tier's rim, and its five drain holes empty onto the soil beneath: water the top tier and the water cascades down. The top tier has no posts. Every tier prints flat on its floor, pins up, without supports.

It was made as a storytelling prop for the nauta.quest landing, whose coast is built of terraced buildings under planted roofs. It is a planter first.

## Modes

| Mode | Part | What it is | Bodies |
| --- | --- | --- | ---: |
| `stack` | `stack` | Every tier in place, each 0.2 mm above the posts below so no two touch | `tiers` |
| `tier` | `tier` | One tier, `tier_index` (0 is the bottom), in its print frame | 1 |

Millimetres, Z up, the origin at the centre of the bottom tier's underside. In `tier` mode the chosen tier's own underside is at z = 0.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `base` | 220 | 120–250 | Outside side of the bottom tier |
| `step` | 25 | 15–45 | How much narrower each tier is, on every side |
| `tiers` | 3 | 1–5 | The top tier must stay at least 60 mm wide |
| `tier_h` | 60 | 35–100 | |
| `wall` | 2.4 | 1.6–4.0 | The floor is at least 3 mm |
| `drain_dia` | 6 | 3–10 | Five holes on the axes, clear of every post and pin |
| `tier_index` | 0 | 0–4 | Which tier the `tier` mode prints |
| `fit` | 0.3 | 0.1–0.6 | Radial clearance of an 8 mm pin in its floor hole |

Posts are 16 mm across and stand on the diagonals, `INSET` = 8 + `wall` + 2 mm in from the next tier's corners. Pins run through the floor above and 3 mm into its soil.

## Materials and printing

PETG or ASA. Wet soil, sun and years outdoors soften and creep PLA. Print each tier on its floor. The bottom tier drains onto whatever it stands on, so set it in a saucer indoors.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `rise` | `tiers` 1 → 4 | 4 |

## Reproduction

```sh
y4d-spec check ./terrace-planter --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest terrace-planter/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
