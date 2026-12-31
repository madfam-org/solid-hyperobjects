# Reference array plate · Placa para matriz de referencia

Four parallel guide bores cross the centre between two open windows. Two outboard rows each take two reference probes. An independently supported target at each corner lets an observer check relative translation, tilt and disagreement between the two reference slopes. Collinear central probes alone cannot test that disagreement. The plate requires independent support, alignment, cable routing, retention and stiffness checks. It does not define a calibrated measurement system.

Cuatro guías paralelas atraviesan la franja central entre dos ventanas. Cada fila exterior recibe dos sondas de referencia. Un blanco con soporte independiente en cada esquina permite verificar el desplazamiento, la inclinación y el desacuerdo entre las pendientes de las filas exteriores. Las sondas centrales por sí solas no detectan ese desacuerdo. Se deben verificar el soporte independiente, la alineación, los cables, la retención y la rigidez. La placa no constituye un sistema calibrado.

| Feature · Elemento | Geometry · Geometría (mm) |
|---|---|
| Origin · Origen | Bottom centre · Centro inferior |
| Length · Largo L | 3 × pitch + 48 |
| Width · Ancho W | 2 × offset + 24 |
| Central bores · Guías centrales | X ±pitch/2, ±3 × pitch/2, Y 0 |
| Reference bores · Guías de referencia | X ±(1.5 × pitch + 6), Y ±offset |
| Guide diameter · Diámetro de guía | bore_tenths / 10 |
| Support holes · Pasos de soporte | Ø5.5, X ±(L/2 − 8), Y ±offset |
| Windows · Ventanas | (L − 26) × (offset − 26), R5, Y ±offset/2 |
| Orientation · Orientación | R3, X 0, Y +W/2 |

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pitch` | Signal pitch (mm) · Paso de señal (mm) | 10–24 | 1 | 12 |
| `offset` | Reference offset (mm) · Distancia de referencia (mm) | 44–86 | 1 | 64 |
| `thickness` | Thickness (mm) · Espesor (mm) | 8–20 | 1 | 12 |
| `bore_tenths` | Guide diameter (0.1 mm) · Diámetro de guía (0.1 mm) | 52–86 | 1 | 82 |

## Presets · Variantes

| Preset | `pitch` | `offset` | `thickness` | `bore_tenths` |
| :--- | :--- | :--- | :--- | :--- |
| Small · Pequeña | 10 | 44 | 8 | 52 |
| Large · Grande | 24 | 86 | 20 | 86 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `pitch - bore_tenths / 10 >= 3`: Less than 3 mm remain between neighboring guides. · Quedan menos de 3 mm entre guías vecinas.

## Near relatives in this commons

[`differential-probe-bridge`](../../differential-probe-bridge/) has the same central row without the reference rows and the windows.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
