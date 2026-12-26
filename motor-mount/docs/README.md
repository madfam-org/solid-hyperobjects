# NEMA Motor Mount

Parametric plate or L-bracket for a NEMA 17, 23 or 34 motor, with a simplified reference body.

Official Visualizer and Configurator: Yantra4D

*Placa o soporte en L para motores NEMA 17, 23 o 34, con un cuerpo de referencia simplificado.

Visualizador y configurador oficial: Yantra4D*

**Version** 1.0.0

**Slug**: `motor-mount`

## Modes

| ID | Label | SCAD File | Parts |
|---|---|---|---|
| `mount` | Mount | `mount.scad` | mount, nema_reference |

## Parameters

| Name | Type | Default | Range | Description |
|---|---|---|---|---|
| `nema_size` | select | 17 | 17, 23, 34 | NEMA motor size (17, 23, or 34) |
| `wall_thickness` | slider | 4 | 3–8 (step 0.5) | Thickness of mount walls |
| `base_thickness` | slider | 5 | 3–10 (step 0.5) | Thickness of the mount base plate |
| `mounting_style` | select | 0 | 0, 1, 2 | Square plate, L-bracket or wide plate |
| `fn` | slider | 0 | 0–64 (step 8) | 0 = 64 facets |

## Presets

- **NEMA 17 Standard**
  `nema_size`=17, `wall_thickness`=4, `base_thickness`=5, `mounting_style`=0
- **NEMA 17 Compact**
  `nema_size`=17, `wall_thickness`=3, `base_thickness`=4, `mounting_style`=0
- **NEMA 17 L-bracket**
  `nema_size`=17, `wall_thickness`=4, `base_thickness`=5, `mounting_style`=1
- **NEMA 23 wide plate**
  `nema_size`=23, `wall_thickness`=3, `base_thickness`=5, `mounting_style`=2
- **NEMA 23 Standard**
  `nema_size`=23, `wall_thickness`=5, `base_thickness`=6, `mounting_style`=0
- **NEMA 23 Heavy Duty**
  `nema_size`=23, `wall_thickness`=6, `base_thickness`=8, `mounting_style`=0
- **NEMA 34 Standard**
  `nema_size`=34, `wall_thickness`=6, `base_thickness`=8, `mounting_style`=0

## Parts

| ID | Label | Default Color |
|---|---|---|
| `mount` | Mount | `#2c3e50` |
| `nema_reference` | NEMA Motor (reference) | `#34495e` |

## Constraints

- `wall_thickness >= 3` — Minimum 3mm thickness for structural rigidity (error)
- `base_thickness >= 3` — Base must be at least 3mm for screw support (error)
- For the square NEMA 23 plate, choose a wall thickness of at least 5 mm. At 4 mm the motor and surface holes intersect. The wide plate and L-bracket allow the full 3–8 mm range.

## Choose the footprint

Dimensions are in millimetres. Let F be the reference face width (42.3, 56.4 or 86) and T the wall thickness. The pitches are the distances between hole centres.

| Style | Plate width × depth | Surface hole pitch X × Y | Diameter |
|---|---|---|---|
| 0 · Square | (F + 2T) × (F + 2T) | (F + 2T − 10) × (F + 2T − 10) | 5 |
| 1 · L-bracket | (F + 25) × (F + 2T + 1) | (F + 12.5) × (F − 14) | 5.5 |
| 2 · Wide | (F + 25) × (F + 2T) | (F + 12.5) × (F − 14) | 5.5 |

The square plate keeps the original mounting grid. Check the fastening order and head clearance before using it. On both wider bases the surface holes sit 6.25 mm beyond the motor sides. The upright is 0.5 mm behind the reference body. The L-bracket footprint has changed. Recheck the mating surface before replacing an earlier bracket.

## Graph twin

`mount.graph.json` is a node-graph twin of `mount.py` (graph format 1.1): the mount and the
reference motor, with the L-bracket chosen by a condition on `mounting_style`. `fn` changes
nothing in a graph, whose circles are exact. Every node has a name in English and Spanish.

- **L-bracket.** The lightening hole runs along Y through the centre of the upright.
  Its diameter is half the motor face width. Its centre is halfway between the bottom
  of the base and the top of the wall. The opening leaves the two sides connected.
- **Verification.** The `nema17_bracket` preset exercises the upright in OpenSCAD,
  CadQuery and the graph. The reference motor is a separate part for checking fit.
- **Which one renders.** The scripts stay the source the platform renders and the oracle the
  graph is checked against.

## Assembly Steps

1. **Print the mount**
   0.2mm layers, 50% infill for rigidity. PETG or ABS recommended
2. **Mount motor to bracket**
   Check the actual motor dimensions, thread size, fastener length and available engagement depth.
   Hardware: nema17_motor, m3_screw
3. **Secure mount to surface**
   Check the fastener and head clearances. The wide plate and L-bracket keep the holes accessible with the motor in place.
   Hardware: m5_bolt

## Bill of Materials · NEMA 17 example

| Item | Quantity | Unit |
|---|---|---|
| NEMA 17 Motor (42x42mm) | 1 | pcs |
| M3x10mm Screw (motor mounting) | 4 | pcs |
| M5 Bolt (base mounting) | 4 | pcs |

## Render Estimates

- **base_time**: 5
- **per_unit**: 2
- **per_part**: 8
- **fn_factor**: 64
- **wasm_multiplier**: 3
- **warning_threshold_seconds**: 60

---
The reference body is illustrative. Digital checks cover geometry only. No load rating, print test or physical fit test is supplied.
