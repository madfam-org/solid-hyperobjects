# Integral land beam · Viga con extremos macizos

**English**
Two open side pockets leave a centered web, top and bottom flanges and solid lands for later machining. The lower corner of the bounding box is the origin. Length follows +X, breadth +Y and height +Z. Exchange the two land lengths to mirror the part. The outer plan has fixed 4 mm radii. Both pocket depths equal half the difference between breadth and web thickness. The radius parameter sets the inside corner in the XZ plane.

Open the beam mode or load either source with identical parameters in millimetres. The three presets exercise low, asymmetric and high dimensions on the supported grid. Verify cutter reach, fixture support, distortion and residual wall. The open section needs application-specific torsion and bending checks. No load rating or attachment pattern is included.

**Español**
Dos cavidades laterales dejan un alma centrada, alas superior e inferior y extremos macizos para mecanizado posterior. El origen es la esquina inferior de la caja envolvente. La longitud sigue +X, el ancho +Y y la altura +Z. Intercambia las longitudes de los extremos para reflejar la pieza. El contorno exterior en planta tiene radios fijos de 4 mm. La profundidad de cada cavidad es la mitad de la diferencia entre ancho y espesor del alma. El parámetro de radio define la esquina interior en el plano XZ.

Abre el modo Viga o carga cualquiera de las dos fuentes con los mismos parámetros en milímetros. Los tres ajustes prueban dimensiones mínimas, asimétricas y máximas. Comprueba alcance de fresa, sujeción, deformación y pared residual. Verifica la torsión y flexión de la sección abierta para cada aplicación. La pieza carece de capacidad certificada y patrón de fijación.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `length` | Length (mm) · Longitud (mm) | 400–1000 | 2 | 868 |
| `breadth` | Width (mm) · Ancho (mm) | 48–80 | 2 | 58 |
| `height` | Height (mm) · Altura (mm) | 48–80 | 2 | 56 |
| `left_land` | Left end (mm) · Extremo izquierdo (mm) | 20–100 | 2 | 24 |
| `right_land` | Right end (mm) · Extremo derecho (mm) | 20–100 | 2 | 80 |
| `flange` | Flange (mm) · Ala (mm) | 4–10 | 1 | 4 |
| `web` | Web (mm) · Alma (mm) | 4–10 | 1 | 4 |
| `radius` | Tool radius (mm) · Radio de fresa (mm) | 6–12 | 1 | 8 |

## Presets · Variantes

| Preset | `length` | `breadth` | `height` | `left_land` | `right_land` | `flange` | `web` | `radius` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Asymmetric · Asimétrica | 868 | 58 | 56 | 24 | 80 | 4 | 4 | 8 |
| Short · Corta | 400 | 48 | 48 | 20 | 20 | 4 | 4 | 6 |
| Long · Larga | 1000 | 80 | 80 | 100 | 100 | 10 | 10 | 12 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `height - 2 * flange >= 2 * radius + 2`: The pocket is too low for this tool radius. · La cavidad es demasiado baja para este radio de herramienta.
- **Warning · Aviso** `(breadth - web) / 2 <= 6 * radius`: The pocket is deeper than three tool diameters: plan a long-reach cutter. · La cavidad supera tres diámetros de herramienta: prevé una fresa de largo alcance.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
