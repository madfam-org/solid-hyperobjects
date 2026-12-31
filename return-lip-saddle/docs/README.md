# Return lip saddle · Tope con labios de retorno

A rigid saddle slides over the end of a rectangular load along X. Pair it with a second copy rotated 180° about Z. Both flanges rest on Z zero. The opening spans Y. The two hole axes lie on X zero and Y ±(throat/2 + 18.5) mm. The side wall begins at X 35.5. Rise sets the underside of both lips and reach sets the inward overlap from the opening edge. Use the bore diameter in tenths of a millimetre. Check the mount, corner clearance, contact and loads independently.

El soporte se desliza por el eje X. Gira la segunda copia 180° alrededor de Z. La abertura se mide en Y y las bases descansan en Z cero. Verifica holguras, montaje, contacto y cargas para cada aplicación.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `throat` | Opening width · Abertura | 80–160 | 1 | 131 |
| `rise` | Lip height · Altura libre | 24–56 | 1 | 38 |
| `reach` | Return length · Retorno | 7–16 | 1 | 12 |
| `bore_tenths` | Bore (0.1 mm) · Taladro (0.1 mm) | 40–58 | 1 | 46 |

## Presets · Variantes

| Preset | `throat` | `rise` | `reach` | `bore_tenths` |
| :--- | :--- | :--- | :--- | :--- |
| Compact · Compacto | 80 | 24 | 7 | 40 |
| Wide · Ancho | 160 | 56 | 16 | 58 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `rise >= 24`: Keep the opening clear. · Mantén libre la abertura.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
