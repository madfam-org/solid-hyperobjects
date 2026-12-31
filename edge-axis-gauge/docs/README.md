# Edge axis gauge · Galga de eje en canto

Model the space a hypothetical edge fixture occupies on a flat panel. The single body reserves opposed pad footprints and an outboard circular axis. Use the gauge to check interference in CAD or with a loose, unloaded sample. No screw, grip, movement, strength or attachment is represented.

Millimetres, edge along Y. X0 is the outer edge, +X points outward. Z0 is the upper panel face. Place the lower face at −gap. Opposing pads end 5 mm before the edge, leaving 6 mm at each side of the plates. The vertical spine starts 6 mm outside the edge. Locate the circular witness at (axis_offset, 0, boss_top). Its top is solid. Each plate is 10 mm thick. Each pad is 4 mm thick. The nominal opening has no process allowance. Check finish, edge radius, obstructions, compressibility and actual fixture measurements separately.

Modela el espacio de una fijación hipotética sobre un tablero plano. La pieza reserva dos huellas de contacto y un eje circular exterior. Comprueba interferencias en CAD o con una muestra suelta sin carga. La galga no representa tornillos, apriete, movimiento, resistencia ni sujeción.

Milímetros, canto paralelo a Y. X0 coincide con el canto y +X apunta hacia afuera. Z0 es la cara superior. Coloca la cara inferior en −gap. Las almohadillas terminan 5 mm antes del canto con 6 mm de margen a cada lado de las placas. El puente vertical empieza a 6 mm del canto hacia afuera. El centro de la cara superior del testigo macizo es (axis_offset, 0, boss_top). Las placas miden 10 mm de espesor y las almohadillas 4 mm. La abertura nominal carece de holgura de proceso. Comprueba por separado el acabado, el radio del canto, los obstáculos, la compresibilidad y las medidas del dispositivo real.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `gap` | Panel thickness (mm) · Espesor del tablero (mm) | 8–80 | 1 | 30 |
| `pad_reach` | Inward reach (mm) · Alcance interior (mm) | 24–90 | 1 | 48 |
| `jaw_width` | Plate width (mm) · Ancho de placa (mm) | 32–100 | 1 | 56 |
| `axis_offset` | Axis from edge (mm) · Distancia del eje al canto (mm) | 14–60 | 1 | 26 |
| `boss_d` | Witness diameter (mm) · Diámetro del testigo (mm) | 12–60 | 1 | 32 |
| `boss_top` | Top elevation (mm) · Altura superior (mm) | 22–80 | 1 | 38 |

## Presets · Variantes

| Preset | `gap` | `pad_reach` | `jaw_width` | `axis_offset` | `boss_d` | `boss_top` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Narrow shelf · Repisa angosta | 16 | 33 | 38 | 19 | 20 | 25 |
| Deep worktop · Cubierta gruesa | 66 | 72 | 85 | 42 | 54 | 55 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `2 * axis_offset >= boss_d + 16`: Leave 8 mm between the witness and the panel edge. · Deja 8 mm entre el testigo y el canto.
- **Error** `jaw_width >= boss_d + 4`: Leave 2 mm per side around the witness. · Deja 2 mm por lado alrededor del testigo.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
