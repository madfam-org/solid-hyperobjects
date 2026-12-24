# Submersible hide

An aquarium cave and bubbler in one printed piece, shaped as a submersible. The hull is open underneath and stands on the substrate as a hide for small fish and shrimp; its portholes are the doors. The conning tower is a sealed air chamber: standard 4/6 mm airline tubing pushes into a socket at its rear, and the air leaves through a row of 1 mm holes on its top as a line of bubbles. Two vents on the hull's crown let trapped air out, so the piece sinks without ballast.

It was made as a storytelling prop for the nauta.quest landing, where the voyage dives under the waterline. It is aquarium hardware first.

## Frame

One part, `hull`, one body. Millimetres. The hull's axis runs along X with the bow towards −X; Z is up and z = 0 is the flat keel it stands on. The axis sits at 0.75 × the hull radius, so a quarter of the radius is cut away: that makes the keel and opens the cave to the substrate.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `length` | 140 | 80–220 | Bow to stern |
| `hull_dia` | 56 | 36–90 | At most half the length |
| `wall` | 2.4 | 1.6–4.0 | |
| `port_count` | 3 | 1–5 | Portholes per side |
| `port_dia` | 20 | 6–32 | Clamped so doors never merge and stay above the keel |
| `airline_od` | 6.0 | 4.0–7.0 | 4/6 mm (3/16 in) tubing is 6 mm outside |
| `grip` | 0.3 | 0.0–0.8 | How much smaller than the tubing the socket is |
| `bubble_holes` | 5 | 0–10 | 1 mm holes on the conning tower |

Size the doors to the animal: about one and a half times the body height of the fish that should get in, and smaller than the fish that should not.

## The air path

Tubing (Ø `airline_od`) → socket bore (Ø `airline_od − grip`, 7 mm deep) → a 2.5 mm passage → the sealed chamber in the conning tower → the bubble holes. The chamber's floor sits 1.5 mm above the cave's roof, so no air reaches the cave. A check valve on the airline outside the tank keeps water out of the pump.

## Materials

PETG, plain and uncoated, with no metal or wood fill. PLA slowly breaks down in warm water and ABS can leach additives. Rinse the part before it goes in. Print it standing on its keel. The crown of the cave's arch is a bridge about 0.7 × the hull's inner diameter wide; check it in the slicer and support it there if your printer needs it. The conning tower's roof is a 1.6 mm-walled bridge over the chamber.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `ports-open` | `port_dia` 6 → 24 | 6 |

## Reproduction

```sh
y4d-spec check ./submersible-hide --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest submersible-hide/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
