# Airship planter

A planter shaped as an airship. The envelope is the pot: an ellipsoid of revolution, open on top over the middle of its length, with a flat floor so it can stand on a sill. Two eyes on its nose and tail caps take the hanging cords. The gondola beneath is the drip tray and a second, shallow planter; two pylons rise from it and their split heads snap through holes in the envelope's floor. Three drain holes between the pylons drip into the gondola.

It was made as a storytelling prop for the nauta.quest landing, where an airship with a planted gondola carries the voyage through the air. It is a planter first.

## Parts

| Part | What it is | Bodies |
| --- | --- | ---: |
| `envelope` | Shell, flat floor with drains and snap holes, cord eyes, stern fins set as an X, nose nub and tail boss | 1 |
| `gondola` | Tray with window recesses, two pylons with split snap heads | 1 |

One frame for both. Millimetres. The envelope's axis runs along X with the nose towards −X; Z is up and the axis is at z = 0. The floor's underside is at −0.85 × the envelope radius; the gondola's rim hangs `gondola_gap` below it.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `envelope_len` | 180 | 120–260 | Over 250 mm warns: check your bed |
| `envelope_dia` | 80 | 50–110 | At most 0.6 of the length |
| `wall` | 2.4 | 1.6–4.0 | The floor is at least 3 mm |
| `opening` | 0.5 | 0.3–0.55 | Share of the length open on top; wider would notch the fins |
| `drain_dia` | 5 | 3–8 | Three drains |
| `cord_hole` | 4.5 | 3–8 | Eye holes for the hanging cord |
| `gondola_len` | 70 | 40–130 | At most 0.52 of the envelope's length, so the pylons land on the flat floor |
| `gondola_h` | 22 | 14–40 | |
| `gondola_gap` | 14 | 8–30 | Drop from the floor to the gondola's rim |
| `fit` | 0.3 | 0.1–0.6 | Radial gap between a pylon's 6 mm neck and its hole |

## Hanging and snapping

Tie a cord through each eye and gather the two lines above the opening. The snap heads are 1.4 mm wider than their holes and split so they close as they pass; push the gondola up until both click. The gondola hangs from the snaps, so keep it to the soil and water a shallow tray holds. The cartridge carries no load rating.

## Materials and printing

PETG or ASA. Wet soil is heavy and a warm sill softens PLA; the snap heads need a material that flexes without cracking. Print the envelope on its floor; the lower bulge overhangs and needs supports. Print the gondola upright with the pylons pointing up.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `stretch` | `envelope_len` 140 → 240 | 6 |

## Reproduction

```sh
y4d-spec check ./airship-planter --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest airship-planter/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
