# Classical guitar · Guitarra clásica

This 650 mm [assembly](assembly.json) adds a hollow body and string support to the [strung neck](../fretted-neck-assembly/). It keeps the same 34 neck members, string endpoints, tuning and 19 fret positions. Each of the 54 components has a name. The 53 mates form a tree rooted at the neck. No overlap exemptions are declared.

**Unmeasured.** This is an independently drawn instrument. A numerical fit says nothing about safety under tension, intonation, tone or the strength of a real build.

## Coordinate frame and parts

Millimetres from the nut, x toward the saddle, y toward string 1, z out of the soundboard. The glue plane at the fingerboard is z = 0. The 12th fret is the body joint at x = 325. The body ends at x = 815. The bridge datum at x = 650 lies directly under the saddle crest. The string axes finish at z = 13.5.

| Count | Components | Construction |
| ---: | --- | --- |
| 3 | `neck`, `fingerboard`, `nut` | The [three original cartridges](../fretted-neck-assembly/README.md) |
| 31 | `string_1` … `string_6`, `fret_1` … `fret_19`, `tuner_1` … `tuner_6` | Bought parts from the standard parts catalogue |
| 1 | `rim` | [Sides, linings and two end blocks](../../guitar-rim/docs/README.md) in one solid |
| 2 | `soundboard`, `back` | [Two plate modes](../../guitar-plate/docs/README.md), 2.7 and 2.6 mm thick |
| 1 | `rosette` | [Inlay](../../guitar-rosette/docs/README.md) seated flush around the 87 mm soundhole |
| 14 | `brace_fan_1` … `7`, `brace_harmonic_upper` and `lower`, `brace_closing_bass` and `treble`, `brace_back_1` … `3` | [Tapered strip](../../guitar-brace/docs/README.md) with individual lengths, heights and orientations |
| 2 | `bridge` and `saddle` | [Bridge](../../guitar-bridge/docs/README.md) with a 5 mm high slot floor and a separate [saddle](../../guitar-saddle/docs/README.md) with six bearing lands |

The plates, braces, bridge and saddle use nominal finished dimensions. Strings stop at the bearing line. The drawing does not include the segments beyond the speaking length, knots, a neck stiffener, adhesive, hardware for the heel joint, finish, neck relief or allowances for fitting. The reference assembly is flat and uncompensated. The bridge holes have no strings through them.

Each [nut slot](../../string-nut/docs/README.md#fitted-seats) supports the lower rim of its string at the nominal action. When changing the string set or neck, match the gauges, scale, endpoint heights, spreads and board thickness in the nut settings. Check the loaded action separately.

## Evidence and inputs

For the full-size preset, [one instrument manufacturer](https://usa.yamaha.com/musical-instruments/guitars-basses-amps/products/classical-nylon-guitars/c-cx/specs.html) and [an independent maker](https://www.salaguitars.com/en/classical-guitares/diane/) both give a 490 mm body length, 370 mm lower bout and 650 mm scale. [Other builds](https://www.andyculpepper.com/contactorder) include 485 × 371 mm at that scale. Only the shared dimensions name the preset. The rest are original design choices. No outline or plan was traced.

The [neck sources](../../fretted-neck/docs/README.md) give the established fret and width readings. Each cartridge links its other references. The [assembly input](classical-650.preset.json) repeats the body values explicitly so that they travel with an evaluated twin. The soundboard and back must use the rim's length and width. The rim must deduct those same plate thicknesses. Match the groove and inlay, bridge and saddle, and all six gauges. Changing a glue frame can move a brace without changing its shape.

## Reproduce

From the repository root, install the geometry extra at the [repository pin](../../CONTRIBUTING.md). Use a new output directory.

```sh
src=assemblies/classical-guitar
out=$(mktemp -d)
y4d-spec assembly check "$src/assembly.json" --commons . --collision
python "$src/verify.py" --step "$out/classical-650.step" > "$out/fit.json"
y4d-spec twin build "$src/assembly.json" --commons . \
  --preset "$src/classical-650.preset.json" --out "$out/pack" \
  --tolerance 0.05 --angular-tolerance 0.16
```

The assembly check evaluates the document. The [fit check](verify.py) resolves the preset, evaluates constraints, checks placement and collision, verifies full planar contact on 19 seats including the 14 brace feet, and checks the six nut and six saddle contacts. It closes the port at the inner face for the air volume calculation. Cutting the rim, blocks and braces from the prism of the actual back must leave one connected solid. The port slug is excluded from the chamber. The report includes component volumes, reference areas and the resolved assembly digest.

For a reversible study, copy the preset outside this tree, set `brace_fan_4.bar_height` to 4.0 in its `components` block, and pass that copy to both `verify.py --preset` and `twin build --preset`. Check the digest, centre brace volume and free air volume. A separate control is to lower `saddle.axis_height` by 0.3. The six contacts should then fail, even though a gap creates no collision.

## En español

Guitarra de 650 mm con 54 componentes y 53 uniones. Conserva el mástil encordado. Los aros, las dos placas, la roseta, los catorce refuerzos, el puente y la selleta completan la caja y el apoyo de las seis cuerdas. El origen está en la cejuela. El talón cae en x = 325 mm y la selleta en x = 650 mm.

El programa de comprobación resuelve los parámetros, revisa los apoyos y calcula el aire interior con la boca cerrada en la cara interna. Los contactos de la cejuela y la selleta se comprueban por separado. Un hueco no produce una colisión. Los controles de ejemplo cambian la altura de una vareta y la de la selleta.

Cada [ranura de la cejuela](../../string-nut/docs/README.md#apoyos-individuales) sostiene el borde inferior de su cuerda a la altura nominal. Si cambias el encordado o el mástil, ajusta los calibres, la escala, las alturas y separaciones de los extremos y el espesor del diapasón en la cejuela. Comprueba la acción bajo tensión por separado.

**Sin medir.** Las fuentes de la tabla documentan las dimensiones de referencia. Las demás son de diseño. No se representan los nudos, las prolongaciones de las cuerdas, el refuerzo del mástil, la fijación del talón, la cola, el acabado ni los ajustes de fabricación. La comprobación geométrica no acredita resistencia, seguridad bajo tensión, afinación ni sonido.
