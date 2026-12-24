# Remontoire

A small store of force between the mainspring and the escapement, filled again many times an hour so that the escapement always gets the same push. A three-cornered cam on the escape wheel's arbor rocks a fork. The fork's two stones let a stop wheel go one step at a time, and with each step the train winds a small spring by the same little amount.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `rounded_cam` | The same width in every direction |
| `stop_fork` | Two jaws round the cam, two stones at the stop wheel |
| `stop_wheel` | The train drives it; the fork holds it |
| `spring_wheel` | Turns loose on the escape arbor and holds the outer end of the small spring |

The frame: millimetres, +z toward the viewer, every part where it works: the escape arbor with the cam at the origin, the fork's pivot to the left of it, the stop wheel farther to the left. All lie on z = 0, and the spring wheel stands on the escape arbor, over the cam.

## How the parts go together

The parts share one frame and go together as they come, with the upper stone holding a tooth.

**How it goes.** The mainspring pushes the stop wheel all the time, and one of the two stones holds it. The escape wheel turns, driven only by the small spring. Its cam rocks the fork: three times out and three times back in each turn. At each swing one stone lets a tooth go and the other catches the next one half a step later. In that instant the train turns the spring wheel by as much as the escape wheel has moved, and the small spring is as tight as before.

**The gearing.** The train between stop wheel and spring wheel must turn the spring wheel once for every three teeth of the stop wheel: with twelve teeth, the spring wheel turns four times for one turn of the stop wheel.

**The stones do not push.** Their faces are arcs about the fork's pivot, so a tooth that leans on one neither lifts nor turns the fork, whatever the force of the mainspring. That is why the escape wheel does not feel it, apart from the friction.

**The spring** is a small spiral from the balance and spring family: its inner end on the escape arbor, its outer end in the post of the spring wheel. Wind it half a turn or more before the first start.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `cam_wide` | 24 | 8–70 mm | Cam: its width, the same all round |
| `cam_play` | 0.2 | 0.05–0.6 mm | Play: between cam and jaws, on each side |
| `fork_arm` | 42 | 16–140 mm | Cam arm: from the fork's pivot to the cam's axis |
| `stone_arm` | 40 | 16–140 mm | Stone arm: from the fork's pivot to the stones |
| `stop_teeth` | 12 | 8–24 | Teeth: each one is let go by one swing out and back |
| `stop_dia` | 50 | 16–140 mm | Wheel: over its teeth |
| `stone_wide` | 2.4 | 0.8–8 mm | Stones: width of the two stones |
| `spring_dia` | 46 | 16–120 mm | Spring wheel: diameter |
| `thickness` | 2.5 | 1–6 mm | Thickness: of every flat part |
| `bore` | 4 | 1–12 mm | Bores: of every part |

## Reproduction

```sh
y4d-spec check ./remontoire --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

Un pequeño almacén de fuerza entre el muelle real y el escape, que se vuelve a llenar muchas veces por hora para que el escape reciba siempre el mismo empuje. Una leva de tres esquinas en el eje de la rueda de escape mece una horquilla. Las dos paletas de la horquilla dejan pasar una rueda de paro un paso a la vez, y con cada paso el rodaje le da la misma poca cuerda a un resorte chico.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `rounded_cam` | El mismo ancho en todas direcciones |
| `stop_fork` | Dos quijadas alrededor de la leva, dos paletas en la rueda de paro |
| `stop_wheel` | El rodaje la empuja; la horquilla la detiene |
| `spring_wheel` | Gira libre en el eje de escape y sujeta la punta de afuera del resorte chico |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja: el eje de escape con la leva en el origen, el pivote de la horquilla a su izquierda, la rueda de paro más a la izquierda. Todas descansan en z = 0, y la rueda del resorte va en el eje de escape, encima de la leva.

### Cómo van juntas las piezas

Las piezas comparten un marco y van juntas tal como salen, con la paleta de arriba deteniendo un diente.

**Cómo camina.** El muelle real empuja la rueda de paro todo el tiempo, y una de las dos paletas la detiene. La rueda de escape gira movida sólo por el resorte chico. Su leva mece la horquilla: tres idas y tres vueltas en cada giro. En cada movimiento una paleta suelta un diente y la otra atrapa el siguiente medio paso después. En ese instante el rodaje gira la rueda del resorte lo mismo que avanzó la rueda de escape, y el resorte chico queda tan tenso como antes.

**El engranaje.** El rodaje entre la rueda de paro y la del resorte debe girar la del resorte una vez por cada tres dientes de la rueda de paro: con doce dientes, la rueda del resorte da cuatro vueltas por una de la rueda de paro.

**Las paletas no empujan.** Sus caras son arcos alrededor del pivote de la horquilla, así que un diente recargado en una ni levanta ni gira la horquilla, por fuerte que sea el muelle real. Por eso la rueda de escape no lo siente, salvo por la fricción.

**El resorte** es una espiral chica de la familia del volante y espiral: la punta de adentro en el eje de escape, la de afuera en el poste de la rueda del resorte. Dale media vuelta o más de cuerda antes de arrancar por primera vez.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `cam_wide` | 24 | 8–70 mm | Leva: su ancho, igual por todos lados |
| `cam_play` | 0.2 | 0.05–0.6 mm | Juego: entre leva y quijadas, de cada lado |
| `fork_arm` | 42 | 16–140 mm | Brazo de la leva: del pivote de la horquilla al eje de la leva |
| `stone_arm` | 40 | 16–140 mm | Brazo de las paletas: del pivote de la horquilla a las paletas |
| `stop_teeth` | 12 | 8–24 | Dientes: cada uno pasa con una ida y vuelta de la horquilla |
| `stop_dia` | 50 | 16–140 mm | Rueda: sobre sus dientes |
| `stone_wide` | 2.4 | 0.8–8 mm | Paletas: ancho de las dos paletas |
| `spring_dia` | 46 | 16–120 mm | Rueda del resorte: diámetro |
| `thickness` | 2.5 | 1–6 mm | Espesor: de cada pieza plana |
| `bore` | 4 | 1–12 mm | Orificios: de todas las piezas |
