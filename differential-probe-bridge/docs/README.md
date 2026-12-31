# Differential probe bridge · Puente diferencial de sondas

A single guide plate registers four parallel probes across a joint for simultaneous readings. Two points on each side define a local slope. Extrapolate both slopes to the plate centre to compare motion there. This is a layout reference for an independent metrology support. It provides no probe clamping, rigidity rating or specified fit.

Una placa guía sitúa cuatro sondas paralelas alrededor de una unión. Dos puntos a cada lado permiten estimar la pendiente local y extrapolar el movimiento hasta el centro de la placa. Es una referencia de distribución para un soporte metrológico independiente. Faltan la sujeción de las sondas, la evaluación de la rigidez y la especificación del ajuste.

| Geometry · Geometría | mm |
|---|---|
| Length · Longitud | 3 × pitch + 32 |
| Guide centres X · Centros de guías en X | ±pitch/2, ±3 × pitch/2 |
| Guide diameter · Diámetro de guía | bore_tenths / 10 |
| Four Ø5.5 support holes · Cuatro pasos de soporte Ø5.5 | X ±(length/2 − 8), Y ±(breadth/2 − 10) |
| Datum · Origen | Underside centre · Centro inferior |
| Witness notch · Muesca de referencia | X 0, Y +breadth/2, R2.5 |

Check probe stem and housing clearances, stroke, mounting envelope, temperature and compliance independently. Hole sizes are design values. The length follows the pitch.

Verifica por separado el paso de vástagos y cuerpos, la carrera, el espacio de montaje, la temperatura y la deformación del soporte. Los diámetros son valores de diseño. La longitud depende del paso.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pitch` | Probe pitch (mm) · Paso entre sondas (mm) | 12–40 | 1 | 12 |
| `breadth` | Width (mm) · Ancho (mm) | 36–70 | 1 | 44 |
| `thickness` | Thickness (mm) · Espesor (mm) | 8–22 | 1 | 12 |
| `bore_tenths` | Guide diameter (0.1 mm) · Diámetro de guía (0.1 mm) | 62–92 | 1 | 82 |

## Presets · Variantes

| Preset | `pitch` | `breadth` | `thickness` | `bore_tenths` |
| :--- | :--- | :--- | :--- | :--- |
| Small · Pequeña | 12 | 36 | 8 | 62 |
| Large · Grande | 40 | 70 | 22 | 92 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `pitch - bore_tenths / 10 >= 3`: Less than 3 mm remain between neighboring guides. · Quedan menos de 3 mm entre guías vecinas.

## Near relatives in this commons

[`comparator-insert`](../../comparator-insert/) is a narrow bar for smaller probes, held by two holes on its own axis. [`reference-array-plate`](../../reference-array-plate/) adds a row of reference probes on each side.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
