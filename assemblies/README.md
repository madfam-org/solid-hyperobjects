# Type-level assemblies (ASM-1 §2, §7)

Each `assemblies/<slug>/assembly.json` composes commons cartridges, keystone standard
parts and external designs into one placed assembly. Its mates are checked by the
keystone (`y4d-spec assembly check`, documented in hyperobjects-spec's
[`docs/ASSEMBLIES.md`](https://github.com/madfam-org/hyperobjects-spec/blob/main/docs/ASSEMBLIES.md)). CI's `assemblies` job checks every document on every PR with
`--collision`, with cartridges taken from this checkout and standard parts from the
catalog bundled in the pinned keystone. An overlap that is part of the design is declared
in the document's `allowed_overlaps`; any other overlap fails.

| Slug | Kind | What it composes |
| :-- | :-- | :-- |
| [`voron-2-4-class-350-motion-frame`](./voron-2-4-class-350-motion-frame/) | producer | the full Voron 2.4-class 350 motion system, posable (ASM-1 §9): the blind-jointed 350 frame cube, four top corners with GT2 Z idlers, four MGN9 Z rails, four belt-reduction Z drives, the fixed bed and plate, the flying gantry on four Z joints, the MGN12 X rail, X carriage and toolhead proxy; joints `x_carriage`, `gantry_y`, `gantry_z` bound to Klipper's corexy axes; A/B, Z and reduction belts as paths. 235 components, 292 mates, 25 joints, 10 belt paths, 23 poses, collision-clean; its ten printed cartridges carry graph twins |
| [`fretted-neck-assembly`](./fretted-neck-assembly/) | product | the neck of a guitar of classical size: the neck, the fingerboard and the nut, with 19 frets, six strings and six tuning machines from the standard-parts catalogue. 34 components, 33 mates; unmeasured |
| [`fpv-5in-freestyle`](./fpv-5in-freestyle/) | product | a 5-inch X frame (catalog class), four 2207 motors on TPU soft-mount pods, the camera cage (TPU intended) on the side plates with a micro camera in its cradle, stack standoffs, a battery pad, the antenna chain (mount on the rear VTX pattern, SMA jack, antenna) |
| [`classical-guitar`](./classical-guitar/) | product | the strung 650 mm neck with a lined rim, two plates, 14 braces, an inlay, a tie bridge and a separate saddle. 54 components, 53 mates. Unmeasured. |
| [`theremin`](./theremin/) | product | Theremin / Theremín · 3 components · 2 playable targets · unmeasured |
| [`synthesizer`](./synthesizer/) | product | Synthesizer / Sintetizador · 63 components · 37 playable targets · unmeasured |
| [`jaw-harp`](./jaw-harp/) | product | Jaw harp / Birimbao · 2 components · 1 playable targets · unmeasured |
| [`harmonica`](./harmonica/) | product | Harmonica / Armónica · 41 components · 10 playable targets · unmeasured |
| [`accordion`](./accordion/) | product | Accordion / Acordeón · 189 components · 37 playable targets · unmeasured |
| [`reed-organ`](./reed-organ/) | product | Reed organ / Armonio · 249 components · 49 playable targets · unmeasured |
| [`gong`](./gong/) | product | Gong / Gong · 2 components · 2 playable targets · unmeasured |
| [`bell`](./bell/) | product | Handbell / Campana de mano · 3 components · 1 playable targets · unmeasured |
| [`cymbal`](./cymbal/) | product | Hand cymbal / Platillo de choque · 2 components · 1 playable targets · unmeasured |
| [`tambourine`](./tambourine/) | product | Tambourine / Pandereta · 11 components · 1 playable targets · unmeasured |
| [`tabla`](./tabla/) | product | Tabla / Tabla · 9 components · 4 playable targets · unmeasured |
| [`timpani`](./timpani/) | product | Timpani / Timbales sinfónicos · 4 components · 1 playable targets · unmeasured |
| [`drum-kit`](./drum-kit/) | product | Drum kit / Batería · 42 components · 10 playable targets · unmeasured |
| [`ocarina`](./ocarina/) | product | Ocarina / Ocarina · 3 components · 11 playable targets · unmeasured |
| [`pan-flute`](./pan-flute/) | product | Pan flute / Flauta de Pan · 44 components · 22 playable targets · unmeasured |
| [`flute`](./flute/) | product | Transverse flute / Flauta travesera · 33 components · 16 playable targets · unmeasured |
| [`recorder`](./recorder/) | product | Recorder / Flauta dulce · 11 components · 9 playable targets · unmeasured |
| [`oboe`](./oboe/) | product | Oboe / Oboe · 38 components · 18 playable targets · unmeasured |
| [`clarinet`](./clarinet/) | product | Clarinet / Clarinete · 36 components · 20 playable targets · unmeasured |
| [`bassoon`](./bassoon/) | product | Bassoon / Fagot · 48 components · 22 playable targets · unmeasured |
| [`saxophone`](./saxophone/) | product | Tenor saxophone / Saxofón tenor · 49 components · 21 playable targets · unmeasured |
| [`horn`](./horn/) | product | French horn / Corno francés · 28 components · 4 playable targets · unmeasured |
| [`trumpet`](./trumpet/) | product | Trumpet / Trompeta · 21 components · 4 playable targets · unmeasured |
| [`trombone`](./trombone/) | product | Trombone / Trombón · 12 components · 2 playable targets · unmeasured |
| [`euphonium`](./euphonium/) | product | Euphonium / Bombardino · 30 components · 5 playable targets · unmeasured |
| [`tuba`](./tuba/) | product | Tuba / Tuba · 36 components · 5 playable targets · unmeasured |
| [`didgeridoo`](./didgeridoo/) | product | Didgeridoo / Didyeridú · 10 components · 1 playable targets · unmeasured |
| [`bagpipe`](./bagpipe/) | product | Bagpipe / Gaita · 28 components · 9 playable targets · unmeasured |
| [`pipe-organ`](./pipe-organ/) | product | Pipe organ / Órgano de tubos · 100 components · 49 playable targets · unmeasured |
| [`violin`](./violin/) | product | Violin / Violín · 34 components · 4 playable targets · unmeasured |
| [`viola`](./viola/) | product | Viola / Viola · 34 components · 4 playable targets · unmeasured |
| [`cello`](./cello/) | product | Cello / Violonchelo · 34 components · 4 playable targets · unmeasured |
| [`double-bass`](./double-bass/) | product | Double bass / Contrabajo · 34 components · 4 playable targets · unmeasured |
| [`morin-khuur`](./morin-khuur/) | product | Morin khuur / Morin khuur · 14 components · 2 playable targets · unmeasured |
| [`hurdy-gurdy`](./hurdy-gurdy/) | product | Hurdy-gurdy / Zanfona · 50 components · 30 playable targets · unmeasured |
| [`bass-guitar`](./bass-guitar/) | product | Electric bass / Bajo eléctrico · 44 components · 26 playable targets · unmeasured |
| [`electric-guitar`](./electric-guitar/) | product | Electric guitar / Guitarra eléctrica · 50 components · 28 playable targets · unmeasured |
| [`balalaika`](./balalaika/) | product | Prima balalaika / Balalaica prima · 44 components · 26 playable targets · unmeasured |
| [`baglama`](./baglama/) | product | Short-neck bağlama / Bağlama de mástil corto · 56 components · 7 playable targets · unmeasured |
| [`dombra`](./dombra/) | product | Dombra / Dombra · 37 components · 2 playable targets · unmeasured |
| [`oud`](./oud/) | product | Oud / Laúd árabe · 53 components · 11 playable targets · unmeasured |
| [`mandolin`](./mandolin/) | product | Mandolin / Mandolina · 61 components · 27 playable targets · unmeasured |
| [`lute`](./lute/) | product | Six-course lute / Laúd de seis órdenes · 63 components · 11 playable targets · unmeasured |
| [`ukulele`](./ukulele/) | product | Ukulele / Ukelele · 42 components · 22 playable targets · unmeasured |
| [`charango`](./charango/) | product | Charango / Charango · 68 components · 27 playable targets · unmeasured |
| [`harp`](./harp/) | product | Pedal harp / Arpa de pedales · 152 components · 54 playable targets · unmeasured |
| [`lyre`](./lyre/) | product | Seven-string lyre / Lira de siete cuerdas · 25 components · 7 playable targets · unmeasured |
| [`zither`](./zither/) | product | Concert zither / Cítara de concierto · 156 components · 32 playable targets · unmeasured |
| [`qanun`](./qanun/) | product | Qanun / Qanun · 358 components · 169 playable targets · unmeasured |
| [`banjo`](./banjo/) | product | Five-string banjo / Banjo de cinco cuerdas · 48 components · 27 playable targets · unmeasured |
| [`shamisen`](./shamisen/) | product | Shamisen / Shamisen · 20 components · 3 playable targets · unmeasured |
| [`veena`](./veena/) | product | Sarasvati veena / Vina Sarasvati · 61 components · 7 playable targets · unmeasured |
| [`sitar`](./sitar/) | product | Sitar / Sitar · 110 components · 20 playable targets · unmeasured |
| [`marimba`](./marimba/) | product | Marimba / Marimba · 123 components · 61 playable targets · unmeasured |
| [`xylophone`](./xylophone/) | product | Xylophone / Xilófono · 89 components · 44 playable targets · unmeasured |
| [`vibraphone`](./vibraphone/) | product | Vibraphone / Vibráfono · 75 components · 37 playable targets · unmeasured |
| [`glockenspiel`](./glockenspiel/) | product | Glockenspiel / Glockenspiel · 65 components · 32 playable targets · unmeasured |
| [`celesta`](./celesta/) | product | Celesta / Celesta · 227 components · 113 playable targets · unmeasured |
| [`harpsichord`](./harpsichord/) | product | Harpsichord / Clave · 247 components · 61 playable targets · unmeasured |
| [`piano`](./piano/) | product | Piano / Piano · 497 components · 88 playable targets · unmeasured |
| [`cimbalom`](./cimbalom/) | product | Concert cimbalom / Címbalo de concierto · 747 components · 210 playable targets · unmeasured |

Rules for a document here:

- Every mate states its rotation (`rotation_index`, or `angle_deg` for continuous
  symmetry).
- A third-party design appears only as an `external` component. It carries its name,
  licence, URL and the interface facts it needs. Its geometry is never copied.
- An assembly is merged only when its check passes with zero errors.

Each directory must contain an `assembly.json`. A directory without one fails CI.

## Where these documents are consumed

- **Kinematics.** The keystone's reference forward kinematics (`pose()`) and golden pose
  files (`hyperobjects.assembly-poses` 1.0.0) are described in
  [`docs/ASSEMBLIES.md`](https://github.com/madfam-org/hyperobjects-spec/blob/main/docs/ASSEMBLIES.md).
  A viewer poses A from machine-axis values through its `machine` bindings.
- **Shells.** A solid-commons release publishes each assembly as an assembly shell, which
  [asset-shells](https://github.com/madfam-org/asset-shells/blob/main/README.md) re-validates
  with its pinned keystone before storing it and adding its twin-graph edges.
- **Graph twins.** The printed cartridges' graph twins are edited in Yantra4D Studio as forks;
  see [the graph-cartridge guide](https://github.com/madfam-org/yantra4d/blob/main/docs/guides/graph-cartridges.md).
