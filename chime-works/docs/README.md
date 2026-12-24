# Chime Works

How a clock plays a tune. A barrel with teeth in four rows lifts four hammers in the order of the Westminster quarters, and each hammer falls on a rod cut to its note. A wheel with four notches tells the barrel when to stop. Beside it, a music box: a drum with pins that pluck a comb whose teeth are cut to a scale.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `chime_barrel` | Four rows of teeth, five phrases in a turn |
| `chime_hammer` | One for each row; all four are alike |
| `chime_rods` | Four rods, each as long as its note asks |
| `quarter_wheel` | Notches after one, three, six and ten phrases |
| `music_drum` | Pins that play a scale up and down |
| `music_comb` | One tooth for each note |

The frame: millimetres, the barrel's axis along z at the origin, its first row at z = 0 and the others behind it toward +z. Hammers at rest, their heads a hair away from the rods to the right. The quarter wheel shares the barrel's axis. The music box stands lower, its comb to the right of its drum.

## How the parts go together

**The tune.** The Westminster quarters, first rung in Cambridge at the end of the eighteenth century, use four notes and five phrases of four notes each. One turn of the barrel plays the five phrases; in an hour it turns twice. The first quarter takes one phrase, the half hour two, the third quarter three and the full hour four: ten in all.

**The barrel turns clockwise.** Each tooth has a slope that presses the hammer's tail down and a steep end that lets it go. The head swings back against its spring and strikes. Put one hammer on the post for each row, `rows` apart, with a stop that holds the head just off the rod.

**The rods** are held at one end. A rod's note falls with the square of its length, so the lengths here follow the square root of the notes. Their exact pitch depends on the metal; file the free end to raise it.

**The quarter wheel** turns once while the barrel turns twice. The `count_lever` of `striking-works` feels for its notches.

**The music box** plays a scale up and down once in a turn. The same rule of lengths cuts the comb.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `barrel_dia` | 44 | 30–120 mm | Barrel: its diameter; hammers follow it |
| `rows` | 10 | 6–30 mm | Between rows: from one hammer to the next |
| `longest` | 180 | 90–600 mm | Longest rod: the other three are cut to their notes |
| `rod_dia` | 4 | 2–10 mm | Rods: diameter |
| `notes` | 14 | 8–22 | Notes: teeth of the comb |
| `drum_dia` | 18 | 10–50 mm | Drum: its diameter |
| `tooth_wide` | 2 | 1–5 mm | Comb teeth: width |
| `low_tooth` | 28 | 16–80 mm | Lowest tooth: its length; the others follow the scale |
| `thickness` | 3 | 2–10 mm | Thickness: of hammers and wheels |
| `post_dia` | 4 | 2–10 mm | Posts: what the parts turn on |
| `play` | 0.2 | 0.1–0.5 mm | Play: of the posts |

## Reproduction

```sh
y4d-spec check ./chime-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Cómo toca un reloj una melodía. Un cilindro con dientes en cuatro hileras levanta cuatro martillos en el orden de los cuartos de Westminster, y cada martillo cae sobre una varilla cortada a su nota. Una rueda con cuatro muescas le dice al cilindro cuándo parar. Aparte, una caja de música: un tambor con pernos que pulsan un peine cuyos dientes están cortados a una escala.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `chime_barrel` | Cuatro hileras de dientes, cinco frases por vuelta |
| `chime_hammer` | Uno por hilera; los cuatro son iguales |
| `chime_rods` | Cuatro varillas, cada una del largo que pide su nota |
| `quarter_wheel` | Muescas después de una, tres, seis y diez frases |
| `music_drum` | Pernos que tocan una escala de subida y bajada |
| `music_comb` | Un diente por nota |

El marco: milímetros, el eje del cilindro a lo largo de z en el origen, su primera hilera en z = 0 y las demás hacia +z. Los martillos en reposo, con la cabeza a un pelo de las varillas de la derecha. La rueda de los cuartos comparte el eje del cilindro. La caja de música queda más abajo, con el peine a la derecha del tambor.

### Cómo van juntas las piezas

**La melodía.** Los cuartos de Westminster, tocados por primera vez en Cambridge a fines del siglo dieciocho, usan cuatro notas y cinco frases de cuatro notas cada una. Una vuelta del cilindro toca las cinco frases; en una hora gira dos veces. El primer cuarto lleva una frase, la media dos, el tercer cuarto tres y la hora completa cuatro: diez en total.

**El cilindro gira en el sentido del reloj.** Cada diente tiene una rampa que baja la cola del martillo y un final recto que la suelta. La cabeza regresa por su resorte y golpea. Se pone un martillo en el poste por cada hilera, a `rows` de distancia, con un tope que detiene la cabeza justo antes de la varilla.

**Las varillas** van sujetas por un extremo. La nota de una varilla baja con el cuadrado de su largo, así que los largos siguen la raíz cuadrada de las notas. El tono exacto depende del metal; para subirlo se lima el extremo libre.

**La rueda de los cuartos** da una vuelta mientras el cilindro da dos. La `count_lever` de `striking-works` busca sus muescas.

**La caja de música** toca una escala de subida y bajada en cada vuelta. La misma regla de los largos corta el peine.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `barrel_dia` | 44 | 30–120 mm | Cilindro: su diámetro; los martillos lo siguen |
| `rows` | 10 | 6–30 mm | Entre hileras: de un martillo al siguiente |
| `longest` | 180 | 90–600 mm | Varilla más larga: las otras tres se cortan a sus notas |
| `rod_dia` | 4 | 2–10 mm | Varillas: diámetro |
| `notes` | 14 | 8–22 | Notas: dientes del peine |
| `drum_dia` | 18 | 10–50 mm | Tambor: su diámetro |
| `tooth_wide` | 2 | 1–5 mm | Dientes del peine: ancho |
| `low_tooth` | 28 | 16–80 mm | Diente más grave: su largo; los demás siguen la escala |
| `thickness` | 3 | 2–10 mm | Espesor: de martillos y ruedas |
| `post_dia` | 4 | 2–10 mm | Postes: donde giran las piezas |
| `play` | 0.2 | 0.1–0.5 mm | Juego: de los postes |
