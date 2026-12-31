# Shallow Socket Plinth · Base para cavidad poco profunda

## English

A straight round plug and flat shoulder locate a rectangular sample in an open pocket. The origin is the center of the plug bottom. X runs across the foot and Y follows its depth. All dimensions are mm. The foot rests at Z equal to plug length plus flange thickness minus pocket depth.

1. Measure the receiving bore, clear depth and flat annulus around its mouth. Select a smaller plug diameter and a shorter plug length so the shoulder can sit flat. The shoulder needs support outside the bore.
2. Measure the **bottom face** of the sample. Enter the footprint before clearance. The generator adds twice the side gap to each dimension. Square inside corners leave extra space around a rounded foot. Include any machining radius or printed corner bulge when checking a physical specimen.
3. Check the section in the slicer. The flange overhangs the narrower plug. Reversing it puts the pocket roof over a void. Plan support or another process for a disposable coupon. Check the resulting gaps on inert samples. The seat is loose and has no locking or anti-rotation feature. It has no load or retention rating.

## Español

Una espiga cilíndrica y una pestaña plana sitúan una muestra rectangular en un rebaje abierto. El origen está en el centro de la cara inferior de la espiga. X corresponde al ancho del pie e Y a su fondo. Las medidas están en mm. El pie apoya a una altura Z igual a la longitud de espiga más el espesor de pestaña menos la profundidad del rebaje.

1. Mide el diámetro interior, la profundidad libre y el anillo plano alrededor de la boca. Elige una espiga de diámetro y longitud menores para apoyar la pestaña fuera de la cavidad.
2. Mide la **cara inferior** de la muestra. Introduce las dimensiones sin holgura. El generador suma dos veces la holgura lateral a cada medida. Las esquinas rectas dejan más espacio alrededor de un pie redondeado. Comprueba los radios de mecanizado o el material acumulado al imprimir.
3. Revisa la sección en el laminador. La pestaña sobresale de la espiga. Al invertir la pieza, el techo del rebaje queda sobre un hueco. Prevé soportes u otro proceso para una probeta. Comprueba las holguras con muestras inertes. El asiento queda libre, sin cierre ni bloqueo de giro. No se ha establecido capacidad de carga ni de retención.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `spigot_d` | Spigot diameter (mm) · Diámetro de espiga (mm) | 32–150 | 0.5 | 68 |
| `spigot_h` | Spigot length (mm) · Longitud de espiga (mm) | 4–28 | 0.5 | 9 |
| `flange_d` | Flange diameter (mm) · Diámetro de pestaña (mm) | 40–180 | 0.5 | 84 |
| `flange_h` | Flange thickness (mm) · Espesor de pestaña (mm) | 4–20 | 0.5 | 8 |
| `foot_w` | Foot width along X (mm) · Ancho del pie en X (mm) | 8–120 | 0.5 | 36 |
| `foot_d` | Foot depth along Y (mm) · Fondo del pie en Y (mm) | 8–120 | 0.5 | 44 |
| `clearance` | Seat gap per side (mm) · Holgura lateral por lado (mm) | 0.1–2 | 0.1 | 0.5 |
| `seat_depth` | Pocket depth (mm) · Profundidad del rebaje (mm) | 1–12 | 0.5 | 3 |

## Presets · Variantes

| Preset | `spigot_d` | `spigot_h` | `flange_d` | `flange_h` | `foot_w` | `foot_d` | `clearance` | `seat_depth` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Compact foot · Pie compacto | 46 | 6 | 58 | 6 | 22 | 28 | 0.4 | 2 |
| Wide foot · Pie ancho | 90 | 12 | 112 | 12 | 64 | 58 | 0.8 | 5 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `flange_d >= spigot_d + 8`: Keep a radial shoulder of at least 4 mm. · Deja al menos 4 mm de apoyo radial.
- **Error** `flange_h >= seat_depth + 2`: Keep at least 2 mm of flange below the pocket. · Deja al menos 2 mm de pestaña bajo el rebaje.
- **Error** `(foot_w + 2 * clearance) * (foot_w + 2 * clearance) + (foot_d + 2 * clearance) * (foot_d + 2 * clearance) <= (flange_d - 6) * (flange_d - 6)`: Leave 3 mm or more between the seat corners and the perimeter. · Deja al menos 3 mm entre las esquinas del asiento y el perímetro.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
