# Moon Phase

A disc with two moons turns behind a plate with two humps. One moon comes out from behind the left hump, stands full in the middle, and goes behind the right one; then the other begins. The disc has fifty-nine points, twice twenty-nine and a half days, and a finger moves it one point a day.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `moon_disc` | Fifty-nine points, two moons and some stars |
| `moon_cover` | Its window has two humps that hide the moon |
| `moon_jumper` | Holds the disc still between two days |
| `moon_driver` | Turns once a day and moves the disc one point |

The frame: millimetres, +z toward the viewer, twelve o'clock toward +y, every part where it works: the disc's axis at the origin, the disc on z = 0, the finger to the right of it and the jumper below.

## How the parts go together

The four parts share one frame, so they go together as they come. The finger's axis lies on +x, at a distance the part computes so that the finger carries a point past the jumper's crest; the jumper makes the rest of the step.

**What it shows.** A moon goes round from a new moon to the next in 29.53 days. The disc shows one in half a turn, 29.5 days, so it falls behind by a day in about two years and seven months. With 135 points and a finger that comes a little more often, the error is a day in 122 years: that train is not drawn here.

**Which way.** The disc turns clockwise, and the moon is born on the left, as it is seen from Mexico and the rest of the northern half of the world. South of the tropics it is born on the right: there the disc has to turn the other way.

**Reading it.** The crescents are right. Between half and full the dark edge should bulge outward, and the hump still bites inward. Watchmakers have accepted that small untruth for centuries.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `moon_teeth` | 59 | 59–135 | Points: 59 is one day off in under three years; 135 with a 16-leaf train is one off in 122 |
| `disc_dia` | 90 | 50–200 mm | Disc: over its points |
| `moon_dia` | 26 | 10–70 mm | Moon: diameter |
| `stars` | 9 | 0–20 | Stars: between the moons |
| `relief` | 0.8 | 0.3–2 mm | Relief: of moons and stars |
| `thickness` | 2 | 1–6 mm | Thickness: of disc, jumper and cover |
| `bore` | 5 | 1.5–14 mm | Bore: of disc and finger |
| `finger_reach` | 20 | 8–60 mm | Finger: from its axis to its end |
| `blade` | 1.2 | 0.6–3 mm | Blade: thickness of the jumper's spring |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of jumper and cover |

## Reproduction

```sh
y4d-spec check ./moon-phase --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_jumps`).

## En español

Un disco con dos lunas gira detrás de una placa con dos lomos. Una luna sale de atrás del lomo izquierdo, queda llena en medio y se esconde tras el derecho; entonces empieza la otra. El disco tiene cincuenta y nueve puntas, el doble de veintinueve días y medio, y un dedo lo mueve una punta por día.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `moon_disc` | Cincuenta y nueve puntas, dos lunas y algunas estrellas |
| `moon_cover` | Su ventana tiene dos lomos que ocultan la luna |
| `moon_jumper` | Mantiene quieto el disco entre un día y otro |
| `moon_driver` | Da una vuelta por día y mueve el disco una punta |

El marco: milímetros, +z hacia quien mira, las doce hacia +y, cada pieza donde trabaja: el eje del disco en el origen, el disco en z = 0, el dedo a su derecha y el muelle abajo.

### Cómo van juntas las piezas

Las cuatro piezas comparten un marco, así que van juntas tal como salen. El eje del dedo está en +x, a una distancia que la pieza calcula para que el dedo lleve una punta más allá de la cresta del muelle; el muelle hace el resto del paso.

**Qué muestra.** La luna va de una luna nueva a la siguiente en 29.53 días. El disco muestra una en media vuelta, 29.5 días, así que se atrasa un día en unos dos años y siete meses. Con 135 puntas y un dedo que pasa un poco más seguido, el error es de un día en 122 años: ese tren no está dibujado aquí.

**Hacia dónde.** El disco gira en el sentido de las manecillas y la luna nace a la izquierda, como se ve desde México y el resto de la mitad norte del mundo. Al sur de los trópicos nace a la derecha: allá el disco tiene que girar al revés.

**Cómo leerlo.** Los cuernos salen bien. Entre media luna y luna llena el borde oscuro debería curvarse hacia afuera, y el lomo sigue mordiendo hacia adentro. Los relojeros aceptan esa pequeña mentira desde hace siglos.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `moon_teeth` | 59 | 59–135 | Puntas: 59 se atrasa un día en menos de tres años; 135, con un tren de 16, uno en 122 |
| `disc_dia` | 90 | 50–200 mm | Disco: sobre sus puntas |
| `moon_dia` | 26 | 10–70 mm | Luna: diámetro |
| `stars` | 9 | 0–20 | Estrellas: entre las lunas |
| `relief` | 0.8 | 0.3–2 mm | Relieve: de lunas y estrellas |
| `thickness` | 2 | 1–6 mm | Espesor: del disco, el muelle y la tapa |
| `bore` | 5 | 1.5–14 mm | Orificio: del disco y del dedo |
| `finger_reach` | 20 | 8–60 mm | Dedo: de su eje a su punta |
| `blade` | 1.2 | 0.6–3 mm | Hoja: grueso del resorte del muelle |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: del muelle y de la tapa |
