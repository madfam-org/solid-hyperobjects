# Variable Width Carrier · Portador de ancho variable

## English

Center a flat inert sample on a test plate. Set the depth of the sample and the gap at its front. The removable stop moves to that location and its two locator holes move with it. Changing the sample depth may require a different plate. Dimensions are mm.

1. The origin is the plate's underside center. The front points toward negative Y. X is the width. Export each part individually in this same frame.
2. The bar lies 4 beyond the desired front clearance at its centerline. Its pins are Ø5 × 4 and the through-holes are Ø6. Lift the bar vertically to remove it. The pins do not lock.
3. A nearby mounting row produces two open reliefs on the bar. Check fastener height, tool access, the mating hardware and the actual sample separately. Only sample depth is modeled. Check width and side clearance manually.
4. Use an inert, level bench fixture. Print the plate flat. Turn the detached bar so its top face rests on the print surface and the pins point up. Verify measured gaps after fabrication. The geometry provides no load rating or device retention.

## Español

Centra una muestra plana e inerte sobre la placa. Ajusta el fondo de la muestra y la holgura frontal. El tope desmontable y sus dos orificios se desplazan juntos. Un cambio de fondo puede exigir otra placa. Las medidas están en mm.

1. El origen está en el centro de la cara inferior de la placa. El frente apunta hacia Y negativa. X corresponde al ancho. Exporta cada pieza por separado con el mismo sistema de coordenadas.
2. La línea central del tope queda 4 más allá de la holgura frontal. Las espigas miden Ø5 × 4 y los orificios pasantes Ø6. Levanta el tope para retirarlo. Las espigas no bloquean el movimiento.
3. Si la fila de montaje está cerca, aparecen dos rebajes en el tope. Comprueba la altura de los tornillos, el acceso de la herramienta, el soporte y la muestra real. Solo se modela el fondo de la muestra. Verifica el ancho y las holguras laterales aparte.
4. Utiliza una superficie de prueba horizontal. Imprime la placa en plano. Invierte el tope separado para apoyar la cara superior y orientar las espigas hacia arriba. Mide las holguras al terminar. No se ha validado capacidad de carga ni retención del dispositivo.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `plate_w` | Plate width (mm) · Ancho de placa (mm) | 80–340 | 1 | 140 |
| `plate_d` | Plate depth (mm) · Fondo de placa (mm) | 110–260 | 1 | 170 |
| `plate_t` | Plate thickness (mm) · Espesor de placa (mm) | 5–12 | 0.5 | 7 |
| `object_depth` | Sample depth (mm) · Fondo de muestra (mm) | 36–230 | 1 | 110 |
| `stop_gap` | Front clearance (mm) · Holgura frontal (mm) | 1–8 | 0.5 | 2 |
| `stop_height` | Stop height above plate (mm) · Altura del tope sobre la placa (mm) | 6–20 | 1 | 10 |
| `pitch_x` | Horizontal hole spacing (mm) · Separación horizontal (mm) | 30–260 | 1 | 64 |
| `pitch_y` | Longitudinal hole spacing (mm) · Separación longitudinal (mm) | 50–210 | 1 | 90 |
| `hole_d` | Hole diameter (mm) · Diámetro de orificio (mm) | 3–6 | 0.1 | 4 |

## Presets · Variantes

| Preset | `plate_w` | `plate_d` | `plate_t` | `object_depth` | `stop_gap` | `stop_height` | `pitch_x` | `pitch_y` | `hole_d` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Short plate · Placa corta | 104 | 128 | 6 | 68 | 2 | 8 | 44 | 68 | 3.5 |
| Wide plate · Placa ancha | 226 | 212 | 8 | 144 | 4 | 15 | 106 | 122 | 5 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `object_depth + 2 * stop_gap + 20 <= plate_d`: Leave enough plate ahead of the stop. · Deja margen delante del tope.
- **Error** `pitch_x + 30 <= plate_w && pitch_y + 24 <= plate_d`: Move the mounting pattern away from the edges. · Aleja los orificios de los bordes.
- **Error** `(object_depth + 2 * stop_gap + 8 - pitch_y) * (object_depth + 2 * stop_gap + 8 - pitch_y) >= 100`: Keep the stop center at least 5 mm from the front row. · Deja al menos 5 mm del centro del tope a la fila frontal.
- **Error** `(plate_w - 28 - pitch_x) * (plate_w - 28 - pitch_x) + (object_depth + 2 * stop_gap + 8 - pitch_y) * (object_depth + 2 * stop_gap + 8 - pitch_y) >= 400`: Separate pin and mounting centers by 10 mm or more. · Separa los centros de espiga y montaje al menos 10 mm.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
