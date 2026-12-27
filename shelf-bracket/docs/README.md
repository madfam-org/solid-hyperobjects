# Shelf Bracket

One CadQuery L-bracket or a mirrored pair. Each arm has a separate row of
circular cuts. A full-width triangular gusset is optional.

**Gusset review hold.** The bores cross the two plates. A gusset can cover
the inside of a bore, including the two nearest the default corner. The
model and the historical preset names convey no load rating, fastener fit
or installation guidance.

**Pendiente de revisión.** El refuerzo triangular puede tapar los agujeros
cercanos a la esquina. El modelo y los nombres de los ajustes no indican
una capacidad de carga ni garantizan la compatibilidad de los tornillos.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Single Bracket** | `bracket` | One L-bracket with optional gusset and screw holes. |
| **Mirrored Pair** | `bracket_pair` | A left + right pair laid side by side on the plate. |

## Parameters

| Group | Parameter | Default | Notes |
| :--- | :--- | :--- | :--- |
| Arms & Size | `arm_h` / `arm_v` | 80 / 80 mm | Horizontal (under-shelf) and vertical (up-wall) arm lengths. |
| Arms & Size | `width` | 30 mm | Bracket width (X). |
| Structure | `thickness` | 5.0 mm | Plate thickness — clamped to ≤ ¼ of the shorter arm and < ½ width. |
| Structure | `brace` | on | Triangular gusset across the inside corner. |
| Screw Holes | `screw_d` | 4.5 mm | Diameter of each circular cut. |
| Screw Holes | `holes_per_arm` | 2 | Requested holes on each arm (0–4). |
| Screw Holes | `gap` | 10 mm | Spacing between the two brackets (pair only). |

## Presets

- **Light Shelf (60 mm)** — 60×60, 4 mm plate, gusset on.
- **Heavy-Duty Pair** — 120×100, 10 mm plate, 3 holes/arm, mirrored pair.
- **Slim (no gusset)** — 90×70, narrow, gusset off.

## Hole placement

The horizontal plate spans positive Y. Its bores run along Z. The upright
spans positive Z. Its bores run along Y. With the default 80 mm arms and
5 mm plates, the 4.5 mm cuts are centered 12 and 68 mm from the outside
corner on both axes. Earlier versions sent the upright cutter away from
the plate. Recheck geometry generated with nonzero hole counts.

Setting the count to zero leaves both plates solid. For multiple holes,
each end margin is the larger of 12 mm and the effective thickness plus
the diameter. The span between the end centers must exceed the diameter
times the number of gaps. Otherwise that arm shows a warning and uses the
existing single-hole position. The other arm keeps its own spacing.

The effective thickness is the smallest of the requested thickness, a
quarter of either arm and half the width minus 0.5 mm. Studio checks each
of those four limits in the spacing warning because its formula language
has no minimum function.

## Verification

With the pinned geometry dependencies, run
`python -m pytest shelf-bracket/tests -q` from the repository root.
The tests check each plate on both faces and at mid-depth, including the
three presets, mirrored placement and the short-arm fallback. The gusset
test records an obstruction for design review.

The internal `bolt_pattern` interface uses the two arm lengths, width,
thickness, hole count and diameter. Licensed under CERN-OHL-W-2.0.
