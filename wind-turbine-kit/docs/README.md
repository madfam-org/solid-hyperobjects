# Wind turbine kit

A classroom micro wind turbine. The motor is a small DC motor run as a generator: a 130-size motor or an RF-300 "solar" motor, both with a 2 mm shaft. The hub presses onto that shaft. Each blade has a round peg that turns in its hub socket, so the pitch is set by hand, and a 1/4 in (6.35 mm) wooden dowel fits the same socket for blades cut from card. The nacelle holds the motor and yaws on a 1/2 in PVC pipe; a tail vane keeps it facing the wind, and the motor's leads run down inside the pipe. For a desk model, print the mast: a tube of the pipe's diameter on a flared foot, with a slot for the leads.

The lesson it is built for: change one variable (pitch, blade count, blade shape), keep the fan or the wind the same, and read the voltage on a multimeter across the motor's leads.

It was made as a storytelling prop for the nauta.quest landing, whose coast has wind turbines on its hills. It is a classroom kit first.

## Parts and modes

| Mode | Part | What it is | Bodies |
| --- | --- | --- | ---: |
| `turbine` | `rotor` | Hub and blades, set at `pitch` | `blades + 1` |
| `turbine` | `nacelle` | Motor pocket, pipe socket, lead channel, tail boom and vane | 1 |
| `turbine` | `mast` | Tube of the pipe's diameter on a flared foot | 1 |
| `hub` | `hub` | The hub alone, standing on its back face | 1 |
| `blade` | `blade` | One blade lying flat, peg along +Y | 1 |

In `turbine` mode all parts share one frame: millimetres, Z up, the origin at the centre of the mast's foot, the yaw axis on Z. The rotor's axis runs along X at the hub's height and the wind comes from −X. Print from the `hub` and `blade` modes; the rotor in `turbine` mode is the assembled view. No two bodies touch: every peg has its clearance, and the nacelle's socket clears the mast.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `rotor_dia` | 200 | 120–240 | Must be under twice the mast plus 30 mm, so the blades clear the table |
| `blades` | 3 | 2–6 | |
| `pitch` | 20 | 0–45 | Degrees between the blade and its plane of rotation |
| `chord_root` | 22 | 12–28 | Narrowed when many wide roots would meet |
| `chord_tip` | 14 | 6–24 | Not wider than the root |
| `motor` | `130` | `130`, `rf300` | 130: Ø20.4 mm can, 15.1 mm across the flats, 25.2 mm long. RF-300: Ø24.4 × 12.4 mm |
| `shaft_d` | 2.0 | 1.5–3.2 | The bore is 0.1 mm under it, a press fit |
| `pipe_od` | 21.3 | 16–34 | 1/2 in PVC (IPS) is 21.3 mm; 3/4 in is 26.7 mm |
| `mast_len` | 180 | 60–240 | The printed mast |
| `tail_len` | 70 | 40–120 | |
| `peg_d` | 6.35 | 5–8 | Takes a 1/4 in dowel |
| `fit` | 0.1 | 0.05–0.4 | Radial clearance of a peg; snug enough that a blade holds its pitch |

The motor sits far enough ahead of the yaw axis that a blade at 45° of pitch clears the pipe socket by 5 mm, whatever the motor, pipe and chord.

## Standards

- **Tower:** 1/2 in schedule 40 PVC pipe (IPS), 21.3 mm outside diameter. The socket is a slip fit with 0.3 mm of radial clearance, so the nacelle can yaw.
- **Motor:** 130-size and RF-300 small DC motors, 2 mm shafts. Measure yours: cans vary between makers.
- **Blades:** 1/4 in (6.35 mm) wooden dowels fit the blade sockets.

## Materials and printing

PLA, PETG or ASA indoors; PETG or ASA outdoors, where PLA creeps in sun and heat. Print each blade flat, the hub on its back face, the nacelle on its side with supports under the socket, and the mast on its foot.

## Animations

| Id | Sweep | Frames |
| --- | --- | ---: |
| `pitch` | `pitch` 0 → 45 | 6 |
| `blade-count` | `blades` 2 → 6 | 5 |

## Reproduction

```sh
y4d-spec check ./wind-turbine-kit --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest wind-turbine-kit/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
