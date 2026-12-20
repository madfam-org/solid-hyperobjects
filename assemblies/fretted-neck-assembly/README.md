# Fretted neck, strung

The neck of a guitar of classical size with everything that goes on it: 34 components, 33 mates.

**Unmeasured.** No unit has been built. Nothing here is a claim about how it sounds, plays or holds string tension.

| Component | Source | Made or bought |
| :-- | :-- | :-- |
| `neck` (root), `fingerboard`, `nut` | [`fretted-neck`](../../fretted-neck/docs/README.md), [`fingerboard`](../../fingerboard/docs/README.md), [`string-nut`](../../string-nut/docs/README.md) | made |
| `fret_1` … `fret_19` | standard part `fret-wire`, each cut to the width of the board where it sits | bought |
| `string_1` … `string_6` | standard part `instrument-string`: 0.711, 0.813, 1.016, 0.762, 0.889 and 1.092 mm, a classical set | bought |
| `tuner_1` … `tuner_6` | standard part `tuning-machine`, for a 10 mm hole | bought |

The strings run on to where a bridge would hold them, 650 mm from the nut, because there is no body here. The stiffener that goes in the neck's channel is bought too, and is not drawn: no standard part describes one yet.

## Numbers

The scale length, the widths, the body joint and the 19 frets are the `classical-650` preset of the cartridges, with their sources in each README. The string gauges are those of the catalogue entry. The string spreads and heights are the cartridges' defaults, not a standard.

Each string's length is the distance from its nut end to its saddle end, so the outer strings, which fan out, are 0.07 mm longer than the scale. Each fret's length is the board's width at that fret.

## Check it, and build a twin from it

```sh
y4d-spec assembly check assemblies/fretted-neck-assembly/assembly.json --commons . --collision
y4d-spec twin build assemblies/fretted-neck-assembly/assembly.json --commons . --out <directory>
```

The second command writes one model with a named node per component, and a data file that gives every string's position at every fret.

## En español

El mástil de una guitarra de tamaño clásico con todo lo que lleva: 34 componentes y 33 uniones. **Sin medir:** no se ha construido ninguna unidad. El mástil, el diapasón y la cejuela se fabrican; los 19 trastes, las seis cuerdas y las seis maquinarias se compran. Las cuerdas siguen hasta donde las sujetaría un puente, a 650 mm de la cejuela, porque aquí no hay cuerpo.
