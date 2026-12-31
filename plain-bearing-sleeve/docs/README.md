# Straight plain bearing sleeve

Use the annular solid to reserve space between a shaft and its housing. Bore is the nominal inner diameter. Add twice the radial wall to obtain the nominal outer diameter. The origin is the centre of the first end. The opposite end lies along +Z at the chosen length. All inputs are in millimetres. Default bore, wall and length are 12, 1 and 15. The thin and long presets are alternate envelopes.

One body per render. The uniform envelope omits end chamfers, seams, installed bore growth, free-state oversize, wear and load limits. Check the manufacturer's drawing and installation requirements separately.

# Casquillo liso

Reserva el espacio entre el eje y su alojamiento. El diámetro exterior nominal es el diámetro interior más dos espesores de pared. El origen está en el centro del primer extremo y la longitud avanza hacia +Z. Las medidas iniciales son 12 mm de diámetro interior, 1 mm de pared y 15 mm de longitud. Las variantes fina y larga cambian las tres medidas.

El sólido omite chaflanes, juntas, cambios de montaje, sobredimensión inicial, desgaste y límites de carga. Consulta el plano y los requisitos de instalación del fabricante.

## Parameters · Parámetros

| Parameter | Meaning · Significado | Range | Step | Default |
| :--- | :--- | :--- | :--- | :--- |
| `bore_mm` | Bore (mm) · Diámetro interior (mm) | 4–40 | 1 | 12 |
| `wall_mm` | Wall (mm) · Espesor de pared (mm) | 0.5–4 | 0.5 | 1 |
| `length_mm` | Length (mm) · Longitud (mm) | 4–60 | 1 | 15 |

## Presets · Variantes

| Preset | `bore_mm` | `wall_mm` | `length_mm` |
| :--- | :--- | :--- | :--- |
| Thin sleeve · Casquillo fino | 6 | 0.5 | 8 |
| Long sleeve · Casquillo largo | 24 | 2 | 40 |

## Constraints · Restricciones

The configurator checks these before it renders. An error stops the render and a warning does not. · El configurador las revisa antes de generar la pieza. Un error la detiene; un aviso no.

- **Warning · Aviso** `bore_mm <= 30 * wall_mm`: The wall is thinner than one thirtieth of the bore: it can lose its roundness when pressed in. · La pared mide menos de un treintavo del diámetro: puede perder redondez al insertarse.

## Near relatives in this commons

The `spacer` mode of [`pcb-standoff`](../../pcb-standoff/) is also a bored cylinder, sized to M2, M2.5 and M3 screws. This sleeve is set by shaft diameter, wall and length.

## Making it · Fabricación

The wall of the `thin` preset is 0.5 mm, less than two passes of a common 0.4 mm nozzle. Treat it as an envelope for a bought or turned part.

La pared de la variante `thin` mide 0.5 mm, menos de dos pasadas de una boquilla común de 0.4 mm. Úsala como volumen para una pieza comprada o torneada.

## Status · Estado

Dimensions in millimetres. No physical specimen has been measured. The geometry has been checked in software only. Check material, clearance and loads separately.

Medidas en milímetros. No se ha medido ninguna pieza física. La geometría solo se ha comprobado en software. Verifica por separado material, holguras y cargas.

## Licence

CERN-OHL-W-2.0 · Innovaciones MADFAM · [License](../LICENSE)
