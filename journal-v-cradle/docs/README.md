# Two-land journal V cradle

A single base supports a cylindrical specimen on two open 90° Vs. The shaft runs along X, with its axis at Y = 0 and Z = 6 + D/2 + D/√2 mm. Each support is W mm wide, centered at X = ±P/2. Clear span is P − W. The base is (P + W + 8) × (2D + 12) × 6 mm. Change specimen diameter D, spacing P and contact width W independently.

The output contains the support only. It is an inspection layout concept. No accuracy, stability, material, finish, retention or calibration is specified. A cylinder may roll or move axially. Qualify the real fixture separately before use.

## Cuna para ejes

Una base forma dos apoyos en V de 90°. El eje de la muestra es paralelo a X, en Y = 0 y Z = 6 + D/2 + D/√2 mm. Cada apoyo tiene ancho W y centro en X = ±P/2. El espacio útil mide P − W. La base mide (P + W + 8) × (2D + 12) × 6 mm. Ajusta diámetro D, separación P y ancho W.

El modelo incluye solo la cuna. Es un concepto para estudiar la disposición. La precisión, estabilidad, retención, calibración, el material y el acabado requieren verificación física. La muestra puede rodar o desplazarse a lo largo del eje.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `diameter_mm` | Specimen (mm) · Muestra (mm) | 8–24 | 1 | 12 |
| `pitch_mm` | Land spacing (mm) · Entre centros (mm) | 36–90 | 2 | 56 |
| `width_mm` | Land width (mm) · Ancho del apoyo (mm) | 5–12 | 1 | 8 |

## Presets · Variantes

| Preset | `diameter_mm` | `pitch_mm` | `width_mm` |
| :--- | :--- | :--- | :--- |
| Compact · Compacta | 8 | 36 | 6 |
| Wide span · Larga | 24 | 90 | 12 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `pitch_mm - width_mm >= 2 * width_mm`: Keep two land widths clear between the supports. · Deja libre el ancho de dos apoyos entre los soportes.
- **Warning · Aviso** `pitch_mm >= 2 * diameter_mm`: The supports are closer than two diameters: the axis is poorly defined. · Los apoyos están a menos de dos diámetros: el eje queda mal definido.

## Near relatives in this commons

The `v_block` mode of [`assembly-fixture`](../../assembly-fixture/) is one continuous V on a base with clamping holes. This cradle has two separate lands, so the middle of the shaft stays free for a probe.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
