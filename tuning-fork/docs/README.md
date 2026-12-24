# Tuning Fork

The part that beats in place of a pendulum in two kinds of watch. In a quartz watch it is a fork of crystal in a small sealed can, which hums 32,768 times a second when a current pushes it. In the electric watches of the nineteen sixties it was a steel fork that hummed 360 times a second and pushed a wheel of very fine teeth with a tiny finger, one tooth at each beat.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `crystal` | A fork cut from quartz, with metal traces on its tines |
| `can` | The sealed tube around the crystal, opened on one side |
| `header` | Closes the can and carries the two leads |
| `steel_fork` | With a magnet cup at the end of each tine |
| `drive_coil` | Stands still inside a cup and pushes it |
| `index_wheel` | Fine leaning teeth, one passed at each beat |
| `index_finger` | A thin spring with a jewel at its tip |

The frame: millimetres, two groups. Crystal, can and header share one frame: the foot of the tines at the origin, the tines along +y, the middle of the crystal on z = 0. The steel fork, its coil, the wheel and the finger share another: the middle of the bend at the origin, the tines along +y, the middle of the fork on z = 0. The wheel stands by the right tine, the finger lies on it.

## How the parts go together

**Quartz.** Squeeze quartz and it gives a voltage; give it a voltage and it bends. The metal traces put opposite voltages on the two sides of each tine, so the tines swing apart and together and the foot stays still. The crystal is glued to the header by its foot, and the can, with no air in it, closes over both. A chip from `quartz-module` keeps it humming and counts.

**Steel.** Each cup holds a magnet with a gap around it, and a fixed coil stands in the gap. A pulse pushes the two tines out together. One tine carries the index finger; its jewel pushes one tooth of the index wheel, and slides back over the next while a second, fixed finger keeps the wheel from following. Turn the drawing of the finger over for that second one, and set it half a tooth away.

The finger must move more than half a tooth and less than one and a half. Anywhere between, exactly one tooth passes.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `tine_length` | 60 | 20–160 mm | Tines: longer tines hum lower |
| `tine_width` | 7 | 2–24 mm | Tine width: in the plane of the fork |
| `slot` | 5 | 1.5–16 mm | Slot: between the tines |
| `crystal_thickness` | 4 | 1–10 mm | Thickness: of the crystal |
| `can_wall` | 1 | 0.6–4 mm | Can: wall thickness |
| `lead_dia` | 1.6 | 0.8–5 mm | Leads: thickness |
| `fork_length` | 90 | 40–200 mm | Fork: from the bend to the cups |
| `fork_gap` | 44 | 20–120 mm | Between tines: from middle to middle |
| `fork_strip` | 6 | 2–16 mm | Tines: their thickness, across the fork |
| `cup_dia` | 22 | 10–60 mm | Magnet cups: outside diameter |
| `index_teeth` | 60 | 24–160 | Teeth: the real wheels had 300 |
| `index_dia` | 36 | 14–90 mm | Diameter: over the teeth |
| `index_bore` | 3 | 1–10 mm | Bore: hole for its arbor |
| `finger` | 1 | 0.5–3 mm | Finger: thickness of the spring |

## Reproduction

```sh
y4d-spec check ./tuning-fork --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

La pieza que late en lugar del péndulo en dos clases de reloj de pulso. En uno de cuarzo es una horquilla de cristal en un bote sellado, que vibra 32 768 veces por segundo cuando la empuja una corriente. En los relojes eléctricos de los años sesenta era una horquilla de acero que zumbaba 360 veces por segundo y empujaba con un dedo diminuto una rueda de dientes finísimos, un diente en cada vibración.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `crystal` | Una horquilla cortada en cuarzo, con trazos de metal en sus brazos |
| `can` | El tubo sellado que rodea el cristal, abierto por un lado |
| `header` | Cierra el bote y lleva las dos patas |
| `steel_fork` | Con una copa imantada en la punta de cada brazo |
| `drive_coil` | Está quieta dentro de una copa y la empuja |
| `index_wheel` | Dientes finos e inclinados; pasa uno en cada vibración |
| `index_finger` | Un resorte delgado con un rubí en la punta |

El marco: milímetros, en dos grupos. Cristal, bote y base comparten un marco: el pie de los brazos en el origen, los brazos a lo largo de +y, el centro del cristal en z = 0. La horquilla de acero, su bobina, la rueda y el dedo comparten otro: el centro de la curva en el origen, los brazos a lo largo de +y, el centro de la horquilla en z = 0. La rueda está junto al brazo derecho y el dedo descansa en ella.

### Cómo van juntas las piezas

**Cuarzo.** Si aprietas cuarzo, da un voltaje; si le das un voltaje, se dobla. Los trazos de metal ponen voltajes opuestos en los dos lados de cada brazo, así que los brazos se abren y se cierran y el pie se queda quieto. El cristal va pegado a la base por el pie, y el bote, sin aire adentro, cierra sobre los dos. Un circuito de `quartz-module` lo mantiene vibrando y cuenta.

**Acero.** Cada copa lleva un imán con un hueco alrededor, y en el hueco hay una bobina fija. Un pulso empuja los dos brazos hacia afuera a la vez. Un brazo lleva el dedo de trinquete; su rubí empuja un diente de la rueda y regresa resbalando sobre el siguiente, mientras un segundo dedo, fijo, evita que la rueda lo siga. Voltea el dibujo del dedo para ese segundo, y ponlo a medio diente de distancia.

El dedo debe moverse más de medio diente y menos de uno y medio. En cualquier punto intermedio pasa exactamente un diente.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `tine_length` | 60 | 20–160 mm | Brazos: más largos, vibran más grave |
| `tine_width` | 7 | 2–24 mm | Ancho de los brazos: en el plano de la horquilla |
| `slot` | 5 | 1.5–16 mm | Ranura: entre los brazos |
| `crystal_thickness` | 4 | 1–10 mm | Espesor: del cristal |
| `can_wall` | 1 | 0.6–4 mm | Bote: espesor de la pared |
| `lead_dia` | 1.6 | 0.8–5 mm | Patas: grueso |
| `fork_length` | 90 | 40–200 mm | Horquilla: de la curva a las copas |
| `fork_gap` | 44 | 20–120 mm | Entre brazos: de centro a centro |
| `fork_strip` | 6 | 2–16 mm | Brazos: su espesor, a lo ancho de la horquilla |
| `cup_dia` | 22 | 10–60 mm | Copas imantadas: diámetro exterior |
| `index_teeth` | 60 | 24–160 | Dientes: las ruedas reales tenían 300 |
| `index_dia` | 36 | 14–90 mm | Diámetro: sobre los dientes |
| `index_bore` | 3 | 1–10 mm | Barreno: orificio para su eje |
| `finger` | 1 | 0.5–3 mm | Dedo: espesor del resorte |
