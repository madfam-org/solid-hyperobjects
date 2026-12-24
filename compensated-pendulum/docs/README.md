# Compensated Pendulum

Two ways to keep a pendulum the same length in summer and winter. A steel rod grows when it warms, and the clock loses. In the gridiron, steel rods let the bob down while brass rods, which grow more, lift it back up: with the right lengths nothing moves. In the mercury pendulum the bob is a jar, and the mercury climbs in it as the rod grows. The lengths come from how much each metal grows.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `outer_down` | Steel: it hangs from the suspension and carries the rest |
| `outer_up` | Brass: it stands on the outer frame |
| `inner_down` | Steel: it hangs from the outer pair |
| `inner_up` | Brass: it stands on the inner pair |
| `centre_rod` | Steel: it hangs from the last pair and carries the bob |
| `jar` | For the mercury, with a line at the height that keeps time |
| `jar_stirrup` | It holds the jar under a steel rod |

The frame: millimetres, drawn hanging, +y up and +z toward the viewer. The top of the outer frame lies on y = 0, and the middle of the bob, or of the mercury, on y = −`length`. All the rods lie in the plane z = 0.

## How the parts go together

**The gridiron.** Lay the outer frame flat, open side up. Each pair drops into the one before it from the front: the notches in the bars are open on that side. Brass feet stand in the shallow seats, steel heads hang over the bars. A pin or a drop of glue at the front keeps them in.

**The lengths.** Down through steel, up through brass, down, up, and down once more to the bob. Let `B` be the length of brass in the way and `length` the pendulum's: steel measures `length + B`. Nothing moves when `(length + B) × steel = B × brass`, so `B = length × steel ÷ (brass − steel)`. `family.py` divides it between the two brass pairs.

**The jar.** It stands in the stirrup and the stirrup hangs from a steel rod. Fill it to the line. Rod and stirrup go down with the heat, and the middle of the mercury goes up twice as slowly as its surface: the line is where the two cancel, a little over a seventh of the pendulum's length for a steel rod and a glass jar.

**Mercury is poisonous.** For a model use steel balls, or water with dye, and say that it only shows the idea.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `length` | 360 | 150–1100 mm | Length: from the top of the frame to the middle of the bob |
| `rod_dia` | 5 | 2–16 mm | Rods: diameter of each |
| `bar` | 6 | 3–20 mm | Cross bars: height of each |
| `play` | 0.3 | 0.1–1 mm | Play: where a rod passes through a bar that is not its own |
| `down_growth` | 115 | 5–180 | Growth of the rods that go down: in ten-millionths of their length for each degree: steel 115, invar about 12 |
| `up_growth` | 190 | 100–320 | Growth of the rods that go up: the same: brass 190, aluminium 231, zinc 302 |
| `jar_dia` | 46 | 16–120 mm | Jar: outside diameter |
| `glass` | 1.8 | 0.8–5 mm | Glass: its thickness |

## Reproduction

```sh
y4d-spec check ./compensated-pendulum --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

Dos maneras de que un péndulo mida lo mismo en verano y en invierno. Una barra de acero crece cuando se calienta, y el reloj se atrasa. En el péndulo de parrilla, barras de acero bajan la lenteja mientras barras de latón, que crecen más, la suben: con los largos correctos nada se mueve. En el de mercurio la lenteja es un frasco, y el mercurio sube en él conforme crece la barra. Los largos salen de cuánto crece cada metal.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `outer_down` | Acero: cuelga de la suspensión y carga lo demás |
| `outer_up` | Latón: se apoya en el marco exterior |
| `inner_down` | Acero: cuelga del par exterior |
| `inner_up` | Latón: se apoya en el par interior |
| `centre_rod` | Acero: cuelga del último par y lleva la lenteja |
| `jar` | Para el mercurio, con una línea a la altura que mantiene la hora |
| `jar_stirrup` | Sostiene el frasco debajo de una barra de acero |

El marco: milímetros, dibujado colgando, +y hacia arriba y +z hacia quien mira. Lo alto del marco exterior queda en y = 0, y el centro de la lenteja, o del mercurio, en y = −`length`. Todas las barras quedan en el plano z = 0.

### Cómo van juntas las piezas

**La parrilla.** Pon el marco exterior acostado, con el lado abierto hacia arriba. Cada par entra en el anterior por el frente: las muescas de los travesaños están abiertas de ese lado. Los pies de latón se paran en los asientos bajos, y las cabezas de acero cuelgan de los travesaños. Un perno o una gota de pegamento al frente los detiene.

**Los largos.** Baja por acero, sube por latón, baja, sube, y baja una vez más hasta la lenteja. Si `B` es el largo de latón en el camino y `length` el del péndulo, el acero mide `length + B`. Nada se mueve cuando `(length + B) × acero = B × latón`, así que `B = length × acero ÷ (latón − acero)`. `family.py` lo reparte entre los dos pares de latón.

**El frasco.** Va parado en el estribo, y el estribo cuelga de una barra de acero. Llénalo hasta la línea. La barra y el estribo bajan con el calor, y el centro del mercurio sube a la mitad de la velocidad que su superficie: la línea está donde los dos se cancelan, un poco más de un séptimo del largo del péndulo con barra de acero y frasco de vidrio.

**El mercurio es venenoso.** Para un modelo usa balines de acero, o agua con color, y di que sólo enseña la idea.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `length` | 360 | 150–1100 mm | Largo: de lo alto del marco al centro de la lenteja |
| `rod_dia` | 5 | 2–16 mm | Barras: diámetro de cada una |
| `bar` | 6 | 3–20 mm | Travesaños: altura de cada uno |
| `play` | 0.3 | 0.1–1 mm | Juego: donde una barra pasa por un travesaño que no es suyo |
| `down_growth` | 115 | 5–180 | Crecimiento de las barras que bajan: en diezmillonésimas de su largo por cada grado: acero 115, invar cerca de 12 |
| `up_growth` | 190 | 100–320 | Crecimiento de las barras que suben: lo mismo: latón 190, aluminio 231, zinc 302 |
| `jar_dia` | 46 | 16–120 mm | Frasco: diámetro exterior |
| `glass` | 1.8 | 0.8–5 mm | Vidrio: su espesor |
