# Bore Datum Plate

Four nominal Ø12 mm through bores form a reference rectangle. The clipped corner keys the low X and low Y bore. The seating plane is Z = 0 and the origin lies at the center of the unclipped rectangle. Each bore center is 12 mm from its two nearest uncut edges. The plate spans the selected center spacings plus 24 mm in each direction. The thickness controls the length available for scans.

Use the plate to compare center coordinates, relative scale and squareness with an independently certified reference. A physical plate needs dimensional characterization and stable support. Nominal geometry or rendered plastic alone does not provide traceable calibration.

## Placa de referencia

Cuatro orificios pasantes de Ø12 mm forman un rectángulo. La esquina recortada identifica el orificio de X e Y menores. La base define Z = 0 y el origen está en el centro del rectángulo sin recorte. El ancho y el largo equivalen a las distancias entre centros más 24 mm. El espesor determina la longitud disponible para el barrido.

La comparación de centros, escala y perpendicularidad requiere una referencia certificada y un apoyo estable. Las dimensiones nominales no acreditan calibración.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `span_mm` | Horizontal spacing (mm) · Paso horizontal (mm) | 32–96 | 1 | 56 |
| `pitch_mm` | Vertical spacing (mm) · Paso vertical (mm) | 16–48 | 1 | 16 |
| `height_mm` | Plate thickness (mm) · Espesor (mm) | 5–16 | 1 | 8 |

## Presets · Variantes

| Preset | `span_mm` | `pitch_mm` | `height_mm` |
| :--- | :--- | :--- | :--- |
| Compact · Compacto | 32 | 16 | 5 |
| Wide span · Extendido | 96 | 48 | 16 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `span_mm - 12 >= 4 && pitch_mm - 12 >= 4`: Keep at least 4 mm between neighboring bores. · Deja al menos 4 mm entre barrenos vecinos.

## Near relatives in this commons

[`drill-guide`](../../drill-guide/) makes a grid of guide holes at one pitch. This plate has two independent spacings and a clipped corner that names each bore.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
