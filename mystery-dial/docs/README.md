# Mystery Dial

Hands that seem to float in the air. Each hand is fixed to a sheet of glass, and the glass turns with it. The glass sits in a toothed ring, the ring turns inside a frame, and a pinion hidden in the frame's foot drives it. Two frames, one behind the other, carry an hour and a minute hand.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `mystery_rim` | Teeth outside, a seat for the glass inside |
| `mystery_glass` | A clear disc with a stud for one hand |
| `mystery_pinion` | In the foot of the frame |
| `mystery_frame` | The ring turns in it; its foot hides the pinion |
| `mystery_cover` | Closes the frame in front |

The frame: millimetres, +z toward the viewer, the dial's middle at the origin and the foot toward -y, every part where it works. The ring lies on z = 0; the frame's back wall is below it and the cover in front of it.

## How the parts go together

The five parts share one frame, so they go together as they come: the glass into the ring, the ring and the pinion into the frame, the cover over them.

**Two hands need two of everything**, one set behind the other with their arbors in line. The minute ring needs one turn an hour and the hour ring one in twelve, so the two pinions turn at different speeds: motion work inside the clock's base gives them that.

**The glass** may be cut from clear sheet instead of printed. Glue it into its seat, and press or glue the stud in its middle. Clean both faces before closing: every speck shows.

**It runs in its own frame.** The ring's teeth do not touch the wall: they clear it by the play. The narrow lips at the back and in front keep the ring from leaning, and they are all that covers its edge.

The hands family gives the hand. Choose one with a bore that fits the stud.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 120 | 40–240 | Teeth: of the ring |
| `module` | 1 | 0.4–3 mm | Module: size of the teeth |
| `pinion_teeth` | 12 | 8–24 | Pinion: teeth |
| `ring_wide` | 5 | 2–20 mm | Ring width: from the root of the teeth inward |
| `thickness` | 3 | 1.5–8 mm | Thickness: of ring and pinion |
| `glass_thick` | 1.5 | 0.8–4 mm | Glass: thickness of the clear disc |
| `stud_dia` | 4 | 1.5–12 mm | Hand stud: on which the hand is pressed |
| `stud_height` | 4 | 1–12 mm | Stud height: over the ring |
| `wall` | 2.5 | 1.5–8 mm | Walls: of frame and cover |
| `play` | 0.4 | 0.15–1 mm | Play: round the ring |
| `bore` | 4 | 1.5–12 mm | Pinion arbor: through the foot |
| `screw_dia` | 2.5 | 1.5–6 mm | Screws: of the cover |

## Reproduction

```sh
y4d-spec check ./mystery-dial --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Manecillas que parecen flotar en el aire. Cada manecilla está fija a una hoja de vidrio, y el vidrio gira con ella. El vidrio va dentro de un aro dentado, el aro gira dentro de un marco y un piñón escondido en el pie del marco lo mueve. Dos marcos, uno tras otro, llevan la manecilla de las horas y la de los minutos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `mystery_rim` | Dientes por fuera, un asiento para el vidrio por dentro |
| `mystery_glass` | Un disco transparente con un perno para una manecilla |
| `mystery_pinion` | En el pie del marco |
| `mystery_frame` | El aro gira dentro; su pie esconde el piñón |
| `mystery_cover` | Cierra el marco por enfrente |

El marco: milímetros, +z hacia quien mira, el centro de la carátula en el origen y el pie hacia -y, cada pieza donde trabaja. El aro descansa en z = 0; la pared de atrás del marco queda debajo y la tapa enfrente.

### Cómo van juntas las piezas

Las cinco piezas comparten un marco, así que van juntas tal como salen: el vidrio en el aro, el aro y el piñón en el marco, la tapa encima.

**Dos manecillas necesitan dos de todo**, un juego detrás del otro con sus ejes en línea. El aro de los minutos da una vuelta por hora y el de las horas una en doce, así que los dos piñones giran a distinta velocidad: la minutería, dentro de la base del reloj, se las da.

**El vidrio** se puede cortar de lámina transparente en vez de imprimirlo. Pégalo en su asiento y mete o pega el perno en su centro. Limpia las dos caras antes de cerrar: se nota cada mota.

**Gira en su propio marco.** Los dientes del aro no tocan la pared: la libran por el juego. Los labios angostos de atrás y de enfrente evitan que el aro se ladee, y son lo único que cubre su orilla.

La manecilla sale de la familia de manecillas. Elige una con orificio que ajuste en el perno.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 120 | 40–240 | Dientes: del aro |
| `module` | 1 | 0.4–3 mm | Módulo: tamaño de los dientes |
| `pinion_teeth` | 12 | 8–24 | Piñón: dientes |
| `ring_wide` | 5 | 2–20 mm | Ancho del aro: de la raíz de los dientes hacia adentro |
| `thickness` | 3 | 1.5–8 mm | Espesor: del aro y el piñón |
| `glass_thick` | 1.5 | 0.8–4 mm | Vidrio: espesor del disco transparente |
| `stud_dia` | 4 | 1.5–12 mm | Perno de la manecilla: donde se mete la manecilla |
| `stud_height` | 4 | 1–12 mm | Altura del perno: sobre el aro |
| `wall` | 2.5 | 1.5–8 mm | Paredes: del marco y la tapa |
| `play` | 0.4 | 0.15–1 mm | Juego: alrededor del aro |
| `bore` | 4 | 1.5–12 mm | Eje del piñón: a través del pie |
| `screw_dia` | 2.5 | 1.5–6 mm | Tornillos: de la tapa |
