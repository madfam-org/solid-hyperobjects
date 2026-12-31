# Round clock case

A round case for the clocks everyone knows: on two legs with a pair of bells it is an alarm clock, on a wall it is the kitchen or the school clock, and two back to back on a bracket make the clock over a station platform.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `drum` | Open in front, with holes behind for the keys |
| `bezel` | Snaps on over the glass |
| `glass` | Flat, held by the bezel |
| `leg` | Two, screwed in below |
| `bell` | Two, each on its post |
| `bell_post` | Screwed into the drum |
| `carry_handle` | Joins the tops of the two posts |
| `wall_arm` | Takes two drums back to back |

The frame: millimetres, +y up and +z toward the viewer, the middle of the dial at the origin with its back on the plane z = 0

## How the parts go together

**The front.** The dial drops on to its ledge, the glass on the drum's edge, and the bezel snaps over both: its small lip passes the ridge outside the drum.

**An alarm clock.** Screw the legs in below and the posts above, hang the bells on the posts and put the handle on top. The hammer of `alarm-works` comes out between the bells through the slot at twelve.

**A wall clock** needs none of these: hang it by the keyhole behind.

**A station clock.** Bolt two drums on the two rings of the bracket, back to back. Both are secondary clocks of an `impulse-clock`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `dial_dia` | 120 | 50–500 mm | Dial: diameter |
| `front` | 14 | 5–60 mm | In front of the dial: room for the hands |
| `deep` | 46 | 14–200 mm | Behind the dial: room for the movement |
| `wall` | 2.4 | 1.2–10 mm | Wall: thickness |
| `glass_thick` | 2 | 1–6 mm | Glass: thickness |
| `keys` | 4 | 0–6 | Key holes: in a ring round the middle |
| `key_dia` | 9 | 3–40 mm | Hole size: for keys and knobs |
| `leg_long` | 26 | 8–120 mm | Legs: length |
| `bell_dia` | 52 | 20–200 mm | Bells: diameter |
| `stud_dia` | 6 | 3–24 mm | Studs: of legs and bell posts |
| `play` | 0.3 | 0.1–0.8 mm | Play: between pieces |

## Reproduction

```sh
y4d-spec check ./drum-clock-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_bars`, `clock_cases`).

## En español

Una caja redonda para los relojes que todo el mundo conoce: con dos patas y un par de campanas es un despertador, en la pared es el reloj de la cocina o de la escuela, y dos espalda con espalda en un soporte son el reloj del andén.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `drum` | Abierto al frente, con orificios atrás para las llaves |
| `bezel` | Entra a presión sobre el vidrio |
| `glass` | Plano, sujeto por el bisel |
| `leg` | Dos, atornilladas por abajo |
| `bell` | Dos, cada una en su poste |
| `bell_post` | Atornillado en el tambor |
| `carry_handle` | Une las puntas de los dos postes |
| `wall_arm` | Sostiene dos tambores espalda con espalda |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, el centro de la carátula en el origen y su revés en el plano z = 0

### Cómo van juntas las piezas

**El frente.** La carátula cae en su cornisa, el vidrio en el borde del tambor, y el bisel entra a presión sobre los dos: su labio pasa el filete que rodea el tambor.

**Un despertador.** Atornilla las patas abajo y los postes arriba, cuelga las campanas en los postes y pon el asa encima. El martillo de `alarm-works` sale entre las campanas por la ranura de las doce.

**Un reloj de pared** no necesita nada de eso: se cuelga del ojal de atrás.

**Un reloj de estación.** Atornilla dos tambores a los dos aros del soporte, espalda con espalda. Los dos son relojes secundarios de un `impulse-clock`.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `dial_dia` | 120 | 50–500 mm | Carátula: diámetro |
| `front` | 14 | 5–60 mm | Frente a la carátula: espacio para las manecillas |
| `deep` | 46 | 14–200 mm | Detrás de la carátula: espacio para la máquina |
| `wall` | 2.4 | 1.2–10 mm | Pared: espesor |
| `glass_thick` | 2 | 1–6 mm | Vidrio: espesor |
| `keys` | 4 | 0–6 | Orificios para llaves: en círculo alrededor del centro |
| `key_dia` | 9 | 3–40 mm | Tamaño del orificio: para llaves y perillas |
| `leg_long` | 26 | 8–120 mm | Patas: largo |
| `bell_dia` | 52 | 20–200 mm | Campanas: diámetro |
| `stud_dia` | 6 | 3–24 mm | Espárragos: de patas y postes de campana |
| `play` | 0.3 | 0.1–0.8 mm | Juego: entre piezas |
