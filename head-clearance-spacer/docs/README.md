# Head clearance spacer · Marco separador

The underside sits on Z zero, with the longer dimension along X. Set the two pitches to the measured centres of a rectangular four-head pattern. The frame floats over existing heads. The central aperture leaves the middle open. This is a rigid fit model with no retention or load rating.

The outline is the selected width by Y pitch + 14 mm. Side rails are 18 mm wide and cross rails are 22 mm deep. Outer and inner corners use 8 mm radii. The narrowest outer ligament is 7 mm minus half the relief diameter. Verify head projection, dimensional variation, contact patches, airflow and sliding on a level mockup before use.

La base se apoya en Z cero. El ancho sigue el eje X. Ajusta las separaciones a los centros de las cuatro cabezas. Las aberturas dan paso a las cabezas y dejan libre la zona central. El modelo no garantiza retención ni capacidad de carga. Comprueba el apoyo, la ventilación y la holgura en una muestra horizontal.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `width` | Width (mm) · Ancho (mm) | 150–300 | 10 | 220 |
| `pitch_x` | X spacing (mm) · Separación en X (mm) | 40–80 | 5 | 60 |
| `pitch_y` | Y spacing (mm) · Separación en Y (mm) | 64–116 | 2 | 90 |
| `rise` | Height (mm) · Altura (mm) | 5–10 | 0.5 | 6 |
| `relief` | Hole diameter (mm) · Diámetro del orificio (mm) | 8–10 | 0.5 | 9 |

## Presets · Variantes

| Preset | `width` | `pitch_x` | `pitch_y` | `rise` | `relief` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Short · Corto | 150 | 80 | 64 | 5 | 10 |
| Long · Largo | 300 | 40 | 116 | 10 | 8 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `relief <= 10`: Leave at least 2 mm at the edge. · Deja al menos 2 mm en el borde.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
