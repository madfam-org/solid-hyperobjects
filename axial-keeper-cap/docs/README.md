# Blind-pocket axial keeper

A rectangular plate closes one end of a shaft bore. The shaft tip can enter a central recess on the mounting face. Two circular through holes straddle the pocket. The opposite face remains closed.

## Geometry

All dimensions are in millimetres. The flat outer face lies on Z = 0. The pocket opens toward +Z. In the nominal preset the mounting face is at Z = 4. The central Ø15 recess extends to Z = 2.75. The two Ø4.5 holes lie at X = ±13 and Y = 0. The overall size is 38 × 20 × 4.

The pocket diameter plus twice the land dimension gives the center spacing. Add 12 to obtain plate length. The plate width equals pocket diameter plus five. Land measures from the edge of the pocket to the hole center. These dependencies preserve side and end material throughout the slider ranges.

## Limits

Match the receiver pattern, tip diameter, end travel, surface flatness and driver envelope separately. The model supplies one plate. It includes no shaft, threaded receivers, fastening specification, installation procedure, strength or retention rating.

## Uso

La cara exterior queda en Z = 0. El alojamiento ciego se abre hacia +Z. La distancia entre centros es el diámetro del rebaje más dos veces la distancia desde su borde al centro del orificio. Compruebe el juego axial, el diámetro del extremo, los anclajes y el acceso de la herramienta. Esta pieza no tiene una capacidad de carga certificada.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pocket_mm` | Pocket diameter (mm) · Diámetro del rebaje (mm) | 10–28 | 1 | 15 |
| `recess_mm` | Recess depth (mm) · Profundidad del rebaje (mm) | 0.5–2 | 0.25 | 1.25 |
| `thickness_mm` | Plate thickness (mm) · Espesor (mm) | 4–10 | 1 | 4 |
| `land_mm` | Hole center beyond pocket (mm) · Distancia al centro del orificio (mm) | 5–9 | 0.5 | 5.5 |

## Presets · Variantes

| Preset | `pocket_mm` | `recess_mm` | `thickness_mm` | `land_mm` |
| :--- | :--- | :--- | :--- | :--- |
| Compact · Compacta | 10 | 0.5 | 4 | 5 |
| Wide · Ancha | 28 | 2 | 10 | 9 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `thickness_mm - recess_mm >= 2`: Keep at least 2 mm of plate behind the pocket. · Deja al menos 2 mm de placa detrás del rebaje.
- **Error** `land_mm - 2.25 >= 2.5`: Keep at least 2.5 mm between the pocket and each hole. · Deja al menos 2.5 mm entre el rebaje y cada barreno.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
