# Nixie Tube

A glass tube with ten figures of wire, one behind the other, in a little neon gas. The figure that is given a current glows orange along its own shape, and the rest stay dark. This is a model to take apart and look at: its parts are the glass, the figures, the grid in front of them and the base with its pins.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `tube_figure` | One number with its lead |
| `tube_grid` | Stands in front and behind; the current comes from it |
| `tube_base` | A slot for every lead, and the pins |
| `tube_glass` | Closed at the top, with the tip where the air was drawn out |

The frame: millimetres, the tube upright: +z up, the viewer on the -y side, the top of the base on z = 0. The base, the glass and the grid stand where they work; the figure stands in the place that belongs to it.

## How the parts go together

Print the ten figures by changing the number: each one comes in its own place, so they stack as they are. Push each lead into its slot, then the two legs of the grid, then lower the glass over the base.

**Why the order is odd.** From front to back the figures stand 1, 0, 2, 9, 3, 4, 8, 5, 7, 6. Two that look alike never stand next to each other, so that a dark one hides as little as possible of the one that glows.

**It does not light.** A real tube needs about 170 volts and must be sealed with neon inside. This one shows how the parts are placed. For a glow, put a strip of orange light behind a figure of clear plastic.

**The grid** is the other end of the lamp. In a working tube the glow sits only on the figure, since that is the side the current flows to.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `figure` | 5 | 0–9 | Figure: which one to make |
| `figure_size` | 30 | 10–90 mm | Size: height of the letters' size |
| `wire` | 1 | 0.6–3 mm | Thickness: of figures and grid |
| `between` | 1.2 | 0.6–4 mm | Space: between two figures |
| `tube_dia` | 44 | 20–140 mm | Diameter: of the glass, outside |
| `wall` | 1.2 | 0.8–4 mm | Wall: of the glass |
| `base_height` | 8 | 3–30 mm | Base: height |
| `pin_dia` | 1.6 | 0.8–4 mm | Pins: diameter |
| `pin_length` | 7 | 2–30 mm | Pin length: below the base |

## Reproduction

```sh
y4d-spec check ./nixie-tube --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_marks`).

## En español

Un tubo de vidrio con diez números de alambre, uno detrás de otro, en un poco de gas neón. El número que recibe corriente brilla en naranja a lo largo de su propia forma, y los demás quedan apagados. Es un modelo para desarmar y mirar: sus piezas son el vidrio, los números, la rejilla de enfrente y la base con sus patas.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `tube_figure` | Un número con su alambre |
| `tube_grid` | Va adelante y atrás; de ella sale la corriente |
| `tube_base` | Una ranura para cada alambre, y las patas |
| `tube_glass` | Cerrado arriba, con la punta por donde se sacó el aire |

El marco: milímetros, el tubo de pie: +z hacia arriba, quien mira del lado de -y, la cara de arriba de la base en z = 0. La base, el vidrio y la rejilla están donde trabajan; el número está en el lugar que le toca.

### Cómo van juntas las piezas

Imprime los diez números cambiando la cifra: cada uno sale en su propio lugar, así que se acomodan tal como salen. Mete cada alambre en su ranura, luego las dos patas de la rejilla, y baja el vidrio sobre la base.

**Por qué el orden es raro.** De adelante hacia atrás los números van 1, 0, 2, 9, 3, 4, 8, 5, 7, 6. Dos que se parecen nunca quedan juntos, para que uno apagado tape lo menos posible del que brilla.

**No enciende.** Un tubo de verdad necesita unos 170 volts y va sellado con neón adentro. Este enseña cómo van puestas las piezas. Para que brille, pon una tira de luz naranja detrás de un número de plástico transparente.

**La rejilla** es el otro extremo de la lámpara. En un tubo que funciona el brillo se pega sólo al número, porque es el lado hacia donde fluye la corriente.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `figure` | 5 | 0–9 | Número: cuál hacer |
| `figure_size` | 30 | 10–90 mm | Tamaño: tamaño de la letra |
| `wire` | 1 | 0.6–3 mm | Grueso: de los números y la rejilla |
| `between` | 1.2 | 0.6–4 mm | Espacio: entre dos números |
| `tube_dia` | 44 | 20–140 mm | Diámetro: del vidrio, por fuera |
| `wall` | 1.2 | 0.8–4 mm | Pared: del vidrio |
| `base_height` | 8 | 3–30 mm | Base: altura |
| `pin_dia` | 1.6 | 0.8–4 mm | Patas: diámetro |
| `pin_length` | 7 | 2–30 mm | Largo de las patas: debajo de la base |
