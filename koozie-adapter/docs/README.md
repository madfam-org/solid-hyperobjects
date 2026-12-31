# Bottle / Can Koozie Adapter

A sleeve or adapter generated with **CadQuery** (B-Rep) that fits a small can or
bottle into a larger cup holder and insulates it. Sized by **real vessel and
holder diameters** with a tunable fit clearance, so the printed bore matches the
drink and the outside matches the holder.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Sleeve** | `sleeve` | Straight or tapered sleeve; bore holds the vessel, outer wall can taper. |
| **Stepping Adapter** | `adapter` | Steps a small-Ø vessel up to a larger holder Ø; straight outside, optional base. |
| **Flanged insert** | `flanged` | A closed-base insert seats on a holder rim and has two opposing finger openings. |

## Flanged insert

Measure the straight section of the holder, its rim and depth, and the largest diameter of the vessel over the captured region. All inputs use mm. The independent CadQuery mode in `flanged.py` places the origin at the center of the bottom face with +Z up.

| Dimension | Nominal construction |
|---|---|
| Straight outer diameter | `outer_dia - liner_clear` |
| Inner diameter | `inner_dia + liner_clear` |
| Floor | `base_th`, always closed |
| Radial wall | Half the difference between straight outer and inner diameters, at least `wall` |
| Rim seating height | `seat_h` above the bottom face |
| Flange diameter | Straight outer diameter plus twice `flange_out` |
| Total height | `seat_h + flange_th + lip_web + thumb_r` |

Clearance is diametral. The liner slips radially by half that value in an ideal socket, and a centered vessel has an independent allowance of the same size in the bore. The flange is an axial stop. Opposing semicircular openings along X expose the vessel above the flange. A continuous web separates the cuts from the flange. Height, taper, fit clearance and base toggle on the earlier modes do not drive this mode.

Use the shallow or deep socket preset as a starting point. Check floor clearance, actual rim contact, edge finish, withdrawal, hand access and tip resistance with an inert test cylinder. A bottom-up print leaves an unsupported flange. Review support strategy and shrinkage before making a sample. No physical specimen has been measured. No retention, insulation, sealing, food contact or load claim follows from the model.

## Inserto con brida

Mide el diámetro y la profundidad del alojamiento, la superficie de apoyo y el diámetro máximo del recipiente. El origen está en el centro de la cara inferior y +Z apunta hacia arriba. La holgura es diametral. Cada ajuste admite la mitad de ese valor por lado. El fondo está cerrado y la brida debe descansar en el borde antes de que el fondo toque el alojamiento. Las dos aberturas dan acceso al recipiente. Prueba el ajuste y la extracción con un cilindro inerte. No se ha medido ninguna pieza física: quedan pendientes las pruebas de vuelco, retención y sellado.

## Parameters

| Group | Parameter | Default | Notes |
| :--- | :--- | :--- | :--- |
| Diameters | `inner_dia` | 66 mm | Vessel Ø the bore must hold (66 ≈ 355 ml can). |
| Diameters | `outer_dia` | 90 mm | Holder Ø the outside must fill. |
| Diameters | `height` | 95 mm | Overall height (Z). |
| Shape & Fit | `taper` | 6.0 mm | How much narrower the top is than the bottom (sleeve; 0 = straight). |
| Shape & Fit | `wall` | 3.0 mm | Minimum wall / insulating thickness. |
| Shape & Fit | `fit_clear` | 0.5 mm | Added to the bore, removed from the outside, for a slip fit. |
| Base | `base` | on | Close the bottom so the vessel rests on an insulating floor. |
| Base | `base_th` | 3.0 mm | Thickness of the closed base. |
| Rim and grip | `liner_clear` | 1 mm | Diametral clearance, applied once outside and once in the bore (flanged insert). |
| Rim and grip | `seat_h` | 18 mm | Height below the flange (flanged insert). |
| Rim and grip | `flange_out` | 7 mm | How far the flange reaches out (flanged insert). |
| Rim and grip | `flange_th` | 4 mm | Flange thickness (flanged insert). |
| Rim and grip | `lip_web` | 6 mm | Closed wall above the flange (flanged insert). |
| Rim and grip | `thumb_r` | 10 mm | Radius of the two finger openings (flanged insert). |

## Presets

- **355 ml Can → Cup Holder** — 66 mm bore into a 90 mm holder, closed base.
- **Slim Can Sleeve (tapered)** — 58 → 84 mm, 10 mm taper.
- **Bottle Insulator** — 70 mm bore, thick 5 mm wall, closed base.
- **Shallow socket** — flanged insert, 60 mm vessel in an 80 mm holder, 12 mm below the flange.
- **Deep socket** — flanged insert, 88 mm vessel in a 108 mm holder, 32 mm below the flange.

## Hyperobject Profile

- **Domain:** household
- **CDG interfaces:**
  - **Vessel Taper** (`profile`, internal) — the diameter/taper interface.
    `inner_dia`, `outer_dia`, `taper`, `wall` and `fit_clear` define the bore
    (vessel Ø + clearance) and the outer profile (holder Ø − clearance). Any two
    parts built at the same vessel/holder diameters share the same mating profile,
    so a sleeve and an adapter can target the same drink and the same holder.
  - **Flanged socket** (`profile`, internal) — the straight outside, the flange that
    rests on the rim and the bore of the flanged insert, set by `outer_dia`,
    `inner_dia`, `liner_clear`, `seat_h`, `flange_out` and `flange_th`.
- **Material awareness:** `tolerance_by_material` is declared so the fit clearance
  can be tuned per material/printer — a firmer grip for rigid PLA, a looser bore
  for flexible TPU.
- **Societal benefit:** rescues the mismatch between a drink and a cup holder,
  extending the life of vehicles, furniture and vessels people already own.
- **License:** CERN-OHL-W-2.0

## Engine notes

- Engine: **CadQuery** (`main.py`, and `flanged.py` for the flanged insert). Exports STL / 3MF / STEP / GLB / GLTF / OBJ.
- The script is **self-contained** (sandbox-safe): parameters are read via a
  `PARAM(lambda: name, default)` guard because the render sandbox does not expose
  `globals()` / `eval`. The final solid is assigned to `result`.
- The tapered sleeve is a lofted frustum minus a cylindrical bore; the adapter is
  a straight tube. All shipped modes and presets export **watertight**.
