# Drip-Irrigation Fitting

This CadQuery model generates a straight coupler, a tee, a 90° elbow or an end cap. Choose the tubing's **inner diameter**. The presets use 6 mm and 16 mm as nominal examples.

[Open the Yantra4D configurator](https://app.yantra4d.com). This cartridge is part of the Yantra4D Hyperobjects Commons.

## Modes and openings

Each mode has one part. The mode ID is also the part's `target_part`. Directions refer to the original model coordinates before export.

| Shape | Mode | Shape selector | Open ends |
| --- | --- | --- | --- |
| Straight coupler | `straight` | Ignored | −Z, +Z |
| Tee | `tee` | Ignored | −Z, +Z, +X |
| Elbow | `elbow_cap` | `elbow` or omitted | +Z, +X |
| End cap | `elbow_cap` | `end_cap` | +Z only |

The tee's side channel ends at the through channel. The elbow's two channels meet at the center of its hub. Earlier versions cut through the opposite faces of the hub, creating an extra opening on the tee and two on the elbow. Regenerate older exports of those parts if you need the corrected geometry.

In some wide, short straight couplers, the root of each prong extended past the opposite tip and blocked both ends. Each root now stops at or before the opposite tip. Regenerate those couplers as well.

## Updating older callers

**Send the mode explicitly.** A stale shape selector can no longer override a straight or tee request. Use `mode=elbow_cap` with `fitting=end_cap` to get a cap. Send `mode=elbow_cap` with the default `fitting=elbow` to get the bend.

When Yantra4D accepts a request without a mode, the normal fallback selects the first mode, `straight`. An older request that sent only `fitting=end_cap` could therefore return a cap before this change and a straight coupler afterwards. Strict requests can reject a missing mode. A legacy filename also cannot identify the part reliably because all three modes share `main.py`.

Direct script execution without a target still accepts a shape in `fitting` alone. Omitting both inputs gives the straight coupler. The selector in the configurator belongs only to `elbow_cap`.

## Parameters

| Parameter | Default | Meaning |
| --- | --- | --- |
| `tube_id` | 6 mm | Inner diameter of the tubing |
| `fitting` | `elbow` | Elbow or end cap in the combined mode |
| `barb_count` | 3 | Ridges requested per prong |
| `prong_len` | 14 mm | Length of each modeled prong |
| `grip` | 0.5 mm | Radial oversize of the ridge crest |
| `wall` | 1.4 mm | Wall parameter for the bore and collar |

The tee's side prong and both elbow legs are measured from the hub center. Only the exposed portion enters the tube. Each of these tips must extend beyond the hub radius, `tube_id / 2 + grip + wall + 0.8` mm. The configurator warns when this condition fails. The generator rejects a buried tip or a tip on the surface for those two shapes. Increase the length before rendering. The straight coupler and end cap do not have a side prong.

## Presets

| Preset | Studio ID | Archive slug |
| --- | --- | --- |
| ¼-inch straight coupler | `quarter_inch_coupler` | `quarter-inch-coupler` |
| ¼-inch tee | `quarter_inch_tee` | `quarter-inch-tee` |
| ½-inch elbow | `half_inch_elbow` | `half-inch-elbow` |

## Verification and limits

Run the [standard render and parity checks](../../CONTRIBUTING.md) and then `python tools/drip_fitting/verify_ports.py` from the repository root with the same geometry dependencies. The second check inspects the openings because a closed mesh can still contain an unintended passage.

The household profile declares the drip barb interface, with material tolerance set by the designer. Fit, pressure resistance and compatibility with a particular tube, material or fabrication process require physical testing. These digital checks provide no pressure rating.

The self-contained generator returns a CadQuery solid for export to STL, 3MF, STEP, GLB, GLTF or OBJ. The cartridge license is CERN-OHL-W-2.0.
