# Open Puck Carrier · Marco abierto para discos

## English

Two removable parts locate one inert round blank on a separate flat support. Both pieces are open underneath. The tab points to negative Y and aligns the slots toward positive Y. Export the parts separately with their common origin at the blank's bottom center. Dimensions are in mm.

1. Measure the disk diameter. Keep the shared interface settings fixed to reuse a frame. Changing only disk diameter or radial gap changes the ring. The small preset demonstrates this exchange.
2. The frame width and depth equal the insert diameter plus 18 and 50 respectively. Hole centers are at X ±(radius − 9), Y ±(radius + 17), using the outside insert radius. The frame exit is 2 wider than the ring exit. The key is 3 wider than the frame exit to prevent a nominal half-turn fit. Hole position alone does not establish a fastener fit.
3. Place the frame flat on a supported test surface. Align the tab, drop in the ring, then place the blank. Route a loose inert sample out the open channel. Remove the sample and blank before lifting the ring. Stop for binding or excessive play.

No locking, cable retention, charging, heat dissipation or electrical performance has been evaluated. Keep the exercise unpowered.

## Español

Dos piezas extraíbles centran un disco inerte sobre un soporte plano independiente. Ambas están abiertas por debajo. La lengüeta apunta hacia Y negativa y alinea las salidas hacia Y positiva. Exporta las piezas por separado con el origen común en el centro de la cara inferior del disco. Las medidas están en mm.

1. Mide el diámetro del disco. Conserva los parámetros de la interfaz común para reutilizar el marco. Al cambiar solo el diámetro del disco o la holgura radial se modifica el anillo. El ajuste pequeño muestra este intercambio.
2. El ancho y el fondo del marco son el diámetro exterior del anillo más 18 y 50, respectivamente. Los orificios están en X ±(radio − 9), Y ±(radio + 17), con el radio exterior del anillo. La salida del marco es 2 más ancha que la del anillo. La lengüeta mide 3 más que la salida del marco para impedir el montaje nominal a media vuelta. La posición de los orificios por sí sola no garantiza el ajuste de los tornillos.
3. Coloca el marco sobre una superficie de prueba horizontal y estable. Alinea la lengüeta e introduce el anillo y el disco. Saca una muestra inerte por la ranura. Retira la muestra y el disco antes de levantar el anillo. Detente si hay atascos o demasiada holgura.

No se han evaluado bloqueo, retención del cable, carga, disipación térmica ni funcionamiento eléctrico. Realiza la prueba sin alimentación.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `insert_d` | Insert outside diameter (mm) · Diámetro exterior del inserto (mm) | 56–110 | 1 | 72 |
| `thickness` | Shared thickness (mm) · Espesor común (mm) | 3–9 | 0.5 | 4 |
| `key_gap` | Frame gap per side (mm) · Holgura lateral del marco (mm) | 0.2–0.8 | 0.1 | 0.4 |
| `hole_d` | Locator hole diameter (mm) · Diámetro de los orificios guía (mm) | 3–6 | 0.1 | 4.2 |
| `exit_w` | Ring exit width (mm) · Ancho de salida del anillo (mm) | 8–18 | 1 | 12 |
| `blank_d` | Blank diameter (mm) · Diámetro del disco (mm) | 30–90 | 1 | 52 |
| `radial_gap` | Blank radial gap (mm) · Holgura radial del disco (mm) | 0.2–1.2 | 0.1 | 0.6 |

## Presets · Variantes

| Preset | `insert_d` | `thickness` | `key_gap` | `hole_d` | `exit_w` | `blank_d` | `radial_gap` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Small disk in the same frame · Disco pequeño en el mismo marco | 72 | 4 | 0.4 | 4.2 | 12 | 38 | 0.6 |
| Wide frame · Marco ancho | 96 | 6 | 0.6 | 5 | 16 | 76 | 1 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `blank_d + 2 * radial_gap + 8 <= insert_d`: Leave a ring wall of at least 4 mm. · Deja al menos 4 mm de pared en el anillo.
- **Error** `2 * exit_w <= blank_d`: Keep the exit within half the blank diameter. · Limita la salida a la mitad del diámetro del disco.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
