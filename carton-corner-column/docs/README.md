# Carton corner column

Reserve a vertical L inside a carton. Two equal wings and a square heel form three isolated, open cells. Span is the reach along each wall. Band is the total intrusion of one wing. Wall controls the outer skin and cross-web thickness. Rise is independent of the contents.

Place the origin at the outside heel on the case floor and rotate in quarter turns. Include wall allowance and the complete wrapped envelope when checking the remaining space. A pocket or another restraint must hold the post in position. Keep it clear of decorative edges. A fit sample establishes no stacking, impact or crush rating.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `span` | Span (mm) · Alcance (mm) | 30–180 | 1 | 70 |
| `band` | Band (mm) · Banda (mm) | 12–50 | 1 | 20 |
| `wall` | Wall (mm) · Pared (mm) | 2–8 | 1 | 3 |
| `rise` | Height (mm) · Altura (mm) | 25–220 | 1 | 80 |

## Presets · Variantes

| Preset | `span` | `band` | `wall` | `rise` |
| :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 45 | 14 | 2 | 40 |
| Wide · Ancha | 110 | 32 | 4 | 150 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `band - 2 * wall >= 5`: Enlarge the cells. · Amplía las celdas.
- **Error** `span - band - wall >= 8`: Enlarge the cells. · Amplía las celdas.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
