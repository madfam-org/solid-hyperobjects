# Lined slide housing · Cuerpo deslizante con patines

## English

A square channel carries eight replaceable pads, four per station. An open cylindrical port enters through the front wall between stations. Choose **Housing and liners** to inspect the separate solids in position or **Service part** for one centered pad. Use one body and eight identical pads. Units are millimeters. The origin is at the center, X follows travel, Y points rearward and Z points up.

- Set the beam side B, free gap G per face and complete installed pad thickness T. Channel width is B + 2(G + T). Include any backing in T. A centered beam leaves a gap G at each pad.
- For housing length L and pad length A, each pad center is L/2 − inset − A/2 from the middle. Centers lie on the Y and Z axes of each section, B/2 + G + T/2 from the guide axis. The end setback preserves an entry lip. Keep a clear axial lane between the two front pads for the port.
- Compare measured dimensions on a supported sample. Remove the guide from the beam before servicing. With the backing released, extract each pad toward its nearer end. Check corners, edge burrs, adhesive remaining on the flat, swelling and guide alignment before repeating the dry fit.

The port is a clearance envelope only. The model contains no thread, restraints, attachment hardware, rated load or material behavior. Dimensioned for inspection on a bench.

## Español

El paso cuadrado lleva ocho patines reemplazables, cuatro por estación. Un orificio cilíndrico atraviesa la pared delantera entre estaciones. Elige **Cuerpo y patines** para ver los sólidos separados en su posición o **Repuesto** para exportar un patín centrado. Usa un cuerpo y ocho patines iguales. Las cotas están en milímetros. El origen está en el centro, X sigue el recorrido, Y apunta hacia atrás y Z hacia arriba.

- Define el lado B de la barra, el juego G por cara y el espesor total T del patín instalado, incluido el respaldo. El ancho interior es B + 2(G + T).
- Para un cuerpo de largo L y un patín de largo A, cada centro dista L/2 − retiro − A/2 del plano medio. En la sección transversal, los centros se ubican en los ejes Y y Z a B/2 + G + T/2 del eje de la guía. El retiro deja libre la entrada. Conserva un espacio entre los patines delanteros para el orificio.
- Mide una muestra apoyada. Retira el cuerpo de la barra antes del mantenimiento. Desprende el respaldo y extrae cada patín por el extremo más cercano. Revisa esquinas, rebabas, restos de adhesivo, cambios de espesor y alineación antes de repetir la prueba en seco.

El orificio solo reserva espacio. La geometría omite rosca, retención, fijaciones y comportamiento del material. Uso de prueba en banco sin carga.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `beam_size` | Beam side (mm) · Lado de barra (mm) | 10–80 | 1 | 30 |
| `face_gap` | Running gap per face (mm) · Juego por cara (mm) | 0.05–2 | 0.05 | 0.25 |
| `outer_size` | Outer side (mm) · Lado exterior (mm) | 20–120 | 1 | 46 |
| `span_x` | Housing length (mm) · Largo del cuerpo (mm) | 24–200 | 1 | 56 |
| `corner_r` | Outside corner radius (mm) · Radio exterior (mm) | 1–12 | 1 | 3 |
| `port_d` | Port diameter (mm) · Diámetro de orificio (mm) | 3–24 | 1 | 8 |
| `pad_len` | Pad length (mm) · Largo de patín (mm) | 4–40 | 1 | 12 |
| `pad_w` | Pad width (mm) · Ancho de patín (mm) | 4–78 | 1 | 22 |
| `pad_t` | Pad and backing thickness (mm) · Espesor de patín con respaldo (mm) | 0.5–5 | 0.1 | 1.5 |
| `inset` | Setback from end (mm) · Retiro desde el extremo (mm) | 1–30 | 1 | 4 |

## Presets · Variantes

| Preset | `beam_size` | `face_gap` | `outer_size` | `span_x` | `corner_r` | `port_d` | `pad_len` | `pad_w` | `pad_t` | `inset` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Compact guide · Guía compacta | 16 | 0.15 | 28 | 36 | 2 | 6 | 8 | 12 | 1 | 3 |
| Wide guide · Guía ancha | 60 | 0.6 | 88 | 96 | 7 | 16 | 20 | 44 | 3 | 7 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `outer_size >= beam_size + 2 * (face_gap + pad_t + corner_r + 1)`: Leave at least the outer radius plus 1 mm of wall. · Deja como mínimo el radio exterior más 1 mm de pared.
- **Error** `beam_size >= pad_w + 2`: Keep a 1 mm edge margin on the guide. · Deja un margen de 1 mm en la guía.
- **Error** `span_x >= 2 * (pad_len + inset + 1) + port_d`: Keep both pad stations at least 1 mm from the radial port. · Deja al menos 1 mm entre los patines y el orificio radial.
- **Error** `beam_size >= port_d + 2`: Keep the bore on the flat wall. · Mantén el orificio dentro de la cara plana.

## Near relatives in this commons

[`beam-slide-sleeve`](../../beam-slide-sleeve/) is the bare passage alone, without pads or a port.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
