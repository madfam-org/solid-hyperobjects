# Three-foot comparator · Puente de tres apoyos

This uncalibrated bridge supports a comparative height indicator with an independently retained shoulder. The three pads define a plane at Z zero. The guide is a clearance opening at X zero and Y zero. Use the specified diameter in tenths of a millimetre. Check actual probe travel, support geometry, squareness and base flatness against an independent reference.

El plano de los tres apoyos está en Z cero. El orificio central deja paso al instrumento. Introduce el diámetro en décimas de milímetro. Comprueba el recorrido, la sujeción y la planitud con una referencia independiente. El puente no está calibrado.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `span` | Foot spacing · Separación | 36–60 | 2 | 42 |
| `guide_tenths` | Guide (0.1 mm) · Orificio (0.1 mm) | 60–120 | 1 | 84 |
| `stand_off` | Clearance · Altura libre | 3–10 | 1 | 4 |
| `thick` | Plate thickness · Espesor | 6–14 | 1 | 8 |

## Presets · Variantes

| Preset | `span` | `guide_tenths` | `stand_off` | `thick` |
| :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 36 | 60 | 3 | 6 |
| Wide · Ancho | 60 | 120 | 10 | 14 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `span >= 36`: Keep pads clear. · Separa los apoyos.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
