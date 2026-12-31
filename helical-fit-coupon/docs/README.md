# Helical fit coupon

Explore a five-pitch pin and a three-pitch hexagonal collar. Their local origin is the centre of the pin base. The common axis runs up Z. Select diameter 4, 6 or 8 mm for leads of 0.7, 1 or 1.25 mm per revolution. A single-start helix travels one pitch per turn. Direction 1 uses the right hand and 0 the left.

With pitch p and withdrawal t in turns, the collar spans (0.5 + t)p through (3.5 + t)p. Withdrawal rotates it by 360t degrees around positive Z for a right-hand thread and by −360t for a left-hand thread. Move in eighth turns. Overlap falls below three pitches after 1.5 turns and reaches zero at 4.5.

The trial crest spans 1/8 of a revolution. At nominal radius r, with s = p / 0.7 mm, pin radii range from r − 0.43s to r − 0.02s in mm. Collar bore radii range from r − 0.34s to r + 0.05s. The minimum nominal radial gap is 0.1p. The collar measures one nominal diameter plus four pitches across flats. Both members use a flat root and straight axial flanks. Lead-in, runout, fit class, finish, strength, shrinkage and process compensation are unverified. These are illustrative samples with no gauge or service rating.

## Probeta de ajuste helicoidal

El pasador ocupa cinco pasos sobre el eje Z. El casquillo hexagonal ocupa tres. Con diámetro de 4, 6 u 8 mm, el paso es 0.7, 1 o 1.25 mm respectivamente. Usa 1 para la rosca derecha o 0 para la izquierda. Retira el casquillo en incrementos de un octavo de vuelta. El solape llega a cero a las 4.5 vueltas. La holgura radial mínima teórica es una décima del paso. Las piezas son ilustrativas y carecen de clasificación de ajuste o capacidad mecánica verificada.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `diameter` | Nominal diameter (mm) · Diámetro nominal (mm) | 4–8 | 2 | 6 |
| `direction` | Right hand (1) or left (0) · Derecha (1) o izquierda (0) | 0–1 | 1 | 1 |
| `backoff` | Backoff (turns) · Retirada (vueltas) | 0–5 | 0.125 | 0 |

## Presets · Variantes

| Preset | `diameter` | `direction` | `backoff` |
| :--- | :--- | :--- | :--- |
| M4 · right · M4 · derecha | 4 | 1 | 0 |
| M8 · left, partway · M8 · izquierda, parcial | 8 | 0 | 2.125 |
| M6 · free · M6 · libre | 6 | 1 | 5 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `backoff >= 0 && backoff <= 5`: Travel must stay within five turns. · La retirada debe ser de cero a cinco vueltas.

## Making it · Fabricación

The thread crests are 0.09 to 0.16 mm wide at their nominal size, finer than a common 0.4 mm nozzle can draw. Scale the pair up for a printed demonstration, or use a finer process. The pin and the collar keep their shape when only the withdrawal changes: the `free` preset moves the collar and nothing else.

Las crestas de la rosca miden de 0.09 a 0.16 mm en tamaño nominal, menos de lo que traza una boquilla común de 0.4 mm. Amplía el par para una demostración impresa o usa un proceso más fino. El pasador y el casquillo conservan su forma cuando solo cambia el retiro: la variante `free` mueve el casquillo y nada más.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
