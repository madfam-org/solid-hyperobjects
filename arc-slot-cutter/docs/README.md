# Arc slot cutter / Volumen de ranura circular

Subtract this positive volume from a plate to model a round-ended slot. In XY the disk center follows a circle about (0,0) through angles from minus to plus the half sweep. Zero points along +X. The disk diameter equals the slot width. The extrusion starts at Z zero and ends at the specified depth. Keep enough extra depth for boolean overlap. Actual pin travel also depends on diameter and registration. Check walls, tolerances, stops and loads separately. Dimensions are in mm and degrees.

Sustraer este volumen positivo de una placa para modelar una ranura con extremos redondos. En XY el centro del disco recorre un círculo alrededor de (0,0) entre ambos límites de la semiamplitud. El ángulo cero apunta hacia +X. El diámetro del disco es el ancho de la ranura. La extrusión comienza en Z cero y termina en la profundidad indicada. Prever solape para la sustracción. El recorrido del pasador depende también de su diámetro y alineación. Comprobar paredes, tolerancias, topes y cargas por separado. Dimensiones en mm y grados.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `radius_mm` | Arc radius (mm) · Radio del arco (mm) | 24–64 | 1 | 42 |
| `half_deg` | Half sweep (°) · Semiamplitud (°) | 5–35 | 0.05 | 8.15 |
| `width_mm` | Slot width (mm) · Ancho de ranura (mm) | 4–10 | 0.02 | 5.78 |
| `depth_mm` | Depth (mm) · Profundidad (mm) | 6–64 | 1 | 46 |

## Presets · Variantes

| Preset | `radius_mm` | `half_deg` | `width_mm` | `depth_mm` |
| :--- | :--- | :--- | :--- | :--- |
| Thin plate · Placa delgada | 24 | 25 | 4 | 6 |
| Long arc · Arco largo | 54 | 22 | 8 | 64 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `radius_mm - width_mm / 2 >= 10`: The slot comes too close to the pivot center: keep 10 mm. · La ranura queda demasiado cerca del centro de giro: deja 10 mm.
- **Warning · Aviso** `2 * radius_mm * half_deg * 0.017453 >= width_mm`: The pin travels less than one slot width: the slot is almost a round hole. · El pasador recorre menos que el ancho de la ranura: es casi un barreno redondo.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
