# Air-Wound Clock Capsule

What winds a clock that nobody winds. A sealed capsule with waved walls swells when the room warms or the air thins, and shrinks when it cools or the air grows heavy. A soft spring keeps pushing it back. Each swelling moves a rod a few millimetres, a chain turns that into part of a turn of the mainspring's arbor, and a ratchet keeps it.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `diaphragm` | A thin waved shell: two of them, rim to rim, make the capsule |
| `capsule_cup` | It holds the capsule and lets the air of the room reach it |
| `push_rod` | The plate that rides on the capsule, with the rod that comes out through the lid |
| `return_spring` | It pushes the capsule shut again |
| `cup_lid` | It holds the spring down and guides the rod |

The frame: millimetres, every part on one upright axis and at the height it works at, with the capsule at its smallest: z = 0 is the bottom of the cup. The half capsule is drawn on its own rim, z = 0, with its middle up.

## How the parts go together

**The capsule.** Print or press two halves and join them rim to rim. In a real clock they are thin brass, soldered shut with a gas inside that swells a great deal for each degree. Printed ones show the shape and the travel and hold no gas for long.

**Going together.** The lower half's peg goes into the floor of the cup, the push rod's plate onto the upper half's peg, the spring over the rod, and the lid over all of it. The windows in the cup are part of the machine: without them the capsule would feel only the air shut in with it.

**The way out.** The hole at the end of the rod takes a short chain. It goes once round the outer ring of a one-way wheel, like the hub and rim of the automatic winding family, on the arbor of the mainspring. The rod pulls it when the capsule shrinks; when it swells, a small spring takes up the slack and the ratchet holds the arbor.

**How much it gives.** Very little at a time, which is why these clocks beat with a torsion pendulum, the most frugal one there is.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `capsule_dia` | 80 | 40–200 mm | Capsule diameter: at its rim |
| `skin` | 0.8 | 0.4–2 mm | Skin: thickness of the shell, measured upright |
| `waves` | 3 | 2–6 | Waves: from the rim to the middle: with more of them the capsule bends more easily |
| `wave_height` | 2.5 | 1–8 mm | Wave height: from trough to crest |
| `dome` | 5 | 2–20 mm | Rise: how much higher the middle stands than the rim |
| `stub_dia` | 14 | 6–40 mm | Middle boss: it takes the push |
| `travel` | 8 | 3–30 mm | Travel: how far the rod may move |
| `wall` | 2.5 | 1.2–8 mm | Wall: of cup, plate and lid |
| `rod_dia` | 6 | 3–20 mm | Rod: its diameter |
| `play` | 0.3 | 0.1–1 mm | Play: between moving parts |
| `strip` | 1.6 | 0.8–5 mm | Strip: side of the spring's square section |
| `coils` | 4 | 3–8 | Coils: free turns between the two flat ends |

## Reproduction

```sh
y4d-spec check ./aneroid-capsule --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_bars`, `clock_wheels`).

## En español

Lo que le da cuerda a un reloj al que nadie le da cuerda. Una cápsula sellada de paredes onduladas se hincha cuando el cuarto se calienta o el aire se aligera, y se encoge cuando se enfría o el aire pesa más. Un resorte suave la empuja de regreso. Cada hinchazón mueve una barra unos milímetros, una cadena la convierte en parte de una vuelta del árbol del muelle real, y un trinquete la guarda.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `diaphragm` | Una concha delgada y ondulada: dos, borde con borde, forman la cápsula |
| `capsule_cup` | Sostiene la cápsula y deja que le llegue el aire del cuarto |
| `push_rod` | El plato que va sobre la cápsula, con la barra que sale por la tapa |
| `return_spring` | Vuelve a cerrar la cápsula |
| `cup_lid` | Detiene el resorte y guía la barra |

El marco: milímetros, todas las piezas en un mismo eje vertical y a la altura a la que trabajan, con la cápsula en su tamaño menor: z = 0 es el fondo de la copa. La media cápsula está dibujada sobre su propio borde, z = 0, con el centro hacia arriba.

### Cómo van juntas las piezas

**La cápsula.** Imprime o prensa dos mitades y únelas borde con borde. En un reloj de verdad son de latón delgado, soldadas, con un gas adentro que se hincha mucho por cada grado. Las impresas enseñan la forma y el recorrido y no guardan gas por mucho tiempo.

**Cómo van juntas.** La espiga de la mitad de abajo entra en el fondo de la copa, el plato de la barra en la espiga de la mitad de arriba, el resorte alrededor de la barra, y la tapa encima de todo. Las ventanas de la copa son parte de la máquina: sin ellas la cápsula sólo sentiría el aire encerrado con ella.

**La salida.** El orificio en la punta de la barra recibe una cadena corta. Da una vuelta al aro de una rueda de un solo sentido, como el cubo y el aro de la familia de cuerda automática, en el árbol del muelle real. La barra la jala cuando la cápsula se encoge; cuando se hincha, un resorte chico recoge lo flojo y el trinquete detiene el árbol.

**Cuánto da.** Muy poco cada vez, y por eso estos relojes laten con un péndulo de torsión, el más ahorrador que hay.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `capsule_dia` | 80 | 40–200 mm | Diámetro de la cápsula: en su borde |
| `skin` | 0.8 | 0.4–2 mm | Pared: espesor de la concha, medido en vertical |
| `waves` | 3 | 2–6 | Ondas: del borde al centro: con más ondas la cápsula cede con más facilidad |
| `wave_height` | 2.5 | 1–8 mm | Altura de la onda: del valle a la cresta |
| `dome` | 5 | 2–20 mm | Alzado: cuánto más alto está el centro que el borde |
| `stub_dia` | 14 | 6–40 mm | Apoyo central: recibe el empuje |
| `travel` | 8 | 3–30 mm | Recorrido: cuánto puede moverse la barra |
| `wall` | 2.5 | 1.2–8 mm | Pared de la copa: de la copa, el plato y la tapa |
| `rod_dia` | 6 | 3–20 mm | Barra: su diámetro |
| `play` | 0.3 | 0.1–1 mm | Juego: entre piezas que se mueven |
| `strip` | 1.6 | 0.8–5 mm | Tira: lado de la sección cuadrada del resorte |
| `coils` | 4 | 3–8 | Espiras: vueltas libres entre los dos extremos planos |
