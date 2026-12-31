# Screw count board

Set the counts and underhead lengths for three banks of horizontal recesses. The first two banks use 6 mm bodies under 14 × 6 and 10 × 6 mm heads respectively. The final bank uses 4 mm bodies under 7 × 4 mm heads. These are trial envelopes in diameter × height. Check the intended screws before making a board.

Place heads left with the underhead plane at X = 12 mm. Each head and shank bears on its own step with the axis at Z = 8.5 mm. Use the matching key to read the expected tip length for each row. A short screw can hide in a longer recess. Verify the size and count independently before clearing the board. Use on a level surface and empty it before carrying.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `stops` | Long count · Cantidad larga | 1–5 | 1 | 2 |
| `feet` | Medium count · Cantidad media | 1–10 | 1 | 4 |
| `caps` | Short count · Cantidad corta | 1–6 | 1 | 2 |
| `reach` | Long (mm) · Larga (mm) | 40–80 | 1 | 50 |
| `grip` | Medium (mm) · Media (mm) | 14–35 | 1 | 20 |
| `stub` | Short (mm) · Corta (mm) | 6–12 | 1 | 10 |

## Presets · Variantes

| Preset | `stops` | `feet` | `caps` | `reach` | `grip` | `stub` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 1 | 2 | 1 | 45 | 18 | 6 |
| Wide · Ancha | 3 | 5 | 3 | 70 | 32 | 12 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `16 * (stops + feet + caps) + 4 <= 256`: Longer than 256 mm: it will not lie flat on a common printer bed. Make two boards. · Más de 256 mm: no cabe plana en una cama de impresión común. Haz dos tableros.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
