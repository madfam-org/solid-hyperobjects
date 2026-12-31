# Keyed lot spine

The foot supports a blade with a 24 × 4 × 6 mm tongue. Select hand 0 for the left quarter point or 1 for the right, viewed from negative Y. It is meant for a folded card, or saddle, slotted to the same width, drop, bridge and hand. That card is not part of this library: cut its slot to the tongue.

Lower the folded saddle until the top lands on the blade. An offset or reversed card rests high when centred in the intended pose. Confirm the reference on both sides. A flexible card can be bent or turned, so the tab cannot guarantee identity or authorize a disposition. Verify fit, stability and legibility on a sample.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `span` | Width (mm) · Ancho (mm) | 90–200 | 1 | 120 |
| `rise` | Drop (mm) · Caída (mm) | 50–130 | 1 | 80 |
| `bridge` | Bridge (mm) · Puente (mm) | 10–20 | 1 | 12 |
| `hand` | Right key · Llave derecha | 0–1 | 1 | 1 |

## Presets · Variantes

| Preset | `span` | `rise` | `bridge` | `hand` |
| :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 100 | 65 | 10 | 0 |
| Wide · Ancha | 180 | 120 | 16 | 0 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `rise <= 10 * (bridge - 2)`: The blade is taller than ten times its thickness: it will bend easily. · La hoja mide más de diez veces su espesor: se doblará con facilidad.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
