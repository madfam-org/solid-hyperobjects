# Four-post gauge · Galga de cuatro apoyos

An inspection ring for four parallel studs or gauge pins on a rectangular grid. Four Ø18 witness pads stand 2 mm proud of the open frame. A single notch identifies each axis midpoint. The additional notch toward positive X identifies the positive Y edge. The XY origin is the grid center. The contact plane is Z0.

Pitch and overall thickness are in millimeters. Bore size is in tenths of a millimeter. The central opening is 22 mm smaller than each pitch. Model shrinkage, gauge calibration, permissible force and uncertainty separately. This gauge cannot support equipment or qualify a joint.

Galga abierta para cuatro espárragos paralelos o pasadores de inspección en una retícula rectangular. Los cuatro apoyos de Ø18 sobresalen 2 mm del marco. Cada muesca marca el centro del lado. La segunda muesca hacia X positivo distingue el borde Y positivo. El origen XY está en el centro de la retícula. El plano de contacto es Z0.

Las distancias entre centros y el espesor total se expresan en milímetros. El diámetro se expresa en décimas de milímetro. La abertura central mide 22 mm menos que cada distancia entre centros. Evalúa por separado la contracción, la calibración, la fuerza admisible y la incertidumbre. Esta galga no sirve como soporte ni certifica la unión.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `pitch_x` | X spacing · Paso en X | 60–200 | 1 | 100 |
| `pitch_y` | Y spacing · Paso en Y | 60–200 | 1 | 100 |
| `thickness` | Overall thickness · Espesor total | 5–12 | 1 | 6 |
| `bore_tenths` | Bore (0.1 mm) · Diámetro (0.1 mm) | 35–85 | 1 | 45 |

## Presets · Variantes

| Preset | `pitch_x` | `pitch_y` | `thickness` | `bore_tenths` |
| :--- | :--- | :--- | :--- | :--- |
| Compact rectangle · Rectángulo compacto | 60 | 75 | 5 | 35 |
| Wide rectangle · Rectángulo ancho | 200 | 125 | 12 | 85 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Error** `thickness >= 5`: Allow thickness for the contact pads. · Reserva espesor para los apoyos.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
