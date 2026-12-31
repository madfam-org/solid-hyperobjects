# Twin cup pressure plate

The flat face spreads contact over a support. The opposite face has two cylindrical seats for flat screw tips. The local origin is the middle of the flat face. The plate extends along positive Z, with the seats opening upward at the top surface. Dimensions are in millimeters. Seat centers are at half the pitch on either side of the origin along Y. The length is the pitch plus 40 mm.

The default 70 × 80 × 10 mm plate has two 12 mm seats, each 4 mm deep. Establish actual tip diameter, alignment, material, contact pressure, retention and manufacturing tolerances independently. No rated capacity or clamp preload is supplied.

## Español

La cara plana distribuye el contacto sobre el apoyo. La cara opuesta tiene dos alojamientos cilíndricos para puntas planas de tornillo. El origen local está en el centro de la cara plana. La placa se extiende en Z positivo y los alojamientos se abren hacia arriba. Las dimensiones se expresan en milímetros. Los centros se ubican a medio paso en ambos sentidos del eje Y. La longitud es el paso más 40 mm.

La placa inicial de 70 × 80 × 10 mm tiene dos alojamientos de 12 mm de diámetro y 4 mm de profundidad. Se deben verificar el diámetro de punta, la alineación, el material, la presión de contacto, la retención y las tolerancias de fabricación. No se especifican capacidad de carga ni precarga.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `width_mm` | Width (mm) · Ancho (mm) | 40–110 | 5 | 70 |
| `pitch_mm` | Pitch (mm) · Paso (mm) | 30–80 | 5 | 40 |
| `thickness_mm` | Plate thickness (mm) · Espesor (mm) | 8–18 | 1 | 10 |
| `seat_mm` | Seat diameter (mm) · Diámetro del alojamiento (mm) | 8–20 | 1 | 12 |
| `depth_mm` | Seat depth (mm) · Profundidad del alojamiento (mm) | 2–6 | 1 | 4 |

## Presets · Variantes

| Preset | `width_mm` | `pitch_mm` | `thickness_mm` | `seat_mm` | `depth_mm` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Compact · Compacta | 40 | 30 | 8 | 8 | 2 |
| Wide · Ancha | 110 | 80 | 18 | 20 | 6 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `thickness_mm - depth_mm >= 3`: Keep at least 3 mm of plate under each seat. · Deja al menos 3 mm de placa bajo cada asiento.
- **Error** `pitch_mm - seat_mm >= 6`: Keep at least 6 mm between the seats. · Deja al menos 6 mm entre los asientos.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
