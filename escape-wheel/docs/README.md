# Escape wheel

The last wheel of a clock's train, the one the escapement lets past one tooth at a time. This one is cut for a **dead-beat** escapement: its teeth are pointed and the leading face falls back, so that nothing but the tip of a tooth ever touches a pallet. It works with `escapement-pallets`, cut for the same tooth count and diameter.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

The defaults are a teaching size, larger than most clock movements, so that a hand and an eye can follow it. With a pendulum that takes one second for each swing, 30 teeth turn once a minute, which is why a seconds hand can sit on this wheel's arbor.

The frame is shared with `escapement-pallets`: millimetres, the origin on the wheel's axis on its lower face, +z toward the viewer, tooth 0 with its leading corner on +x. Seen from +z the wheel turns **clockwise**.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 30 | 24–60 | Teeth: with a one-second pendulum, 30 teeth turn once a minute |
| `outer_dia` | 80 | 40–160 mm | Diameter: across the tips of the teeth; the pallets must be cut for the same figure |
| `tooth_height` | 8 | 3–20 mm | Tooth height: from the rim to the tip |
| `tip_width` | 0.5 | 0.2–1.5 mm | Tip width: the narrow land at the end of a tooth |
| `undercut` | 1.6 | 0.5–5 mm | Undercut: how far the leading face falls back, so that only the tip touches |
| `tooth_base` | 5 | 1–12 mm | Tooth base: width of a tooth inside the rim |
| `rim_width` | 4 | 2–12 mm | Rim width: thickness of the ring the teeth stand on |
| `spokes` | 5 | 3–8 | Spokes: how many spokes |
| `spoke_width` | 4 | 1.5–10 mm | Spoke width: width of each spoke |
| `hub_dia` | 14 | 5–40 mm | Hub diameter: the disc at the centre |
| `bore` | 3 | 1–12 mm | Bore: hole for the arbor |
| `thickness` | 3 | 1–8 mm | Thickness: of the whole wheel |

## What the shape is for

- **The undercut.** A tooth that is still being held must touch the pallet at one point only. If its leading face were radial, the pallet would meet it below the tip as the anchor swings on. The manifest refuses an undercut below 15 % of the tooth height.
- **The narrow tip.** The pallet corner has to pass behind the tooth that has just left. A wide tip needs more drop, and drop is lost motion.
- **The spokes.** The wheel starts and stops at every beat, so a light rim matters more than a stiff one.

## Reproduction

```sh
y4d-spec check ./escape-wheel --render --require-openscad --parity --openscad-path libs --openscad-path .
```

Two sources build the same solid from the same parameters: `main.py` (CadQuery) and a native node graph, `wheel.graph.json`. `--parity` compares them at the defaults.

## En español

La última rueda del tren de un reloj, la que el escape deja pasar diente por diente. Ésta se corta para un escape **de reposo**: sus dientes terminan en punta y la cara delantera retrocede, para que sólo la punta de un diente toque una paleta. Trabaja con `escapement-pallets`, cortadas para el mismo número de dientes y el mismo diámetro.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma su exactitud.

Los valores iniciales son de tamaño didáctico, mayores que los de casi cualquier maquinaria, para seguirla con la mano y con la vista. Con un péndulo que tarda un segundo en cada oscilación, 30 dientes dan una vuelta por minuto; por eso el segundero puede ir en el eje de esta rueda.

El marco es común con `escapement-pallets`: milímetros, con el origen en el eje de la rueda sobre su cara inferior, +z hacia quien mira y el diente 0 con su esquina delantera en +x. Vista desde +z, la rueda gira **en el sentido de las agujas del reloj**.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 30 | 24–60 | Dientes: con un péndulo de un segundo, 30 dientes dan una vuelta por minuto |
| `outer_dia` | 80 | 40–160 mm | Diámetro: entre las puntas de los dientes; las paletas se cortan para la misma medida |
| `tooth_height` | 8 | 3–20 mm | Altura del diente: del aro a la punta |
| `tip_width` | 0.5 | 0.2–1.5 mm | Ancho de la punta: la cara angosta al final del diente |
| `undercut` | 1.6 | 0.5–5 mm | Rebaje: cuánto retrocede la cara delantera, para que sólo toque la punta |
| `tooth_base` | 5 | 1–12 mm | Base del diente: ancho del diente dentro del aro |
| `rim_width` | 4 | 2–12 mm | Ancho del aro: espesor del anillo que lleva los dientes |
| `spokes` | 5 | 3–8 | Rayos: cuántos rayos |
| `spoke_width` | 4 | 1.5–10 mm | Ancho de los rayos: ancho de cada rayo |
| `hub_dia` | 14 | 5–40 mm | Diámetro del cubo: el disco del centro |
| `bore` | 3 | 1–12 mm | Barreno: orificio para el eje |
| `thickness` | 3 | 1–8 mm | Espesor: de toda la rueda |

- **El rebaje.** El diente detenido debe tocar la paleta en un solo punto. Con una cara radial, la paleta lo tocaría debajo de la punta mientras el áncora sigue su camino. El manifiesto rechaza un rebaje menor que el 15 % de la altura del diente.
- **La punta angosta.** La esquina de la paleta tiene que pasar detrás del diente que acaba de salir. Una punta ancha pide más caída, y la caída es movimiento perdido.
- **Los rayos.** La rueda arranca y se detiene en cada golpe, así que importa más un aro ligero que uno rígido.
