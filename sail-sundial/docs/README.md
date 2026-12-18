# Sail sundial

An equatorial (equinoctial) sundial whose dial is a square sail on its mast. The mast is the gnomon: it points at the celestial pole, so it leans north at an angle equal to your latitude. The sail stands square to the mast, in the plane of the equator, so the shadow turns 15° an hour and the hour lines are evenly spaced. They are cut into both faces, 06:00 to 18:00 with half hours. The north face is lit from the spring to the autumn equinox and the south face through the winter. Each latitude is one member of the family: the stand is printed for your place.

It was made as a storytelling prop for the nauta.quest landing, where a craft crosses space under a square solar sail, «con instrumentos y con alguien al mando». It is an instrument first.

## Parts

| Part | What it is | Bodies |
| --- | --- | ---: |
| `stand` | Base with a north arrow, a pedestal, and the mast's socket at the latitude | 1 |
| `sail` | The square dial, its hour lines on both faces, a hole for the mast | 1 |
| `mast` | The gnomon rod; or use a rod or dowel of `mast_d` | 1 |

One frame for all three: millimetres, Z up, +Y is true north, and the origin is the centre of the stand's foot, under the mast's pivot. The pivot is half the sail plus 20 mm above the foot, so the sail clears the base even at the equator. The sail's centre is 30 mm up the mast from the pivot. The mast passes both the socket and the sail with clearance, so no two parts touch.

## Parameters

| Parameter | Default | Range | Notes |
| --- | ---: | ---: | --- |
| `latitude` | 20 | 0–66 | North or south |
| `sail` | 100 | 60–160 | Side of the square dial |
| `sail_t` | 4 | 3–6 | Lines are cut 0.6 mm into each face |
| `half_hours` | on | | Shorter lines at the half hours |
| `mast_d` | 5 | 3–8 | |
| `fit` | 0.15 | 0.05–0.4 | Radial clearance on the mast at the socket and the sail |

## Setting it up

Stand it level with the arrow pointing to true north, not magnetic north (in the southern hemisphere, point the arrow to true south). Slide the sail onto the mast until about 16 mm of mast shows between the socket and the sail, and fix it with a drop of glue once it sits square. The noon line runs down the sail towards the north. A sundial reads local solar time: to get clock time, add the equation of time, your offset from the time zone's meridian, and summer time where it applies. Around the equinoxes the sun grazes the sail and the shadow is faint.

## Materials

ASA resists UV best and PETG well; PLA warps on a hot sill. A light, matte colour shows the shadow most clearly. Print the sail flat and the stand on its base; the mast prints lying down, or use a rod.

## Animation

| Id | Sweep | Frames |
| --- | --- | ---: |
| `latitude` | `latitude` 0 → 60 | 7 |

## Reproduction

```sh
y4d-spec check ./sail-sundial --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest sail-sundial/tests -q
```

CadQuery is the only kernel supplied, so there is no second kernel to compare.
