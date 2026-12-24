# Sand glass

Two glass bulbs neck to neck with a pierced plate between them, held in a frame of two boards and turned posts. The hole is worked out from the minutes, the size of the grains and the size of the bulbs, and the sand is drawn at any moment of its fall.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `bulb` | Two alike, open at the neck |
| `neck_plate` | Pierced; the sand falls through it |
| `neck_ring` | Two halves that clamp the necks |
| `end_board` | Two alike, with a seat for the bulb and holes for the posts |
| `post` | Turned, with a pin at each end |
| `sand_above` | What is left |
| `sand_below` | What has fallen |

The frame: millimetres, +y up and +z toward the viewer, the neck plate at the origin. The upper bulb, the upper board and one post are drawn; the lower ones are the same turned upside down

## How the parts go together

**The time.** Sand does not run like water: its flow through a hole hardly depends on how much lies above, which is why the glass keeps an even pace. It goes with the hole's diameter, less 1.4 grains, to the power of two and a half. From that and the minutes comes the volume of sand; weigh out a little more, time it, and take some away.

**The sand** has to be round, dry and sifted to one size. The hole must be at least four grains wide, or the grains wedge across it.

**Putting it together.** Fill one bulb, lay the neck plate on it, set the other bulb on top, and close the two halves of the ring round both flanges with thread, wax or glue. The bulbs' flat ends sit in the boards on a scrap of felt, and the posts' pins hold the boards apart.

**A half-hour glass** counted the watches on ships: eight turnings to a watch, one stroke of the bell more each time.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `minutes` | 3 | 0.5–60 mm | Minutes: for all the sand to fall |
| `hole` | 1.7 | 0.8–8 mm | Hole: diameter |
| `grain` | 0.35 | 0.1–1.2 mm | Grain: diameter |
| `passed` | 0.4 | 0.05–0.95 mm | Fallen: share of the sand already below |
| `bulb_dia` | 44 | 20–200 mm | Bulbs: inner diameter |
| `glass` | 1.6 | 0.8–6 mm | Glass: thickness |
| `posts` | 4 | 3–6 | Posts: number |
| `post_dia` | 9 | 4–30 mm | Post: diameter |
| `board` | 9 | 4–30 mm | Boards: thickness |
| `play` | 0.2 | 0.05–0.8 mm | Play: of the pins and the plate |

## Reproduction

```sh
y4d-spec check ./sand-glass --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Dos ampollas de vidrio cuello con cuello y entre ellas una placa perforada, dentro de un armazón de dos tablas y postes torneados. La cantidad de arena sale de los minutos, el orificio y el tamaño del grano, y la arena se dibuja en cualquier momento de su caída.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `bulb` | Dos iguales, abiertas en el cuello |
| `neck_plate` | Perforada; por ella cae la arena |
| `neck_ring` | Dos mitades que aprietan los cuellos |
| `end_board` | Dos iguales, con asiento para la ampolla y orificios para los postes |
| `post` | Torneado, con un perno en cada extremo |
| `sand_above` | La que falta por caer |
| `sand_below` | La que ya cayó |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, la placa del cuello en el origen. Se dibujan la ampolla y la tabla de arriba y un poste; las de abajo son las mismas de cabeza

### Cómo van juntas las piezas

**El tiempo.** La arena no corre como el agua: su paso por un orificio casi no depende de cuánta hay encima, y por eso el reloj lleva un ritmo parejo. Va con el diámetro del orificio, menos 1.4 granos, elevado a dos y medio. De ahí y de los minutos sale el volumen de arena; pesa un poco de más, mídelo y quita.

**La arena** debe ser redonda, seca y cernida a un solo tamaño. El orificio debe medir al menos cuatro granos, o los granos se acuñan en él.

**Armado.** Llena una ampolla, pon encima la placa del cuello, coloca la otra ampolla y cierra las dos mitades del anillo sobre ambos bordes con hilo, cera o pegamento. Los extremos planos de las ampollas se asientan en las tablas sobre un trozo de fieltro, y los pernos de los postes mantienen las tablas separadas.

**Un reloj de media hora** contaba las guardias en los barcos: ocho vueltas por guardia, con un toque de campana más cada vez.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `minutes` | 3 | 0.5–60 mm | Minutos: para que caiga toda la arena |
| `hole` | 1.7 | 0.8–8 mm | Orificio: diámetro |
| `grain` | 0.35 | 0.1–1.2 mm | Grano: diámetro |
| `passed` | 0.4 | 0.05–0.95 mm | Caída: parte de la arena que ya está abajo |
| `bulb_dia` | 44 | 20–200 mm | Ampollas: diámetro interior |
| `glass` | 1.6 | 0.8–6 mm | Vidrio: espesor |
| `posts` | 4 | 3–6 | Postes: número |
| `post_dia` | 9 | 4–30 mm | Poste: diámetro |
| `board` | 9 | 4–30 mm | Tablas: espesor |
| `play` | 0.2 | 0.05–0.8 mm | Juego: de los pernos y la placa |
