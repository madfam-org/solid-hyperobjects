# Mainspring and Barrel

Where a watch keeps its strength: a long steel ribbon coiled inside a drum whose edge is the first wheel of the train. Winding turns the arbor and draws the ribbon tight round it; running down, the ribbon opens against the wall and turns the drum. The ribbon is drawn both ways, wound and run down, with the same length in each, so the turns a barrel gives can be counted.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `barrel` | The drum, toothed at its edge, with the hook that holds the spring's outer end |
| `cover` | The lid that snaps into the drum |
| `core` | The core with its hook, two journals and the winding square |
| `spring_wound` | The ribbon drawn tight round the arbor |
| `spring_down` | The same ribbon, open against the wall |

The frame: millimetres, every part on the arbor's axis and at the height it works at: z = 0 is the outside of the drum's floor, and the cover closes it at `height`. A tooth and both ends of the spring lie on +x.

## How the parts go together

All five parts share one frame, so they go together as they come. The arbor stands in the floor; each end of the ribbon has an eye, the inner one for the core's hook and the outer one for the hook in the drum's wall; the cover closes the drum and carries the other journal.

Wound and run down, the ribbon takes up the same area, half the room between core and wall. That is an old rule, and it is the one that gives the most turns. `family.py` works out how many turns that makes round the core and how many against the wall: the difference is what the barrel can give.

The drum turns with the train while the arbor stands still, held by its ratchet. Winding turns the arbor clockwise, seen from its square, and leaves the drum alone, so the watch goes on while it is wound. The drum follows in the same direction.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `barrel_teeth` | 72 | 48–120 | Teeth: round the edge of the drum |
| `module` | 1.2 | 0.6–3 mm | Module: size of a tooth |
| `leaves` | 12 | 6–16 | Leaves of the next pinion: the teeth are cut for it |
| `face` | 3 | 1.5–10 mm | Tooth width: along the arbor |
| `height` | 14 | 6–40 mm | Height: of the closed drum |
| `wall` | 2 | 1–6 mm | Wall and floor: of the drum, and thickness of the cover |
| `ribbon` | 0.8 | 0.4–2.5 mm | Ribbon thickness: of the spring |
| `air` | 0.4 | 0.2–1.2 mm | Air between turns: so that the drawn turns do not touch |
| `core_dia` | 14 | 6–40 mm | Core: the ribbon winds on it: at least a third of the drum in most watches |
| `journal_dia` | 7 | 3–20 mm | Journals: where the drum turns on the arbor |
| `journal_low` | 3 | 1–80 mm | Below the drum: how far the lower journal stands out |
| `journal_high` | 3 | 1–80 mm | Above the drum: how far the upper journal stands out, before the square |
| `square` | 4.5 | 2–14 mm | Winding square: across its flats |

## Reproduction

```sh
y4d-spec check ./mainspring-barrel --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_springs`).

## En español

Donde un reloj guarda su fuerza: una cinta larga de acero enrollada dentro de un tambor cuyo borde es la primera rueda del rodaje. Al dar cuerda gira el árbol y la cinta se aprieta a su alrededor; al soltarse, la cinta se abre contra la pared y hace girar el tambor. La cinta está dibujada de las dos formas, con cuerda y sin ella, con el mismo largo, para que se puedan contar las vueltas que da un barrilete.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `barrel` | El tambor dentado en su borde, con el gancho que sujeta el extremo exterior del muelle |
| `cover` | La tapa que entra a presión en el tambor |
| `core` | El núcleo con su gancho, dos muñones y el cuadrado de cuerda |
| `spring_wound` | La cinta apretada alrededor del árbol |
| `spring_down` | La misma cinta, abierta contra la pared |

El marco: milímetros, todas las piezas en el eje del árbol y a la altura a la que trabajan: z = 0 es el exterior del fondo del tambor, y la tapa lo cierra en `height`. Sobre +x quedan un diente y los dos extremos del muelle.

### Cómo van juntas las piezas

Las cinco piezas comparten un solo marco, así que van juntas tal como salen. El árbol se apoya en el fondo; cada extremo de la cinta tiene un ojo, el interior para el gancho del núcleo y el exterior para el de la pared del tambor; la tapa cierra el tambor y lleva el otro muñón.

Con cuerda y sin ella, la cinta ocupa la misma área, la mitad del espacio entre el núcleo y la pared. Es una regla antigua, y es la que da más vueltas. `family.py` calcula cuántas vueltas caben alrededor del núcleo y cuántas contra la pared: la diferencia es lo que puede dar el barrilete.

El tambor gira con el rodaje mientras el árbol está quieto, detenido por su trinquete. Al dar cuerda gira el árbol, en el sentido del reloj visto desde el cuadrado, y el tambor no, y por eso el reloj sigue andando mientras se le da cuerda. El tambor lo sigue en el mismo sentido.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `barrel_teeth` | 72 | 48–120 | Dientes: alrededor del tambor |
| `module` | 1.2 | 0.6–3 mm | Módulo: tamaño del diente |
| `leaves` | 12 | 6–16 | Hojas del piñón siguiente: los dientes se cortan para él |
| `face` | 3 | 1.5–10 mm | Ancho de los dientes: a lo largo del árbol |
| `height` | 14 | 6–40 mm | Altura: del tambor cerrado |
| `wall` | 2 | 1–6 mm | Pared y fondo: del tambor, y espesor de la tapa |
| `ribbon` | 0.8 | 0.4–2.5 mm | Espesor de la cinta: del muelle |
| `air` | 0.4 | 0.2–1.2 mm | Aire entre vueltas: para que las vueltas dibujadas no se toquen |
| `core_dia` | 14 | 6–40 mm | Núcleo: la cinta se enrolla en él: al menos un tercio del tambor en casi todos los relojes |
| `journal_dia` | 7 | 3–20 mm | Muñones: donde el tambor gira sobre el árbol |
| `journal_low` | 3 | 1–80 mm | Bajo el tambor: cuánto sale el muñón de abajo |
| `journal_high` | 3 | 1–80 mm | Sobre el tambor: cuánto sale el muñón de arriba, antes del cuadrado |
| `square` | 4.5 | 2–14 mm | Cuadrado de cuerda: entre caras |
