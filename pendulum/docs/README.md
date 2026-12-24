# Pendulum

A rod with a bob, hung from an arbor: the part of a clock that keeps the beat. It goes with `escape-wheel` and `escapement-pallets`.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

The frame: millimetres, the origin on the arbor's axis at the middle of the thickness, +z toward the viewer. The pendulum hangs along −y, at rest.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `length` | 248.5 | 80–1000 mm | Length: from the arbor to the centre of the bob; 248.5 mm swings there and back in about one second, 994 mm in about two |
| `bob_dia` | 50 | 20–160 mm | Bob diameter: the weight at the end |
| `bob_thickness` | 12 | 4–40 mm | Bob thickness: front to back |
| `bob_chamfer` | 3 | 0.5–15 mm | Bob edge: a thinner edge meets less air |
| `rod_width` | 6 | 2–20 mm | Rod width: across the swing |
| `rod_thickness` | 3 | 1.5–10 mm | Rod thickness: front to back, and the eye's too |
| `eye_dia` | 14 | 6–40 mm | Eye diameter: the disc around the arbor |
| `bore` | 3 | 1–12 mm | Bore: hole for the arbor |

## Length and time

For a small swing, the time there and back is `2π √(length / g)`. The weight does not appear in it. With `g` = 9.807 m/s²:

| Length | There and back |
| ---: | ---: |
| 62 mm | 0.50 s |
| 248.5 mm | 1.00 s |
| 994 mm | 2.00 s |

That formula is for a weight gathered at one point. Here the rod and the eye have weight too, and the bob has a size, so a real one differs a little. Its length is adjusted against a good clock, never trusted from a drawing. A wide swing also takes slightly longer than a narrow one.

An escape wheel advances one tooth for each swing there and back, so a wheel of 30 teeth turns once in 30 seconds with the default, and once a minute with 994 mm.

## Reproduction

```sh
y4d-spec check ./pendulum --render --require-openscad --parity --openscad-path libs --openscad-path .
```

Two sources build the same solid from the same parameters: `main.py` (CadQuery) and a native node graph, `pendulum.graph.json`. `--parity` compares them at the defaults.

## En español

Una varilla con una lenteja, colgada de un eje: la parte del reloj que marca el compás. Va con `escape-wheel` y `escapement-pallets`.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma su exactitud.

El marco: milímetros, con el origen en el eje, a la mitad del espesor, y +z hacia quien mira. El péndulo cuelga hacia −y, en reposo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `length` | 248.5 | 80–1000 mm | Largo: del eje al centro de la lenteja; con 248.5 mm va y vuelve en alrededor de un segundo, con 994 mm en alrededor de dos |
| `bob_dia` | 50 | 20–160 mm | Diámetro de la lenteja: el peso del extremo |
| `bob_thickness` | 12 | 4–40 mm | Espesor de la lenteja: de frente a fondo |
| `bob_chamfer` | 3 | 0.5–15 mm | Canto de la lenteja: un canto más delgado encuentra menos aire |
| `rod_width` | 6 | 2–20 mm | Ancho de la varilla: a lo ancho de la oscilación |
| `rod_thickness` | 3 | 1.5–10 mm | Espesor de la varilla: de frente a fondo, y también el del ojo |
| `eye_dia` | 14 | 6–40 mm | Diámetro del ojo: el disco alrededor del eje |
| `bore` | 3 | 1–12 mm | Barreno: orificio para el eje |

Con una oscilación pequeña, el tiempo de ida y vuelta es `2π √(largo / g)`; el peso no aparece. Esa fórmula vale para un peso reunido en un punto. Aquí también pesan la varilla y el ojo, y la lenteja tiene tamaño, así que uno real difiere un poco: su largo se ajusta contra un buen reloj. Una oscilación amplia tarda un poco más que una angosta.

La rueda de escape avanza un diente por cada ida y vuelta: una de 30 dientes da una vuelta en 30 segundos con el valor inicial, y en un minuto con 994 mm.
