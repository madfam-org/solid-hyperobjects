# Watch strap

What holds a watch on the wrist: the two halves of a strap with their loop, the buckle with its tongue, and the link and pin of a metal bracelet. Both kinds hang on the spring bars of the case.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `strap_long` | With the holes and the tip |
| `strap_short` | Carries the buckle |
| `strap_loop` | Keeps the tip down |
| `tang_buckle` | A frame that turns on its bar |
| `buckle_tongue` | Goes through a hole and rests on the frame |
| `buckle_bar` | Through frame, tongue and strap |
| `bracelet_link` | Each takes the next one's cheeks beside its middle |
| `link_pin` | Joins two links |

The frame: millimetres, +z away from the wrist, each strap half and link with the bar at the case along x through the origin, running toward +y. Buckle, tongue and bar have the buckle's own bar on the x axis, the frame toward +y.

## How the parts go together

**Material.** Print the strap's halves and the loop in a flexible filament, lying flat; buckle, tongue, links and pins in a hard one.

**On the case.** The loops at the ends take the `spring_bar` of `watch-case`, with `strap_width` a little less than the case's own.

**The buckle.** Slide the tongue into the notch of the short half and push the bar through the frame's cheeks, the strap and the tongue. The loop goes on the short half before the buckle does.

**A bracelet.** Link after link goes on, with a pin through each pair. Count ten or eleven a side at the defaults. The links bend one way and the other by about thirty degrees.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `strap_width` | 86 | 28–238 mm | Width: at the case |
| `tail_width` | 72 | 20–220 mm | Width at the buckle: the strap narrows to this |
| `thickness` | 5 | 2–14 mm | Thickness: of the strap |
| `long_half` | 300 | 80–700 mm | Long half: from the bar to the tip |
| `short_half` | 170 | 50–450 mm | Short half: from bar to buckle |
| `holes` | 7 | 3–14 | Holes: in the long half |
| `hole_step` | 18 | 6–50 mm | Between holes: along the strap |
| `bar_dia` | 6 | 2–16 mm | Bars: at the case and in the buckle |
| `frame` | 7 | 2–20 mm | Frame: thickness of the buckle |
| `link_long` | 34 | 10–100 mm | Link: from one pin to the next |
| `link_thick` | 11 | 4–30 mm | Link thickness: at its pins |
| `play` | 0.3 | 0.1–0.8 mm | Play: round bars and between links |

## Reproduction

```sh
y4d-spec check ./watch-strap --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_bars`, `clock_cases`).

## En español

Lo que sujeta un reloj a la muñeca: las dos mitades de una correa con su pasador, la hebilla con su aguja, y el eslabón y el perno de un brazalete de metal. Los dos tipos cuelgan de los pasadores de resorte de la caja.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `strap_long` | Con los orificios y la punta |
| `strap_short` | Lleva la hebilla |
| `strap_loop` | Mantiene la punta abajo |
| `tang_buckle` | Un marco que gira sobre su barra |
| `buckle_tongue` | Pasa por un orificio y descansa en el marco |
| `buckle_bar` | A través del marco, la aguja y la correa |
| `bracelet_link` | Cada uno recibe las mejillas del siguiente a los lados de su centro |
| `link_pin` | Une dos eslabones |

El marco: milímetros, +z alejándose de la muñeca, cada mitad de la correa y cada eslabón con el pasador de la caja a lo largo de x por el origen, y hacia +y. La hebilla, la aguja y la barra tienen la barra de la hebilla en el eje x, con el marco hacia +y.

### Cómo van juntas las piezas

**Material.** Imprime las mitades de la correa y el pasador en filamento flexible, acostados; la hebilla, la aguja, los eslabones y los pernos en uno duro.

**En la caja.** Los extremos reciben el `spring_bar` de `watch-case`, con un `strap_width` un poco menor que el de la caja.

**La hebilla.** Mete la aguja en la muesca de la mitad corta y pasa la barra por las mejillas del marco, la correa y la aguja. El pasador de tela o piel entra en la mitad corta antes que la hebilla.

**Un brazalete.** Va eslabón tras eslabón, con un perno en cada par. Con los valores iniciales son diez u once por lado. Los eslabones se doblan hacia un lado y hacia el otro unos treinta grados.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `strap_width` | 86 | 28–238 mm | Ancho: en la caja |
| `tail_width` | 72 | 20–220 mm | Ancho en la hebilla: la correa se angosta hasta aquí |
| `thickness` | 5 | 2–14 mm | Espesor: de la correa |
| `long_half` | 300 | 80–700 mm | Mitad larga: del pasador a la punta |
| `short_half` | 170 | 50–450 mm | Mitad corta: del pasador a la hebilla |
| `holes` | 7 | 3–14 | Orificios: en la mitad larga |
| `hole_step` | 18 | 6–50 mm | Entre orificios: a lo largo de la correa |
| `bar_dia` | 6 | 2–16 mm | Barras: en la caja y en la hebilla |
| `frame` | 7 | 2–20 mm | Marco: grosor de la hebilla |
| `link_long` | 34 | 10–100 mm | Eslabón: de un perno al siguiente |
| `link_thick` | 11 | 4–30 mm | Espesor del eslabón: en sus pernos |
| `play` | 0.3 | 0.1–0.8 mm | Juego: alrededor de las barras y entre eslabones |
