# Pan flute · Flauta de Pan

A curved alto nai with one tuned air column per scale degree.

G4 through G7 on the G major scale. Each pipe has a different cut length, inside diameter, wall thickness and wax height. The first estimate takes one quarter wavelength at 343.2 m/s and subtracts 0.61 bore radii for the open end. Lip coverage, breath, humidity and temperature can alter the pitch. This study leaves out the outer band and adhesive.

[Assembly](assembly.json) · 44 components · 43 mates · CERN-OHL-W-2.0

## En español

Nai alto en arco con una columna de aire afinada por grado de la escala.

Sol4 a sol7 en la escala de sol mayor. Cada tubo varía en longitud, diámetro, espesor y altura de cera. Se toma un cuarto de longitud de onda a 343.2 m/s y se restan 0.61 radios por el extremo abierto. Los labios, el soplo, la humedad y la temperatura alteran la afinación. Se omiten la banda exterior y el adhesivo.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 22 | [pan-pipe](../../pan-pipe/docs/README.md) | Make · Fabricar |
| 22 | [pan-stop](../../pan-stop/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Panpipes of a different register · Flauta de Pan de otro registro](https://www.metmuseum.org/art/collection/search/501326) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Lalatone, sounding pitches on an alto nai · Alturas reales del nai alto](https://lalatone.com/en/romanian-pan-flute-tuner/)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/pan-flute/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/pan-flute/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/pan-flute-model"
```
