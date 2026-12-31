# Pivot witness scale

Use this generic flat reference to compare angular displacement in a camera image. The face has a 12.4 mm sight opening at the origin, two 4.2 mm locating holes and recessed marks at one-degree intervals around the positive X axis. Long marks denote zero and multiples of five. Positive angles rotate toward positive Y. The plate lies in XY, with the engraved side at the selected positive Z thickness. At the defaults the plate measures 96 × 40 × 4 mm.

The radius sets the reading circle, and the plate expands to retain an edge allowance. Each tick extends 4 mm beyond the reading circle. Actual visibility, distortion, registration, mounting and the angular reference require independent checks. This part carries no structural load and supplies no certified measurement accuracy.

## Escala testigo de pivote

Referencia plana para comparar el ángulo en una imagen. La abertura de 12.4 mm se centra en el origen y dos orificios de 4.2 mm sirven para ubicar la placa. Las marcas se separan un grado desde el eje X positivo hacia Y positivo. Los trazos largos indican el cero y los múltiplos de cinco. El grabado se encuentra en la cara superior. Con los valores iniciales la placa mide 96 × 40 × 4 mm. La visibilidad, distorsión y alineación requieren comprobación. La placa no soporta cargas ni certifica exactitud.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `radius_mm` | Reading radius (mm) · Radio de lectura (mm) | 54–90 | 1 | 60 |
| `extent_deg` | Half range (°) · Semiamplitud (°) | 8–16 | 1 | 10 |
| `thickness_mm` | Thickness (mm) · Espesor (mm) | 3–10 | 1 | 4 |
| `recess_mm` | Engraving (mm) · Grabado (mm) | 0.4–1 | 0.1 | 0.6 |

## Presets · Variantes

| Preset | `radius_mm` | `extent_deg` | `thickness_mm` | `recess_mm` |
| :--- | :--- | :--- | :--- | :--- |
| Short scale · Escala corta | 54 | 8 | 3 | 0.5 |
| Long scale · Escala larga | 90 | 16 | 8 | 1 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `thickness_mm - recess_mm >= 2`: Keep at least 2 mm of plate under the marks. · Deja al menos 2 mm de placa bajo las marcas.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
