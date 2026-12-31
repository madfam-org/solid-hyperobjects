# Edge Cable Saddle · Guía de canto

## English

Fit a loose inert cord around a square scrap panel. The top of the panel lies on Y = 0, its exposed edge on X = 0. The panel extends toward negative X and negative Y. The open groove faces +Z for flat printing. Units are mm.

1. Measure the panel and cord. Set panel thickness, cord diameter and clearance per side. The panel seat opens by thickness plus fit. The same fit remains behind the edge when aligned. The groove width equals the cord diameter plus twice the clearance.
2. Select the two equal centerline radii and the straight reach. The nominal path runs from X = −reach to the edge, around two quarter circles joined by the opening height, and back to X = −reach. Its length is twice the reach plus the opening plus π times the radius. The wall rule reserves material behind the seat.
3. Check dimensions after printing. Seat the open side toward you and place the cord sideways into the guide. Keep slack at both ends. Stop for binding, slip or kinks. This coupon has no lock, strain relief, electrical qualification or load rating. Use only inert samples.

## Español

Prueba un cordón suelto e inerte en un retal de canto recto. La cara superior del panel está en Y = 0 y el canto expuesto en X = 0. El panel se extiende hacia X e Y negativas. Para imprimir en plano, orienta la ranura hacia +Z. Las unidades son mm.

1. Mide el panel y el cordón. Ajusta el espesor, el diámetro y la holgura por lado. La abertura es el espesor más la holgura del asiento. Al alinear la guía queda la misma holgura detrás del canto. El ancho de la ranura es el diámetro más dos veces la holgura lateral.
2. Elige el radio al eje y el alcance recto. La trayectoria parte de X = −alcance, llega al canto, enlaza dos cuartos de círculo con un tramo igual a la abertura y vuelve a X = −alcance. La longitud es el doble del alcance más la abertura más π por el radio. La restricción de pared reserva material detrás del asiento.
3. Comprueba las medidas tras imprimir. Orienta la abertura hacia ti e introduce el cordón lateralmente. Deja ambos extremos sueltos. Detén la prueba ante cualquier atasco, deslizamiento o pliegue. Esta muestra carece de cierre, alivio de tensión, homologación eléctrica y capacidad de carga definida. Úsala solo con elementos inertes.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `edge_t` | Panel thickness (mm) · Espesor del panel (mm) | 8–65 | 1 | 24 |
| `fit` | Gap below and behind (mm) · Holgura inferior y trasera (mm) | 0.4–3 | 0.1 | 1.2 |
| `reach` | Reach onto panel (mm) · Alcance sobre el panel (mm) | 20–90 | 1 | 38 |
| `cable_dia` | Cord diameter (mm) · Diámetro del cordón (mm) | 2–12 | 0.5 | 5 |
| `clearance` | Clearance per side (mm) · Holgura por lado (mm) | 0.3–1.5 | 0.1 | 0.6 |
| `bend_radius` | Centerline radius (mm) · Radio al eje (mm) | 10–40 | 1 | 18 |
| `wall` | Floor and outer wall (mm) · Fondo y pared exterior (mm) | 1.6–4 | 0.2 | 2.4 |

## Presets · Variantes

| Preset | `edge_t` | `fit` | `reach` | `cable_dia` | `clearance` | `bend_radius` | `wall` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 12 mm panel and 3 mm cord · Panel de 12 mm y cordón de 3 mm | 12 | 0.8 | 25 | 3 | 0.5 | 12 | 2 |
| 40 mm shelf and 9 mm cord · Repisa de 40 mm y cordón de 9 mm | 40 | 2 | 55 | 9 | 1 | 28 | 3 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `bend_radius >= cable_dia / 2 + clearance + fit + wall`: Increase the bend radius to leave a full wall behind the panel. · Aumenta el radio para conservar el espesor de pared detrás del panel.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
