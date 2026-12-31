# Shaft Station Comb

This removable marker sits along the edge of an inspection fixture. The deeper center V identifies the midpoint. Two shallower V marks identify the flanking inspection stations. Distances are in millimetres. The part has no measurement or clamping function.

The origin is the midpoint of the support edge, at the seating plane. Positive X follows the shaft, Y points inward, Z points upward. The comb extends 8 mm inward and 3 mm outward with the lip below the front edge. Overall length is twice the pitch plus 18 mm. The nominal 47 mm body leaves 0.5 mm per end in a centered 48 mm recess. Establish actual station coordinates independently. Edge seating does not fix the origin along X.

The pitch ranges from 8 to 24 mm in 0.5 mm steps. The height ranges from 10 to 24 mm and the lip drop from 3 to 9 mm in whole millimetres. Select the host recess and support thickness to suit. Check probe access and substrate flatness independently at each size. The model includes no process allowance or calibration.

## Español

El peine se apoya en el borde de un dispositivo de inspección. La V central más profunda identifica el centro. Las otras dos marcas indican las posiciones laterales. El eje X sigue el eje de la muestra. El apoyo en el borde no fija el origen longitudinal. Registra las coordenadas con un instrumento independiente y verifica el espacio de las sondas.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pitch_mm` | Station pitch (mm) · Paso entre marcas (mm) | 8–24 | 0.5 | 14.5 |
| `height_mm` | Witness height (mm) · Altura de marca (mm) | 10–24 | 1 | 16 |
| `lip_mm` | Lip drop (mm) · Altura de labio (mm) | 3–9 | 1 | 5 |

## Presets · Variantes

| Preset | `pitch_mm` | `height_mm` | `lip_mm` |
| :--- | :--- | :--- | :--- |
| Compact · Compacto | 8 | 10 | 3 |
| Wide span · Extendido | 24 | 24 | 9 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `pitch_mm - 5 >= 3`: Keep at least 3 mm of flat edge between neighboring marks. · Deja al menos 3 mm de borde recto entre marcas vecinas.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
