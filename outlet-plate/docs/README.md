# Outlet / Switch Plate

Compare a US single-gang plate, a blank and an EU round cover. The model uses 83.34 mm screw spacing on both US outlines and 60 mm on the EU cover. These dimensions do not establish fit or electrical suitability.

Compara una placa de un módulo, una tapa ciega y una cubierta redonda. El modelo usa una separación de 83,34 mm entre tornillos en ambos contornos de EE. UU. y de 60 mm en la cubierta europea. Estas medidas no acreditan el ajuste ni la aptitud para uso eléctrico.

Part of the **Yantra4D Hyperobjects Commons** · Official visualizer: [Yantra4D](https://app.yantra4d.com)

## Modes

| Mode | Label | Engine | File |
| :--- | :--- | :--- | :--- |
| `single_gang` | Single-Gang Plate | CadQuery B-Rep | `main.py` |
| `blank_plate` | Blank Plate | CadQuery B-Rep | `main.py` |
| `eu_round` | EU Round Cover | CadQuery B-Rep | `main.py` |

Each mode dispatches on `target_part`; the `parts[]` id matches the built value so the platform renders each mode distinctly.

## Parameters

`device` is a `select` (duplex outlet, toggle, rocker/Decora, round) that cuts the matching window on the single-gang plate. Plate thickness, a common oversize, extra width, corner radius, EU window diameter and a countersink toggle are also available.

For a US single-gang plate or blank, `oversize` adds equally to the two
outside dimensions. `extra_width` adds to the total width only, split
evenly between the two sides. It defaults to zero. Neither parameter moves
the screw centres or changes the opening. The EU round cover ignores both.

The rocker study adds 9.398 mm on both axes and another 2.032 mm in width.
This gives an 81.28 × 123.698 × 5.08 mm outline. The opening, corner
treatment and mounting details are illustrative. These dimensions do
not establish fit, mounting compatibility or an electrical rating.

## Dimensions used in the model

| Feature | Dimension |
| :--- | :--- |
| US single-gang plate, default outline | 2.75 × 4.5 in (69.85 × 114.3 mm) |
| US screw spacing and hole diameter | 83.34 mm between centres, Ø3.6 mm |
| Duplex cutout | Ø34.9 mm lobes on 34.9 mm centers (figure-8) |
| Toggle slot | 9.5 × 21 mm |
| Rocker/Decora window | 26.4 × 66.7 mm |
| EU round box screw spacing | 60 mm |

The model cuts the openings and screw holes from a blank. On US outlines it rounds the corners before cutting the openings when a corner radius is set. Optional countersinks widen toward the front face.

## Hyperobject Profile

- **Domain:** household
- **CDG interfaces:**
  - **Device Box Screw Pattern** (`bolt_pattern`, US/EU wall box) — the 3.28 in / 60 mm mounting pattern.
  - **Device Window** (`profile`, internal) — the device-specific opening.
- **Material awareness:** none required (rigid flat plate).
- **Societal benefit:** Compare the plate outlines and see how much border surrounds each opening.
- **License:** CERN-OHL-W-2.0

## Verification

The render check covers all three modes and four presets. Each case expects one watertight solid with positive volume. Run `python -m pytest outlet-plate/tests -q` from the repository root to check the rocker outline, opening and screw centres, the width adjustment on both US outlines and the unchanged EU cover.

## Modification notice

Modified on 2026-12-28. The US outlines accept an optional extra width.
Finer dimensions and a rocker preset reproduce an illustrative outline.
This study carries no electrical approval or mounting certification.
