# Square beam slide sleeve · Manguito para barra cuadrada

Use this loose gauge to compare clearances on straight square stock. Insert the stock along X through an open end. The origin lies at the center of the part. The passage has sharp internal corners. Its width and height equal `beam_size + 2 × face_gap` in millimeters. An offset by one gap along either Y or Z brings the corresponding face into contact.

Hold the outer dimensions fixed when comparing gaps. Each of the four exterior flats measures `span_x` by `outer_size − 2 × corner_r`. The bottom flat lies at Z = −outer_size / 2. Leave a wall at least 1 mm thicker than the exterior corner radius so that each internal corner lies under a flat in both directions.

Check actual straightness, corner shape and manufactured size separately. End access is required. The piece has no stops, fastening or lock. Use an unloaded mock-up. No bearing performance or structural rating is established.

Usa esta galga suelta para comparar holguras en barras cuadradas rectas. Introduce la barra por un extremo a lo largo de X. El origen coincide con el centro de la pieza. El paso tiene esquinas interiores vivas. Su ancho y altura son `beam_size + 2 × face_gap` en milímetros. Un desplazamiento de una holgura en Y o Z pone en contacto la cara correspondiente.

Mantén las dimensiones exteriores fijas al comparar holguras. Las cuatro caras planas exteriores miden `span_x` por `outer_size − 2 × corner_r`. La cara inferior está en Z = −outer_size / 2. Deja una pared de al menos 1 mm más que el radio exterior para mantener cada esquina interior bajo las zonas planas en ambas direcciones.

Comprueba aparte la rectitud, los radios de esquina y las medidas reales de fabricación. Hace falta acceso por un extremo. La pieza carece de topes, fijaciones y bloqueo. Usa una maqueta sin carga. No se ha evaluado como cojinete ni como soporte estructural.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `beam_size` | Beam side (mm) · Lado de barra (mm) | 10–80 | 1 | 30 |
| `face_gap` | Gap per face (mm) · Holgura por cara (mm) | 0.1–4 | 0.1 | 0.6 |
| `outer_size` | Outside side (mm) · Lado exterior (mm) | 18–120 | 1 | 46 |
| `span_x` | Sleeve length (mm) · Largo del manguito (mm) | 12–200 | 1 | 56 |
| `corner_r` | Outer radius (mm) · Radio exterior (mm) | 1–12 | 1 | 3 |

## Presets · Variantes

| Preset | `beam_size` | `face_gap` | `outer_size` | `span_x` | `corner_r` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Compact sample · Muestra compacta | 16 | 0.3 | 26 | 32 | 2 |
| Wide sample · Muestra ancha | 60 | 1.2 | 88 | 96 | 7 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `outer_size >= beam_size + 2 * face_gap + 2 * corner_r + 2`: Leave at least the outer radius plus 1 mm of wall on each side. · Deja en cada lado una pared de al menos el radio exterior más 1 mm.

## Near relatives in this commons

[`lined-slide-housing`](../../lined-slide-housing/) starts from the same square passage and adds eight replaceable pads and a radial port. Use this sleeve to choose a bare gap, and the housing to study a lined one.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
