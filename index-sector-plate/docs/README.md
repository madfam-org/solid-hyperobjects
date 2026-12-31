# Three-position index sector / Sector de tres posiciones

This plate is the rotating leaf of a pinned adjustment. Its pivot is at (0,0), its mounting edge at X −44 mm and its axial extent runs from 0 to width along +Z. Index bores lie at −pitch, zero and +pitch about the pivot, on a circle of the selected radius. The neutral station points along +X. Parameters set the bore diameters directly. This is nominal geometry. Confirm pin alignment, holes, edge distances, positive retention and loads independently.

Esta placa es la hoja móvil de un ajuste por pasador. El pivote se sitúa en (0,0), el borde de montaje en X −44 mm y el espesor va de 0 al ancho sobre +Z. Los tres orificios están a −paso, cero y +paso sobre el radio seleccionado. La posición neutra apunta hacia +X. Los parámetros indican directamente los diámetros de los taladros. Verificar por separado alineación, taladros, distancias al borde, retención positiva y cargas.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `radius_mm` | Index radius (mm) · Radio de ajuste (mm) | 60–76 | 1 | 60 |
| `pitch_deg` | Angular step (°) · Paso angular (°) | 8–12 | 1 | 8 |
| `width_mm` | Axial width (mm) · Ancho axial (mm) | 12–56 | 1 | 44 |
| `index_mm` | Index bore diameter (mm) · Diámetro del orificio de ajuste (mm) | 4–6 | 1 | 5 |
| `shaft_mm` | Axle bore diameter (mm) · Diámetro del orificio central (mm) | 8–16 | 1 | 12 |

## Presets · Variantes

| Preset | `radius_mm` | `pitch_deg` | `width_mm` | `index_mm` | `shaft_mm` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Thin leaf · Hoja delgada | 60 | 9 | 12 | 4 | 8 |
| Wide leaf · Hoja ancha | 76 | 12 | 56 | 6 | 16 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `radius_mm * pitch_deg * 0.017453 - index_mm >= 3`: Less than 3 mm remain between neighboring index bores. · Quedan menos de 3 mm entre barrenos de posición vecinos.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
