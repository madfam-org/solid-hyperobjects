# Fusee and Chain

The oldest way to even out a spring. A wound spring pulls hard and a spent one pulls weakly, so the chain pulls first on the thin end of a cone and last on its wide end: what the spring loses, the longer arm gives back. The groove follows the curve that keeps the turning force the same for a spring whose pull grows evenly with each turn. The chain is made of three small plates, like a bicycle chain with no rollers.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `fusee` | The cone with its groove, its arbor and the winding square |
| `chain_barrel` | A plain drum: the chain winds on it as the clock runs, and the mainspring lives inside |
| `chain_pins` | An outside plate with its two rivets |
| `chain_middle` | It joins one pair of plates to the next |
| `chain_cap` | The other outside plate: it goes on the rivets |

The frame: millimetres. The fusee stands on the origin with its wide end down, and the barrel stands to its left at the same height, so the chain runs level from one to the other. The three plates of the chain are drawn round the origin, between two rivets on the x axis, each at its height in the chain.

## How the parts go together

**The chain.** Lay a plate with pins, put the ends of two middle plates on its pins, close it with the third plate and rivet it. Then go on from the free end of the middle plate. `family.py` works out how many links the groove holds.

**The two ends.** A pin goes up through the base of the fusee and holds the first link in the groove. Another goes down through the top flange of the barrel and holds the last one.

**The curve.** If the spring pulls `large_dia / small_dia` times harder when it is wound than when it is spent, and its pull changes evenly with each turn of the barrel, the radius of the groove after a share `t` of the turns is the wide radius divided by the square root of `1 + (q² − 1) t`, where `q` is that number of times. Measure your spring and choose the two ends.

**The height.** Each link keeps its height all the time: what leaves the groove at one height lies on the barrel at the same height. That is why the barrel cannot be much smaller than the cone.

**The rest.** The great wheel turns loose on the arbor under the fusee, and a click between the two lets the fusee be wound; the one-way hub and rim of the automatic winding family do that. The spring, its arbor and the cover come from the mainspring and barrel family.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `large_dia` | 48 | 30–120 mm | Wide end: diameter of the first turn of chain |
| `small_dia` | 28 | 14–90 mm | Thin end: diameter of the last turn. The spring, wound, may pull as many times harder as this is smaller |
| `turns` | 5 | 3–8 | Turns: of chain on the cone |
| `land` | 1.2 | 0.6–4 mm | Wall between turns: metal left between one turn of the groove and the next |
| `plate` | 1 | 0.6–3 mm | Plate thickness: there are three in the chain's height |
| `plate_wide` | 3.6 | 2–10 mm | Plate width: at the rivets |
| `link_pitch` | 6 | 3–20 mm | Link length: from one rivet to the next |
| `play` | 0.15 | 0.1–0.4 mm | Play: between plates, and round the chain in its groove |
| `barrel_dia` | 50 | 26–130 mm | Barrel diameter: outside, where the chain lies |
| `wall` | 2 | 1–6 mm | Wall and floor: of the barrel |
| `journal_dia` | 7 | 3–24 mm | Journals: of the fusee's arbor, and the hole in the barrel's floor |
| `square` | 4.5 | 2–16 mm | Winding square: across its flats |

## Reproduction

```sh
y4d-spec check ./fusee-and-chain --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_bars`, `clock_wheels`).

## En español

La forma más antigua de emparejar un resorte. Un resorte con cuerda jala fuerte y uno gastado jala poco, así que la cadena jala primero del extremo delgado de un cono y al final del ancho: lo que pierde el resorte lo devuelve el brazo más largo. El surco sigue la curva que mantiene igual la fuerza de giro con un resorte cuyo tirón crece parejo en cada vuelta. La cadena es de tres placas chicas, como una de bicicleta sin rodillos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `fusee` | El cono con su surco, su eje y el cuadrado de cuerda |
| `chain_barrel` | Un tambor liso: la cadena se enrolla en él mientras el reloj camina, y adentro vive el muelle real |
| `chain_pins` | Una placa de afuera con sus dos remaches |
| `chain_middle` | Une un par de placas con el siguiente |
| `chain_cap` | La otra placa de afuera: entra en los remaches |

El marco: milímetros. El caracol está en el origen con el extremo ancho abajo, y el tambor a su izquierda a la misma altura, para que la cadena corra a nivel de uno a otro. Las tres placas de la cadena están dibujadas alrededor del origen, entre dos remaches sobre el eje x, cada una a su altura en la cadena.

### Cómo van juntas las piezas

**La cadena.** Pon una placa con pernos, mete en ellos las puntas de dos placas de en medio, ciérrala con la tercera placa y remáchala. Sigue desde la punta libre de la placa de en medio. `family.py` calcula cuántos eslabones caben en el surco.

**Los dos extremos.** Un perno sube por la base del caracol y sujeta el primer eslabón en el surco. Otro baja por la brida de arriba del tambor y sujeta el último.

**La curva.** Si el resorte jala `large_dia / small_dia` veces más con cuerda que gastado, y su tirón cambia parejo con cada vuelta del tambor, el radio del surco después de una fracción `t` de las vueltas es el radio ancho entre la raíz cuadrada de `1 + (q² − 1) t`, donde `q` es ese número de veces. Mide tu resorte y elige los dos extremos.

**La altura.** Cada eslabón conserva su altura todo el tiempo: lo que sale del surco a cierta altura queda en el tambor a esa misma altura. Por eso el tambor no puede ser mucho más chico que el cono.

**Lo demás.** La rueda mayor gira suelta en el eje, debajo del caracol, y un trinquete entre los dos permite darle cuerda; de eso se encargan el cubo y el aro de un solo sentido de la familia de cuerda automática. El muelle, su árbol y la tapa vienen de la familia del muelle real y barrilete.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `large_dia` | 48 | 30–120 mm | Extremo ancho: diámetro de la primera vuelta de cadena |
| `small_dia` | 28 | 14–90 mm | Extremo delgado: diámetro de la última vuelta. El resorte con cuerda puede jalar tantas veces más como éste sea menor |
| `turns` | 5 | 3–8 | Vueltas: de cadena en el cono |
| `land` | 1.2 | 0.6–4 mm | Pared entre vueltas: metal que queda entre una vuelta del surco y la siguiente |
| `plate` | 1 | 0.6–3 mm | Espesor de placa: hay tres en la altura de la cadena |
| `plate_wide` | 3.6 | 2–10 mm | Ancho de placa: en los remaches |
| `link_pitch` | 6 | 3–20 mm | Largo del eslabón: de un remache al siguiente |
| `play` | 0.15 | 0.1–0.4 mm | Juego: entre placas, y alrededor de la cadena en su surco |
| `barrel_dia` | 50 | 26–130 mm | Diámetro del tambor: por fuera, donde descansa la cadena |
| `wall` | 2 | 1–6 mm | Pared y fondo: del tambor |
| `journal_dia` | 7 | 3–24 mm | Muñones: del eje del caracol, y el orificio en el fondo del tambor |
| `square` | 4.5 | 2–16 mm | Cuadrado de cuerda: entre caras |
