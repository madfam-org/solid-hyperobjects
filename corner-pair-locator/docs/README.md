# Corner pair locator

Seat the plate on a loose, finished sample. The two short fences register at the axis origin and skip the first 10 mm along each edge. The first pin axis is at the selected offset and setback. The second is one pitch farther along X. Opposite hand reverses X and the associated fence.

Use only for a passive fit check. Two loose pins each combine a head, a shoulder and a narrower pilot. Bore diameter equals shoulder diameter plus 0.2 mm. Reach measures below the plate. Check the available recess depth, pilot clearance, corner radius, flatness, finger access, wear and fabrication tolerance independently. Remove both pins before moving the locator. Never use this pattern for guiding a powered cutter.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `offset_x` | Offset (mm) · Desfase (mm) | 22–200 | 0.1 | 40 |
| `pitch` | Pitch (mm) · Paso (mm) | 26–360 | 0.1 | 70 |
| `setback` | Inset (mm) · Retiro (mm) | 22–160 | 0.1 | 32 |
| `opposite` | Reverse X · Invertir X | 0–1 | 1 | 0 |
| `pilot` | Pilot diameter (mm) · Diámetro de punta (mm) | 3–9 | 0.1 | 5 |
| `shoulder` | Shoulder diameter (mm) · Diámetro del resalte (mm) | 7–16 | 0.1 | 10 |
| `reach` | Reach (mm) · Alcance (mm) | 6–22 | 0.1 | 14 |
| `step_z` | Step depth (mm) · Profundidad del escalón (mm) | 2–12 | 0.1 | 4 |

## Presets · Variantes

| Preset | `offset_x` | `pitch` | `setback` | `opposite` | `pilot` | `shoulder` | `reach` | `step_z` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 25 | 30 | 25 | 0 | 4 | 8 | 9 | 3 |
| Reversed · Invertido | 65 | 120 | 45 | 1 | 8 | 14 | 20 | 6 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `shoulder - pilot >= 2`: Increase step. · Aumenta el escalón.
- **Error** `reach - step_z >= 3`: Increase step. · Aumenta el escalón.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
