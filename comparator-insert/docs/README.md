# Comparator insert · Inserto de comparación

Four through bores position a row of displacement sensors. The two Ø3.2 holes locate an independent support. The notch indexes the positive Y edge. The underside centre is at the origin and bores run along +Z. Length equals three pitches plus 18 mm. Presets include a compact and an expanded pattern. Instrument support, retention, isolation, bore fit and displacement transfer need separate verification. This part has no certified accuracy or load rating.

Cuatro orificios pasantes sitúan una fila de sensores de desplazamiento. Los dos orificios de Ø3.2 permiten ubicar un soporte independiente. La muesca marca el borde Y positivo. El centro de la cara inferior es el origen y los orificios siguen +Z. La longitud equivale a tres pasos más 18 mm. Hay variantes compacta y ampliada. Se deben verificar el soporte, la retención, el aislamiento, el ajuste y la transferencia del desplazamiento. La pieza carece de exactitud y capacidad de carga certificadas.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pitch` | Pitch (mm) · Paso (mm) | 9–24 | 1 | 12 |
| `breadth` | Width (mm) · Ancho (mm) | 12–26 | 1 | 14 |
| `thickness` | Thickness (mm) · Espesor (mm) | 6–20 | 1 | 12 |
| `bore_tenths` | Bore (0.1 mm) · Orificio (0.1 mm) | 32–52 | 1 | 41 |

## Presets · Variantes

| Preset | `pitch` | `breadth` | `thickness` | `bore_tenths` |
| :--- | :--- | :--- | :--- | :--- |
| Small · Pequeña | 9 | 12 | 6 | 32 |
| Large · Grande | 24 | 26 | 20 | 52 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `pitch - bore_tenths / 10 >= 3`: Keep at least 3 mm between neighboring seats. · Deja al menos 3 mm entre asientos vecinos.
- **Error** `breadth - bore_tenths / 10 >= 6`: Keep at least 3 mm beside each seat. · Deja al menos 3 mm a cada lado de los asientos.

## Near relatives in this commons

[`differential-probe-bridge`](../../differential-probe-bridge/) has four guides in the same line but is a plate that spans a joint, with four corner holes and larger bores. This insert is a narrow bar held on its own axis by two small holes.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
