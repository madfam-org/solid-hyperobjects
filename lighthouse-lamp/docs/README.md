# Lighthouse lamp

A table lamp whose printed body is a lighthouse. Everything electrical is stock: an E26/E27 lamp holder on a standard lamp nipple, and a certified cord set. The printed tower holds the nipple through its gallery deck and lets the cord out through a notch in the plinth. A translucent lantern stands in a locating ring on the deck and lifts off to change the bulb.

It was made as a storytelling prop for the nauta.quest landing, where a lighthouse marks the shore the voyage leaves and the coast it reaches. It is a lamp first.

## Parts

| Part | What it is | Bodies |
| --- | --- | ---: |
| `tower` | Plinth, tapered tower with raised bands, 45° corbel, gallery deck with a railed parapet, locating ring for the lantern | 1 |
| `lantern` | Glazing with prism rings and eight mullions, eave, vented roof, ball finial | 1 |

Both parts share one frame. The origin is the centre of the plinth's underside, Z is up, and the deck's underside is at `tower_h`. The lantern stands 0.2 mm above the deck, so the two parts never touch in a merged render.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `tower_h` | 180 | 120–260 | Plinth underside to deck underside |
| `base_dia` | 130 | 90–180 | Tower diameter above the plinth |
| `top_dia` | 76 | 56–120 | Tower diameter under the corbel; at least 10 mm under `base_dia` |
| `bands` | 3 | 0–8 | Raised bands, 1.2 mm proud |
| `wall` | 2.4 | 1.6–4.0 | Tower and lantern wall |
| `bulb_dia` | 45 | 35–70 | G45 is 45 mm; A60/A19 is 60 mm |
| `bulb_len` | 78 | 55–120 | Overall bulb length, base included |
| `lens_rings` | 6 | 0–12 | Prism rings on the lantern |
| `nipple_dia` | 10.6 | 9.8–13.0 | Hole for the lamp nipple |
| `cord_notch` | 7 | 5–10 | Width of the cord exit |
| `fit` | 0.4 | 0.2–0.8 | Radial gap between lantern and ring |

The lantern is sized from the holder and the bulb: its inside radius is the larger of the holder (40 mm) and the bulb, halved, plus 8 mm of air. Its glazing height is the holder's 38 mm, plus the bulb's length less the 20 mm that sits in the holder, plus 12 mm. The deck grows with the lantern, so a large bulb gives a wider gallery and a deeper corbel.

## Standards

- **Lamp holder:** IEC 60061 E26/E27. The cartridge does not model the holder; any holder with a threaded nipple entry fits.
- **Lamp nipple:** M10x1 (Europe) and 1/8 IPS lamp pipe (Americas) are both about 10.3 mm across; the default 10.6 mm hole takes either.

## Materials and safety

Print in PETG or ASA, never PLA: PLA softens near 55–60 °C. Print the lantern in translucent PETG. Use LED bulbs of 9 W or less. Wire it only with a certified holder and cord set, with the cord's strain relief inside the tower. This is a printed enclosure, not a rated luminaire.

## Animations

| Id | Sweep | Frames |
| --- | --- | ---: |
| `rise` | `tower_h` 120 → 240 | 6 |
| `lens` | `lens_rings` 0 → 12 | 7 |

## Reproduction

```sh
y4d-spec check ./lighthouse-lamp --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest lighthouse-lamp/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
