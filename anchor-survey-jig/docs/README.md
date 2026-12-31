# Anchor Survey Jig

Open rectangular registration frame. Four Ø14 targets mark the corners of a variable rectangle. The Ø8 reference lies at the middle of the front rail. The Ø6 reference lies at the middle of the left rail. An asymmetric clipped corner identifies front-left. Local origin is the rectangle center at the lower face, with +Y rearward. Sliders change the target spacings and thickness in millimetres.

The default 160 × 140 mm pattern is a transfer study. The frame and visualization plugs carry no structural rating. A rendered dimension cannot supply a calibration value, site acceptance or permission to drill.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `span_mm` | Horizontal spacing (mm) · Paso horizontal (mm) | 90–260 | 1 | 160 |
| `pitch_mm` | Vertical spacing (mm) · Paso vertical (mm) | 90–240 | 1 | 140 |
| `height_mm` | Frame thickness (mm) · Espesor (mm) | 4–10 | 1 | 6 |

## Presets · Variantes

| Preset | `span_mm` | `pitch_mm` | `height_mm` |
| :--- | :--- | :--- | :--- |
| Compact · Compacto | 90 | 90 | 4 |
| Wide span · Extendido | 260 | 240 | 10 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `span_mm + 36 <= 256 && pitch_mm + 36 <= 256`: Longer than 256 mm: it will not lie flat on a common printer bed. Cut it from sheet or split it. · Más de 256 mm: no cabe plana en una cama de impresión común. Córtala de lámina o divídela.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
