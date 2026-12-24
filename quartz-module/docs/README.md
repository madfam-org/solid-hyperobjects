# Quartz Watch Electronics

What sits between the battery and the motor or the screen. A board with a bed for the crystal, the chip that halves the crystal's 32,768 beats fifteen times until one is left each second, and the parts that let a watch charge itself or set itself: a dial made of solar cells, a cell that stores the charge, a rod that hears the long-wave time signal, a square antenna that hears the satellites, and the small computer of a connected watch.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `circuit_board` | With a bed for the crystal, a place for the chip and tracks between them |
| `clock_chip` | It counts the crystal down to one beat a second and drives the motor or the screen |
| `radio_antenna` | A ferrite rod with its winding, for the time signal |
| `sky_antenna` | A ceramic tile with a metal square on top |
| `solar_dial` | Cells side by side under a see-through dial |
| `storage_cell` | It keeps the charge for months in the dark |
| `watch_computer` | The module of a connected watch, with its shield, its aerial and the light that reads the pulse |

The frame: millimetres, every part flat on z = 0 and centred, with its face up. The board's flat edge looks toward −y, and the crystal's bed lies along it.

## How the parts go together

**The plain quartz watch.** Board, chip and crystal, a button battery, and a stepping motor or a segment display. The crystal and its can come from the tuning fork family, the motor from the stepping motor family.

**Counting down.** The crystal rings 32,768 times a second. That is two multiplied by itself fifteen times, so fifteen halvings, one after another, leave exactly one beat a second.

**Solar.** Light through the dial charges the storage cell, which takes the place of the battery. **Radio.** The rod lies near the edge, away from the metal case, and listens at night, when long waves travel far. **Satellite.** The tile lies under the dial with a clear view of the sky; from four satellites a watch learns the hour and also where it is. **By phone.** The small computer asks the phone what time it is.

**Rotor that makes electricity.** Turn the magnet of the stepping motor with a rotor and a gear train, and its coil gives current instead of taking it: the same three parts, read backwards.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `board_dia` | 70 | 36–180 mm | Board: its diameter |
| `board` | 1.6 | 0.8–4 mm | Thickness: of the board |
| `chip_side` | 14 | 6–40 mm | Chip: side of its body |
| `leads` | 16 | 8–32 | Leads: half on each side |
| `can_dia` | 8 | 3–24 mm | Crystal can: its bed lies along the edge of the board |
| `rod_dia` | 7 | 3–20 mm | Ferrite rod: diameter |
| `rod_long` | 46 | 20–160 mm | Rod length: from end to end |
| `patch_side` | 22 | 10–60 mm | Satellite antenna: side of the tile |
| `solar_dia` | 96 | 40–240 mm | Solar dial: its diameter |
| `cells` | 6 | 1–12 | Solar cells: in series, so that their small voltages add up |
| `cell_dia` | 24 | 10–70 mm | Storage cell: its diameter |

## Reproduction

```sh
y4d-spec check ./quartz-module --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

Lo que está entre la pila y el motor o la pantalla. Una placa con una cama para el cristal, el chip que parte a la mitad quince veces los 32,768 latidos del cristal hasta que queda uno por segundo, y las piezas con las que un reloj se carga o se ajusta solo: una carátula de celdas solares, una celda que guarda la carga, una barra que oye la señal horaria de onda larga, una antena cuadrada que oye a los satélites, y la pequeña computadora de un reloj conectado.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `circuit_board` | Con una cama para el cristal, un lugar para el chip y pistas entre ellos |
| `clock_chip` | Cuenta el cristal hasta un latido por segundo y mueve el motor o la pantalla |
| `radio_antenna` | Una barra de ferrita con su bobinado, para la señal horaria |
| `sky_antenna` | Una loseta cerámica con un cuadro de metal encima |
| `solar_dial` | Celdas una junto a otra debajo de una carátula traslúcida |
| `storage_cell` | Guarda la carga por meses en la oscuridad |
| `watch_computer` | El módulo de un reloj conectado, con su blindaje, su antena y la luz que lee el pulso |

El marco: milímetros, cada pieza acostada en z = 0 y centrada, con la cara hacia arriba. El borde recto de la placa mira hacia −y, y la cama del cristal va a lo largo de él.

### Cómo van juntas las piezas

**El reloj de cuarzo sencillo.** Placa, chip y cristal, una pila de botón, y un motor paso a paso o una pantalla de segmentos. El cristal y su cápsula vienen de la familia del diapasón, y el motor de la familia del motor paso a paso.

**La cuenta.** El cristal suena 32,768 veces por segundo. Eso es dos multiplicado por sí mismo quince veces, así que quince mitades, una tras otra, dejan exactamente un latido por segundo.

**Solar.** La luz que pasa por la carátula carga la celda, que toma el lugar de la pila. **De radio.** La barra va cerca del borde, lejos de la caja de metal, y escucha de noche, cuando las ondas largas llegan lejos. **De satélite.** La loseta va debajo de la carátula con el cielo a la vista; con cuatro satélites un reloj sabe la hora y también dónde está. **Por teléfono.** La computadora pequeña le pregunta la hora al teléfono.

**Rotor que hace electricidad.** Haz girar el imán del motor paso a paso con un rotor y un rodaje, y su bobina da corriente en lugar de tomarla: las mismas tres piezas, leídas al revés.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `board_dia` | 70 | 36–180 mm | Placa: su diámetro |
| `board` | 1.6 | 0.8–4 mm | Espesor: de la placa |
| `chip_side` | 14 | 6–40 mm | Chip: lado de su cuerpo |
| `leads` | 16 | 8–32 | Patas: la mitad de cada lado |
| `can_dia` | 8 | 3–24 mm | Cápsula del cristal: su cama va a lo largo del borde de la placa |
| `rod_dia` | 7 | 3–20 mm | Barra de ferrita: diámetro |
| `rod_long` | 46 | 20–160 mm | Largo de la barra: de punta a punta |
| `patch_side` | 22 | 10–60 mm | Antena de satélite: lado de la loseta |
| `solar_dia` | 96 | 40–240 mm | Carátula solar: su diámetro |
| `cells` | 6 | 1–12 | Celdas solares: en serie, para que se sumen sus voltajes pequeños |
| `cell_dia` | 24 | 10–70 mm | Celda de carga: su diámetro |
