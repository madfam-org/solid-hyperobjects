# Inset end spigot · Espiga de extremo

> **Not admitted.** This design is kept on this branch only and is not part of the library. [`tube-end-plug`](../../tube-end-plug/) already makes the same family of part, a shoulder the size of a rectangular tube with a plug that enters it, from the same outside size, wall and clearance. Four things stop it from reaching this design: its flange ends at 12 mm (this head goes from 20 to 90 mm), its insert ends at 80 mm (this one at 100 mm), a solid insert comes only with a bolt seat, and its corners are chamfered while these are rounded. [`CONTRIBUTING.md`](../../CONTRIBUTING.md) asks for a near-duplicate to extend the existing cartridge instead of opening a second slug, so the way to use this work is to raise those limits in `tube-end-plug` and add a plain solid insert to it.

**English**

A rectangular end cap and a smaller plug form one piece. The shoulder seats against the end of a rectangular hollow profile. The broad outside face is at X zero. The plug points along +X. The cap is centred on Y and Z. Select the outside width, height and wall of the mating profile. The side gap is radial clearance per face in micrometres. All other dimensions are in millimetres.

The plug is narrower than the outside by twice the sum of wall and gap. The same rule applies to height. The two leading vertical edges have 4 mm radii. Plug corners have 2.5 mm radii along X. Check the mating inside radii, seams, taper and finish with a sample before specifying a fit. The blank has no retaining features. Separate design and testing are required for attachment and loads.

**Español**

Un cabezal rectangular y una espiga más pequeña forman una sola pieza. El hombro se apoya en el extremo de un perfil tubular rectangular. La cara exterior se ubica en X cero. La espiga apunta hacia +X. El cabezal se centra en Y y Z. Selecciona las medidas exteriores y el espesor de pared del perfil. La holgura por cara se expresa en micrómetros y las demás medidas en milímetros.

Para calcular el ancho de la espiga, resta al ancho exterior dos veces la suma de pared y holgura. Aplica la misma regla a la altura. Las dos aristas verticales delanteras tienen un radio de 4 mm. Los radios de la espiga a lo largo de X son de 2,5 mm. Comprueba los radios interiores, uniones, conicidad y acabado con una muestra. La pieza carece de retención. El anclaje y las cargas requieren diseño y ensayos independientes.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `cap` | Cap length (mm) · Longitud del cabezal (mm) | 20–90 | 1 | 24 |
| `reach` | Depth (mm) · Profundidad (mm) | 30–100 | 1 | 60 |
| `breadth` | Outer width (mm) · Ancho exterior (mm) | 40–90 | 1 | 58 |
| `height` | Outer height (mm) · Altura exterior (mm) | 40–90 | 1 | 56 |
| `wall` | Wall (mm) · Pared (mm) | 3–8 | 1 | 6 |
| `gap_um` | Side gap (µm) · Holgura por lado (µm) | 50–500 | 50 | 150 |

## Presets · Variantes

| Preset | `cap` | `reach` | `breadth` | `height` | `wall` | `gap_um` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Small · Pequeña | 20 | 30 | 40 | 40 | 3 | 50 |
| Large · Grande | 90 | 100 | 90 | 90 | 8 | 500 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `breadth - 2 * wall - gap_um / 500 >= 20 && height - 2 * wall - gap_um / 500 >= 20`: The plug needs at least 20 mm on each side. · La espiga necesita al menos 20 mm por lado.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
