# Twin wear nest

Place a reference strip on the left and a comparison strip on the right. Both open lanes share the nominal floor at Z0. The rear fence sits one clearance behind each centered specimen. The front edge is open so a strip can slide out without prying. The slots are deliberately loose. Hold the nest flat on a bench and remove both samples before transport.

The default compares 3 mm with 2.6 mm. The loss parameter models uniform thinning of the second sample. It does not predict wear. Keep at least 0.1 mm of each strip above the lands. X spans each strip, Y runs along its length and positive Z is up. The origin lies between their centers at floor level. All dimensions are in mm.

Check the two floors with the same reference before comparing strips. Reverse the positions and average the two signed differences to reduce a constant lane bias. Use a separately calibrated instrument with consistent contact force and location. Verify actual corner radii, floor flatness and clearance. The geometry assumes sharp corners and omits process compensation, preload and retention.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `width_x` | Width (mm) · Ancho (mm) | 6–55 | 1 | 20 |
| `length_y` | Length (mm) · Largo (mm) | 10–110 | 1 | 35 |
| `reference` | Reference thickness (mm) · Espesor de referencia (mm) | 1–10 | 0.1 | 3 |
| `loss` | Uniform loss (mm) · Desgaste uniforme (mm) | 0–6 | 0.05 | 0.4 |
| `depth` | Lane depth (mm) · Profundidad del canal (mm) | 0.5–8 | 0.1 | 1.5 |
| `gap` | Side gap (mm) · Holgura lateral (mm) | 0.1–2 | 0.05 | 0.3 |
| `land` | Land width (mm) · Ancho del apoyo (mm) | 4–30 | 1 | 8 |
| `floor_z` | Floor thickness (mm) · Espesor del fondo (mm) | 3–20 | 1 | 6 |

## Presets · Variantes

| Preset | `width_x` | `length_y` | `reference` | `loss` | `depth` | `gap` | `land` | `floor_z` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Thin pair · Par delgado | 10 | 22 | 1.5 | 0 | 0.8 | 0.2 | 5 | 4 |
| Thick pair · Par grueso | 34 | 65 | 7 | 2 | 4 | 0.6 | 12 | 10 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `reference - loss >= depth + 0.09999999`: Leave at least 0.1 mm exposed. · Deja al menos 0.1 mm expuesto.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
