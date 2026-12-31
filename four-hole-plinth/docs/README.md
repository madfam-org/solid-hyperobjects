# Four-hole plinth

> **Not admitted.** This design is kept on this branch only and is not part of the library. [`mounting-panel`](../../mounting-panel/) already makes the same family of part, a rectangular plate with a rectangle of four holes: set its two rows of edge screws to 0 holes, one device, and a corner radius of 0. Two limits stop it from reaching this design: its thickness ends at 10 mm (this plate goes from 8 to 24 mm) and its device holes end at 12 mm (these go from 10 to 22 mm). [`CONTRIBUTING.md`](../../CONTRIBUTING.md) asks for a near-duplicate to extend the existing cartridge instead of opening a second slug, so the way to use this work is to raise those two limits in `mounting-panel` and add these three sizes to it as presets.

Rectangular plate for studying bolt patterns. The origin is the centre of the bottom face. The four through holes sit at half the X and Y pitches in each quadrant. Edge distance measures from each hole axis to the nearest edge. Overall width and depth equal the respective pitch plus twice the edge distance. Dimensions are in millimetres.

OpenSCAD and CadQuery share a default 220 × 200 × 16 plate with four Ø14 holes on 160 × 140 centres. Compact and wide presets exercise the two parameter extremes. Verify actual fits, loading, base material, fasteners, welds, finish, tolerances and tool access separately. No anchorage or structural capacity is specified.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pitch_x_mm` | X pitch (mm) · Paso X (mm) | 100–240 | 10 | 160 |
| `pitch_y_mm` | Y pitch (mm) · Paso Y (mm) | 100–240 | 10 | 140 |
| `edge_mm` | Edge distance (mm) · Distancia al borde (mm) | 20–50 | 5 | 30 |
| `thickness_mm` | Thickness (mm) · Espesor (mm) | 8–24 | 2 | 16 |
| `bore_mm` | Bore diameter (mm) · Diámetro (mm) | 10–22 | 2 | 14 |

## Presets · Variantes

| Preset | `pitch_x_mm` | `pitch_y_mm` | `edge_mm` | `thickness_mm` | `bore_mm` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Compact · Compacta | 100 | 100 | 20 | 8 | 10 |
| Wide · Ancha | 240 | 240 | 50 | 24 | 22 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `edge_mm >= bore_mm`: The holes are closer to the edge than one bore diameter. · Los barrenos están a menos de un diámetro del borde.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
