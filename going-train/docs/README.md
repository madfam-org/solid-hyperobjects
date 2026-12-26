# Going Train

The wheels between a clock's barrel and its hands, as one set that meshes from end to end. The barrel turns the centre wheel once an hour, the centre wheel turns the third, and the third turns the seconds pinion once a minute. Each wheel is one piece with the pinion of its own arbor, and the counts of the teeth follow from the leaves, so the hour always holds sixty minutes. At the defaults of the three cartridges it takes the barrel of `mainspring-barrel` and carries `motion-work` and its hands.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `centre_wheel` | Turned by the barrel, once an hour. Its arbor carries the cannon pinion and the minute hand |
| `third_wheel` | Between the centre and the seconds: eight turns an hour |
| `seconds_pinion` | Once a minute, with a seat for the escape wheel |

The frame: millimetres, +z toward the viewer, every part on its own axis, all at the heights they work at: z = 0 is the lower face of the barrel. In both wheels a tooth stands on +x, and in all three pinions a leaf.

## How the parts go together

**Turns.** The third pinion has `third_leaves` and the centre wheel eight times as many teeth: eight turns for one. The seconds pinion has `seconds_leaves` and the third wheel seven and a half times as many teeth. Eight times seven and a half is sixty, whatever the leaves. The barrel turns once for every `barrel_teeth / centre_leaves` hours: six at the defaults.

**Distances.** From arbor to arbor, `module * (teeth + leaves) / 2`, with the barrel's own module for the first: 50.4 mm from the barrel to the centre, 46.8 mm from the centre to the third and 44.2 mm from the third to the seconds at the defaults. The three need not stand in a line. Turned about the third arbor, the seconds arbor can stand at any distance from the centre between the difference and the sum of the last two; it must clear the centre wheel.

**Heights.** The leaves of the centre pinion run the whole height of the barrel, and the centre wheel passes over it, `air` above. The third wheel stands over the centre wheel, and the escape wheel over the third, each `air` above the one before. The centre wheel stops short of the barrel's own arbor. That arbor, `journal_dia` in `mainspring-barrel`, must be thinner than twice what is left between the centre wheel's tips and the barrel's axis: 13 mm at the defaults, where it is 7.

**Which wheel turns which.** Seen from +z the centre wheel and the seconds turn clockwise, and the barrel and the third wheel the other way. The wheel pushes the pinion, and the escapement at the far end sets the pace: with nothing to hold it, the spring would run down at once.

**With the others.**

- `mainspring-barrel`: `barrel_teeth`, `barrel_module`, `centre_leaves` and `barrel_height` are its `barrel_teeth`, `module`, `leaves` and `height`.
- `motion-work`: its cannon pinion grips the same rod as the centre wheel, `arbor_dia` thick, in front of the plate.
- `escape-wheel`: at its defaults it sits on the seat of the seconds pinion and clears the third arbor. With thirty teeth and a pendulum of one second a swing, it turns once a minute. A wheel for this seat must be smaller across than twice the last distance less `third_bore`.
- `watch-hands`: `seconds_bore` is its own, so that a small seconds hand goes on the same rod.

The rods, the plates and the escapement are not part of this cartridge.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `barrel_teeth` | 72 | 48–120 | Barrel teeth: as `barrel_teeth` in `mainspring-barrel` |
| `barrel_module` | 1.2 | 0.6–3 mm | Barrel module: size of those teeth, as `module` in `mainspring-barrel` |
| `centre_leaves` | 12 | 6–16 | Centre pinion leaves: as `leaves` in `mainspring-barrel` |
| `barrel_height` | 14 | 6–40 mm | Barrel height: as `height` in `mainspring-barrel`: the centre wheel passes over it |
| `module` | 1.3 | 0.6–3 mm | Module: size of the teeth after the barrel's |
| `third_leaves` | 8 | 6–12 | Third pinion leaves: the centre wheel has eight times as many teeth |
| `seconds_leaves` | 8 | 6–12 | Seconds pinion leaves: the third wheel has seven and a half times as many teeth |
| `thickness` | 3 | 1–8 mm | Wheel thickness: of both wheels |
| `rim_width` | 3 | 1–12 mm | Rim width: the ring inside the teeth |
| `spokes` | 5 | 3–8 | Spokes: of both wheels |
| `spoke_width` | 3.5 | 1–12 mm | Spoke width: narrower at a thin hub |
| `air` | 1 | 0.4–4 mm | Air between wheels: from the face of one to the face of the next |
| `arbor_dia` | 4 | 1–12 mm | Centre arbor: as `arbor_dia` in `motion-work` |
| `third_bore` | 3 | 1–10 mm | Third arbor: its wheel is fixed on it |
| `seconds_bore` | 1.6 | 0.4–8 mm | Seconds arbor: as `seconds_bore` in `watch-hands`: it carries the seconds hand |
| `escape_bore` | 3 | 1–12 mm | Seat of the escape wheel: as `bore` in `escape-wheel` |
| `escape_thickness` | 3 | 1–8 mm | Height of that seat: as `thickness` in `escape-wheel` |

## Reproduction

```sh
y4d-spec check ./going-train --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

The whole train, from the barrel to the hour wheel, is turned together by `tools/train/verify_train.py`, on every pull request. It cuts the parts of `mainspring-barrel`, this cartridge and `motion-work` at every height where they change, moves each pair through a whole tooth and measures that nothing overlaps, that the teeth touch, and that no wheel meets another's arbor. It does the same for sets of parameters drawn at random from those the manifests accept. It is a check of shape, not of friction or of timekeeping.

## En español

Las ruedas que van del barrilete de un reloj a sus manecillas, como un solo juego que engrana de principio a fin. El barrilete mueve la rueda de centro, una vuelta por hora; ésta mueve la tercera; y la tercera mueve el piñón de segundos, una vuelta por minuto. Cada rueda es una sola pieza con el piñón de su propio eje, y el número de dientes sale del número de hojas, así que la hora siempre tiene sesenta minutos. Con los valores iniciales de los tres cartuchos recibe el barrilete de `mainspring-barrel` y lleva `motion-work` con sus manecillas.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `centre_wheel` | La mueve el barrilete, una vuelta por hora. Su eje lleva el piñón de cañón y el minutero |
| `third_wheel` | Entre el centro y los segundos: ocho vueltas por hora |
| `seconds_pinion` | Una vuelta por minuto, con un asiento para la rueda de escape |

El marco: milímetros, +z hacia quien mira, cada pieza en su propio eje y todas a la altura a la que trabajan: z = 0 es la cara inferior del barrilete. En las dos ruedas hay un diente sobre +x, y en los tres piñones una hoja.

### Cómo van juntas las piezas

**Vueltas.** El piñón de la tercera tiene `third_leaves` hojas y la rueda de centro ocho veces más dientes: ocho vueltas por una. El piñón de segundos tiene `seconds_leaves` y la rueda tercera siete veces y media más dientes. Ocho por siete y medio son sesenta, con cualquier número de hojas. El barrilete da una vuelta cada `barrel_teeth / centre_leaves` horas: seis con los valores iniciales.

**Distancias.** De eje a eje, `module * (dientes + hojas) / 2`, con el módulo propio del barrilete en la primera: 50.4 mm del barrilete al centro, 46.8 mm del centro a la tercera y 44.2 mm de la tercera a los segundos con los valores iniciales. No tienen que estar en línea recta. Girando alrededor del eje de la tercera, el eje de los segundos puede quedar a cualquier distancia del centro entre la diferencia y la suma de las dos últimas; tiene que librar la rueda de centro.

**Alturas.** Las hojas del piñón de centro cubren toda la altura del barrilete, y la rueda de centro pasa por encima, a `air`. La rueda tercera queda sobre la de centro y la de escape sobre la tercera, cada una a `air` de la anterior. La rueda de centro no llega al eje del barrilete. Ese eje, `journal_dia` en `mainspring-barrel`, debe ser más delgado que el doble de lo que queda entre las puntas de la rueda de centro y el eje del barrilete: 13 mm con los valores iniciales, donde mide 7.

**Cuál mueve a cuál.** Vistas desde +z, la rueda de centro y los segundos giran como las manecillas del reloj, y el barrilete y la tercera al revés. La rueda empuja al piñón, y el escape, en el otro extremo, marca el paso: sin nada que lo detenga, el muelle se soltaría de golpe.

**Con los demás.**

- `mainspring-barrel`: `barrel_teeth`, `barrel_module`, `centre_leaves` y `barrel_height` son sus `barrel_teeth`, `module`, `leaves` y `height`.
- `motion-work`: su piñón de cañón aprieta la misma varilla que la rueda de centro, de `arbor_dia` de grueso, delante de la platina.
- `escape-wheel`: con sus valores iniciales entra en el asiento del piñón de segundos y libra el eje de la tercera. Con treinta dientes y un péndulo de un segundo por oscilación, da una vuelta por minuto. Una rueda para este asiento debe medir menos que el doble de la última distancia menos `third_bore`.
- `watch-hands`: `seconds_bore` es el suyo, para que un segundero pequeño entre en la misma varilla.

Las varillas, las platinas y el escape no son parte de este cartucho.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `barrel_teeth` | 72 | 48–120 | Dientes del barrilete: como `barrel_teeth` en `mainspring-barrel` |
| `barrel_module` | 1.2 | 0.6–3 mm | Módulo del barrilete: tamaño de esos dientes, como `module` en `mainspring-barrel` |
| `centre_leaves` | 12 | 6–16 | Hojas del piñón de centro: como `leaves` en `mainspring-barrel` |
| `barrel_height` | 14 | 6–40 mm | Altura del barrilete: como `height` en `mainspring-barrel`: la rueda de centro pasa por encima |
| `module` | 1.3 | 0.6–3 mm | Módulo: tamaño de los dientes que siguen al barrilete |
| `third_leaves` | 8 | 6–12 | Hojas del piñón de tercera: la rueda de centro tiene ocho veces más dientes |
| `seconds_leaves` | 8 | 6–12 | Hojas del piñón de segundos: la rueda tercera tiene siete veces y media más dientes |
| `thickness` | 3 | 1–8 mm | Espesor de las ruedas: de las dos ruedas |
| `rim_width` | 3 | 1–12 mm | Ancho del aro: el anillo por dentro de los dientes |
| `spokes` | 5 | 3–8 | Rayos: de las dos ruedas |
| `spoke_width` | 3.5 | 1–12 mm | Ancho de los rayos: menor si el cubo es delgado |
| `air` | 1 | 0.4–4 mm | Aire entre ruedas: de la cara de una a la cara de la siguiente |
| `arbor_dia` | 4 | 1–12 mm | Eje central: como `arbor_dia` en `motion-work` |
| `third_bore` | 3 | 1–10 mm | Eje de la tercera: lleva fija su rueda |
| `seconds_bore` | 1.6 | 0.4–8 mm | Eje de los segundos: como `seconds_bore` en `watch-hands`: lleva el segundero |
| `escape_bore` | 3 | 1–12 mm | Asiento de la rueda de escape: como `bore` en `escape-wheel` |
| `escape_thickness` | 3 | 1–8 mm | Altura de ese asiento: como `thickness` en `escape-wheel` |
