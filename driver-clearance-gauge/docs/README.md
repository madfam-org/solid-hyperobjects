# Driver clearance gauge · Galga de acceso

Use this stepped witness to compare the outside profile of a driver with access around a recessed fastener. In millimetres the shaft starts at Z0 and the holder begins at the shaft projection. Their lengths add. Both share the Z axis and a Ø3 sight bore. The XY origin is the centre of the tool tip face. Confirm the actual tool envelope, approach, hand clearance, manufacturing deviations and gauge calibration separately. Treat the complete outside volume as occupied during clearance analysis. The sight bore is for alignment only. This gauge cannot turn a fastener or verify socket fit.

Esta galga escalonada permite comparar el perfil exterior de la herramienta con el espacio alrededor de un tornillo. En milímetros, el vástago comienza en Z0 y el portapuntas comienza al final del saliente del vástago. Se suman ambas longitudes. Los dos comparten el eje Z y un orificio de observación de Ø3. El origen XY está en el centro de la cara de la punta. Comprueba por separado la envolvente real, la trayectoria, el espacio para la mano, las desviaciones de fabricación y la calibración de la galga. Trata el volumen exterior completo como ocupado al verificar el espacio libre. El orificio solo sirve para alinear. La galga no permite apretar el tornillo ni verificar el acoplamiento de la punta.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `shaft_mm` | Shaft diameter · Diámetro del vástago | 6–12 | 1 | 8 |
| `holder_mm` | Holder diameter · Diámetro del portapuntas | 14–46 | 1 | 20 |
| `reach_mm` | Shaft projection · Saliente del vástago | 8–110 | 1 | 35 |
| `body_mm` | Holder length · Longitud del portapuntas | 20–140 | 1 | 115 |

## Presets · Variantes

| Preset | `shaft_mm` | `holder_mm` | `reach_mm` | `body_mm` |
| :--- | :--- | :--- | :--- | :--- |
| Short driver · Herramienta corta | 6 | 14 | 8 | 20 |
| Long reach · Alcance largo | 12 | 32 | 86 | 64 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `holder_mm > shaft_mm`: Keep the holder wider than the shaft. · Mantén el portapuntas más ancho que el vástago.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
