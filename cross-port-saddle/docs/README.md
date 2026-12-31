# Cross port saddle · Soporte abierto

The block opens toward +Y with the pocket starting at Y12. The origin is the minimum corner. Inner and outer walls measure 21.5 and 11.5 mm. Two opposed pairs and one transverse pair accept clearance hardware. The four Ø12 × 16 voids are computational windows for a separate threaded model. Do not use these dimensions for drill selection.

La pieza se abre hacia +Y. El origen es la esquina mínima. Las cuatro ventanas de Ø12 × 16 representan una reserva para una rosca virtual. No definen el taladro de fabricación.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `opening` | Opening width · Abertura | 85–125 | 1 | 98 |
| `reach` | Side port spacing · Paso lateral | 105–180 | 1 | 145 |
| `span` | End port spacing · Paso frontal | 50–70 | 1 | 63 |
| `bore_tenths` | Bore (0.1 mm) · Taladro (0.1 mm) | 63–72 | 1 | 66 |

## Presets · Variantes

| Preset | `opening` | `reach` | `span` | `bore_tenths` |
| :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 85 | 105 | 50 | 63 |
| Wide · Ancho | 125 | 180 | 70 | 72 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `opening >= 85`: Keep the opening clear. · Mantén libre la abertura.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
