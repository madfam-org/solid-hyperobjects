# Caesium Beam Tube

An open model of what counts the seconds in an atomic clock. An oven lets out a thin beam of caesium atoms; a magnet keeps only those in one state; a microwave guide shaped like a U meets the beam twice; a second magnet sorts the atoms again, and a hot wire counts the ones that changed. When the microwaves beat 9,192,631,770 times a second the count is at its highest, and that is what a second is.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `tube_shell` | Half of the empty tube, open toward the viewer |
| `caesium_oven` | It warms the caesium and lets out the beam |
| `state_magnet` | Two are used, one on each side of the guide |
| `wave_guide` | The beam goes through both of its legs |
| `beam_detector` | The hot wire and the cup behind it |

The frame: millimetres. The beam runs along +x through the origin, which is the middle of the guide, and the tube is open toward +z. Oven, guide and detector are drawn where they work; the magnet is drawn in the place of the first one, before the guide.

## How the parts go together

**The order.** Every part has a foot with the curve of the tube and lies in its bed: oven, magnet, guide, magnet, detector. The second magnet is the first one moved along the beam. `family.py` gives the places.

**What to look for.** The magnet's poles are a ridge and a hollow, so the field is stronger on one side and bends the atoms. The guide is one U: the same wave meets the beam at both legs, and the atoms compare the two meetings. The longer the way between them, the more exactly they must agree.

**What it is not.** A model at no fixed scale. It holds no vacuum, no caesium and no field, and tells no time. The number of beats is the definition of the second.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `beam_dia` | 3 | 1–12 mm | Beam: the holes it goes through |
| `drift` | 90 | 40–400 mm | Between the two meetings: the longer it is, the finer the clock |
| `magnet_long` | 28 | 12–120 mm | Magnet length: along the beam |
| `magnet_gap` | 4 | 2–14 mm | Magnet gap: between the round pole and the hollow one |
| `guide_wide` | 10 | 5–40 mm | Guide: inside of the microwave guide |
| `tube_dia` | 60 | 36–240 mm | Tube: inside diameter |
| `wall` | 2.5 | 1.2–8 mm | Wall: of tube and guide |
| `play` | 0.3 | 0.1–1 mm | Play: between a part and its bed |

## Reproduction

```sh
y4d-spec check ./caesium-beam-tube --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

Un modelo abierto de lo que cuenta los segundos en un reloj atómico. Un horno suelta un haz delgado de átomos de cesio; un imán deja sólo los que están en un estado; una guía de microondas en forma de U encuentra el haz dos veces; un segundo imán vuelve a separar los átomos, y un alambre caliente cuenta los que cambiaron. Cuando las microondas laten 9,192,631,770 veces por segundo la cuenta es la más alta, y eso es lo que dura un segundo.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `tube_shell` | La mitad del tubo vacío, abierta hacia quien mira |
| `caesium_oven` | Calienta el cesio y suelta el haz |
| `state_magnet` | Se usan dos, uno a cada lado de la guía |
| `wave_guide` | El haz atraviesa sus dos brazos |
| `beam_detector` | El alambre caliente y la copa detrás de él |

El marco: milímetros. El haz corre a lo largo de +x y pasa por el origen, que es el centro de la guía, y el tubo está abierto hacia +z. El horno, la guía y el detector están dibujados donde trabajan; el imán, en el lugar del primero, antes de la guía.

### Cómo van juntas las piezas

**El orden.** Cada pieza tiene un pie con la curva del tubo y descansa en su cama: horno, imán, guía, imán, detector. El segundo imán es el primero recorrido a lo largo del haz. `family.py` da los lugares.

**Qué mirar.** Los polos del imán son una cresta y un hueco, así que el campo es más fuerte de un lado y desvía los átomos. La guía es una sola U: la misma onda encuentra el haz en los dos brazos, y los átomos comparan los dos encuentros. Mientras más largo el camino entre ellos, con más exactitud deben coincidir.

**Lo que no es.** Un modelo sin escala fija. No guarda vacío, ni cesio, ni campo, y no da la hora. El número de latidos es la definición del segundo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `beam_dia` | 3 | 1–12 mm | Haz: los orificios por los que pasa |
| `drift` | 90 | 40–400 mm | Entre los dos encuentros: mientras más largo, más fino el reloj |
| `magnet_long` | 28 | 12–120 mm | Largo del imán: a lo largo del haz |
| `magnet_gap` | 4 | 2–14 mm | Entrehierro: entre el polo redondo y el hueco |
| `guide_wide` | 10 | 5–40 mm | Guía: interior de la guía de microondas |
| `tube_dia` | 60 | 36–240 mm | Tubo: diámetro interior |
| `wall` | 2.5 | 1.2–8 mm | Pared: del tubo y de la guía |
| `play` | 0.3 | 0.1–1 mm | Juego: entre una pieza y su cama |
