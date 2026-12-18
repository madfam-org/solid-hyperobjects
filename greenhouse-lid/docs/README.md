# Greenhouse lid

A gabled greenhouse lid for a standard 1020 seed tray: a humidity dome built as a small greenhouse, with vents that open. A 1020 tray is about 10.75 × 21 in to 10.75 × 21.25 in outside (273 × 533–540 mm), so the lid is cut into pieces that each fit a 256 mm bed:

- **Bays.** `bays` bays along the tray, each of two side pieces (a skirt, a wall and half the roof) that meet at the ridge. A ledge inside each piece rests on the tray's rim while the skirt hangs outside it. Every side piece carries a lap at its +X end that the next bay slides under.
- **Ridge caps.** One per bay, clipped over the two roof lips at the ridge.
- **Gables.** Four halves close the ends; each has a flange that slips inside the end bay.
- **Vents.** A flap per bay on the south slope covers a window in the roof. It is hinged near the ridge on a length of 1.75 mm filament threaded through printed knuckles.

Lift one bay off to tend the seedlings. Open the vents as the seedlings harden off, to let damp air out.

It was made as a storytelling prop for the nauta.quest landing, whose coast has a greenhouse among its gardens. It is a propagation lid first.

## Parts

| Part | What it is | Bodies |
| --- | --- | ---: |
| `sides` | Side pieces, north and south (the south ones vented) | 2 × `bays` |
| `ridges` | Ridge caps | `bays` |
| `vents` | Vent flaps | `bays` |
| `gables` | Gable halves | 4 |
| `tray` | **Reference, not printed:** the 1020 tray | 1 |

One frame for all of them: millimetres, Z up, X along the tray, the vents on −Y (the south in the northern hemisphere). The origin is the centre of the tray's underside. Every piece clears every other piece and the tray by at least 0.2 mm, so no two bodies touch. Print each side piece standing on one end face, its section flat on the bed; print the gables flat and the caps and flaps flat.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `tray_w` | 273 | 250–300 | The tray's outside at the rim; measure yours |
| `tray_l` | 540 | 500–560 | 533 to 540 mm by maker |
| `tray_h` | 63 | 40–80 | |
| `bays` | 4 | 3–6 | More bays, shorter pieces |
| `wall_h` | 60 | 30–120 | Side wall above the rim |
| `pitch` | 35 | 25–45 | Roof pitch |
| `wall` | 1.6 | 1.2–3.0 | Thin, clear walls let the most light through |
| `vent` | 20 | 0–60 | Vent opening |
| `vent_depth` | 50 | 30–80 | The window's depth down the roof; the window is 0.6 × the bay long, at most 80 mm |
| `clear` | 1.5 | 0.8–3.0 | Between the skirt and the tray's rim |
| `fit` | 0.2 | 0.1–0.5 | Ridge cap on the lips |

The manifest warns when a bay piece would be longer than 240 mm, or when a side piece's section might not fit a 256 mm bed.

## Standards

The 1020 tray (10 × 20 in nominal) is the common propagation-tray footprint; makers differ by a few millimetres, so set `tray_w`, `tray_l` and `tray_h` from your tray. `seed-tray` in this commons sits inside one. The vent hinge pin is a length of 1.75 mm 3D-printer filament.

## Materials

Clear or translucent PETG: it lets light through, takes the humidity and the sun, and flexes at the ridge caps without cracking. Print thin walls with no infill.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `vent` | `vent` 0 → 60 | 7 |

## Reproduction

```sh
y4d-spec check ./greenhouse-lid --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest greenhouse-lid/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
