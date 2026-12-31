# Cross Pin Retainer · Retén con varilla transversal

## English

One test row uses two copies of the stud and one rod. Units are mm. The origin is the center under the first head. Duplicate the stud at positive Y by the specified pitch. The supporting fixture is external. Its upper face lies at Z zero.

Place the two studs with the marks parallel to Y. The total stack thickness runs from under the heads to the underside of the fixture. Align both cross holes and insert the rod from positive Y. Check on loose inert samples only. Leave room for the grip and withdrawal beyond the far edge. The centerline is below the stack by the lower gap plus half the rod diameter.

The plate can lift by the sum of lower gap and cross-hole radial clearance before nominal straight-line contact. Pull the rod in positive Y by more than the pitch plus 8 plus half the stud diameter to clear both studs. Remove the studs before lifting the plate. The rod has no detent and can slide out accidentally. No load or retention rating is assigned. Do not use this study in occupied, moving or suspended assemblies.

## Español

Cada fila requiere dos copias de la espiga y una varilla. Las medidas están en mm. El origen está bajo el centro de la primera cabeza. Duplica la espiga hacia Y positiva a la distancia indicada. La superficie superior del soporte externo queda en Z cero.

Orienta las marcas de las espigas paralelas a Y. El espesor total va desde debajo de las cabezas hasta la cara inferior del soporte. Alinea los taladros e introduce la varilla desde Y positiva. Usa solo muestras inertes sueltas. Reserva espacio para el mango y su extracción. El eje queda por debajo del conjunto a una distancia igual a la holgura inferior más el radio de la varilla.

La placa puede subir la suma de las dos holguras antes del contacto axial. Extrae la varilla hacia Y positiva más allá de la separación entre espigas más 8 más el radio de espiga. Retira ambas espigas antes de levantar la placa. La varilla puede salirse accidentalmente. No se ha validado capacidad de carga ni de retención. No uses esta prueba en conjuntos ocupados, móviles ni suspendidos.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `stud_d` | Stud diameter (mm) · Diámetro de espiga (mm) | 4–12 | 0.5 | 6 |
| `head_d` | Head diameter (mm) · Diámetro de cabeza (mm) | 8–26 | 0.5 | 13 |
| `stack_h` | Total stack depth (mm) · Espesor total (mm) | 8–55 | 0.5 | 19 |
| `rod_d` | Rod diameter (mm) · Diámetro de varilla (mm) | 1.2–6 | 0.2 | 2.4 |
| `cross_gap` | Bore radial clearance (mm) · Holgura radial del taladro (mm) | 0.1–0.5 | 0.1 | 0.2 |
| `under_gap` | Vertical gap below stack (mm) · Holgura inferior (mm) | 0.5–3 | 0.1 | 1 |
| `pitch_y` | Stud spacing (mm) · Separación de espigas (mm) | 25–180 | 1 | 70 |
| `tail` | Grip offset after second stud (mm) · Distancia del mango tras la segunda espiga (mm) | 15–100 | 1 | 48 |

## Presets · Variantes

| Preset | `stud_d` | `head_d` | `stack_h` | `rod_d` | `cross_gap` | `under_gap` | `pitch_y` | `tail` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Compact fixture · Plantilla compacta | 5 | 11 | 14 | 2 | 0.2 | 0.8 | 45 | 24 |
| Wide fixture · Plantilla ancha | 9 | 18 | 32 | 4 | 0.3 | 1.5 | 105 | 60 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `head_d >= stud_d + 4`: Leave 2 mm of shoulder on each side. · Deja 2 mm de hombro a cada lado.
- **Error** `rod_d + 2 * cross_gap + 2 <= stud_d`: Leave 1 mm on each side of the cross bore. · Deja 1 mm a cada lado del taladro transversal.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
