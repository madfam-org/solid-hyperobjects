# solid-hyperobjects: status as of 2026-12-31

A dated snapshot for someone resuming from a fresh clone. **The
[open-PR list](https://github.com/madfam-org/solid-hyperobjects/pulls) is
authoritative**; when this file and GitHub disagree, GitHub wins. Operator
runbooks are kept privately. This repository deploys nothing itself: yantra4d
mounts it as its `projects/` submodule and picks up `main` through a commons
pin bump on its side.

## Where it stands

- `main` is `b7525340`, with 878 cartridges, 154 of them in the `music` domain, and 65
  assemblies; `SPEC_PIN` is the keystone at `e303c166`.
- yantra4d mounts this repository at `da1730be`. The designs in [#477](https://github.com/madfam-org/solid-hyperobjects/pull/477) to [#511](https://github.com/madfam-org/solid-hyperobjects/pull/511) are not on the
  platform until that pin moves.
- **Assembly A**, the Voron 2.4-class 350 motion system, is a posable kinematic
  twin: 235 components, 292/292 mates, 25 joints, 10 belt paths, 23/23 poses.
  Its ten printed cartridges carry graph twins.
  See [Assemblies and graph twins](../README.md#assemblies-and-graph-twins).
- **Assembly B** is a 5-inch FPV freestyle frame.
- **Assembly C** is the neck of a guitar of classical size, strung: 34 components,
  33/33 mates. Its three cartridges are the first in the `music` domain; `fingerboard`
  and `fretted-neck` are the first with an `instrument` block. Nothing in it has been
  built or measured.

## Landed recently

| PR | What it did |
|---|---|
| [#477](https://github.com/madfam-org/solid-hyperobjects/pull/477) to [#511](https://github.com/madfam-org/solid-hyperobjects/pull/511) | 34 small workshop and household cartridges, and a third mode, `flanged`, for `koozie-adapter`. One design per PR. Rendered and checked; no physical specimen has been measured |
| [#446](https://github.com/madfam-org/solid-hyperobjects/pull/446) to [#476](https://github.com/madfam-org/solid-hyperobjects/pull/476) | The instrument parts and assemblies of 2026-12-30 ([#468](https://github.com/madfam-org/solid-hyperobjects/pull/468) bounds the assembly checks) |
| [#445](https://github.com/madfam-org/solid-hyperobjects/pull/445) | `SPEC_PIN` to `e303c166`, for the instrument assembly and analysis tools |

## Kept off main

Three branches hold work from the same source. None of them is to be merged.

| Branch | Why |
|---|---|
| `not-admitted/four-hole-plinth` | The same family as `mounting-panel`. That cartridge would need a thickness up to 24 mm and device holes up to 22 mm |
| `not-admitted/inset-end-spigot` | The same family as `tube-end-plug`. That cartridge would need a flange up to 90 mm, an insert up to 100 mm, and a plain solid insert with rounded corners |
| `archive/snapshot-previews-1231` | Preview images of 36 designs. The catalog reads previews from yantra4d, not from here |

## Open PRs

None of them deploys. The [list on GitHub](https://github.com/madfam-org/solid-hyperobjects/pulls) has them all.

| PR | Purpose | State |
|---|---|---|
| [#367](https://github.com/madfam-org/solid-hyperobjects/pull/367) to [#390](https://github.com/madfam-org/solid-hyperobjects/pull/390) | Clock and watch cartridges, and the shared modules they use | Drafts |
| [#404](https://github.com/madfam-org/solid-hyperobjects/pull/404), [#405](https://github.com/madfam-org/solid-hyperobjects/pull/405), [#406](https://github.com/madfam-org/solid-hyperobjects/pull/406) | `going-train`, `drum-shell`, `string-bridge` | [#404](https://github.com/madfam-org/solid-hyperobjects/pull/404) is open, the others are drafts |
| [#413](https://github.com/madfam-org/solid-hyperobjects/pull/413), [#420](https://github.com/madfam-org/solid-hyperobjects/pull/420) | Two repairs to earlier cartridges | Drafts |
| [#410](https://github.com/madfam-org/solid-hyperobjects/pull/410) | A `SPEC_PIN` bump to `99c799fe`, opened before `main` moved to `e303c166` | Open |
| [#399](https://github.com/madfam-org/solid-hyperobjects/pull/399) | One line of this page, for the merge of [#259](https://github.com/madfam-org/solid-hyperobjects/pull/259); this snapshot already covers it | Open |
| [#253](https://github.com/madfam-org/solid-hyperobjects/pull/253), [#82](https://github.com/madfam-org/solid-hyperobjects/pull/82) | `candybar-handheld`; `flange-plate` with bolt spacing derived from the count | Drafts |

## Next steps

1. **Extend `mounting-panel` and `tube-end-plug`** with the ranges in *Kept off main*.
2. **Previews in yantra4d** for the new cartridges. Their manifests already name
   `/projects/<slug>.webp`, and that file does not exist there yet.
3. **Instrument accessories to `music`**: `capo`, `drum-hardware`, `instrument-hook`,
   `pick-holder`, `string-winder`, `reed-cap`, `pedal-mount` and `anklet-bell-shell` still
   declare other domains.
4. **Carried over from 2026-10-05, not rechecked for this snapshot:** the default drift in
   `gears`, `rubiks` and `microscope-slide-holder`, and whether CI here publishes A's
   compiled kinematic model for the platform to serve.

Known limits that each need their own PR are listed in
[`assemblies/README.md`](../assemblies/README.md) and the cartridge READMEs.

## Cross-repo contracts

The README's [Related repositories and contracts](../README.md#related-repositories-and-contracts)
table links the specific document on the other side of each contract: ASM-1 and
kinematics in hyperobjects-spec `docs/ASSEMBLIES.md`, playable parts and twin packs in
its `docs/INSTRUMENT_PARTS.md` and `docs/TWIN_PACKS.md`, graph format 1.x, the
Studio graph editor and render storage in yantra4d, the shell store in
asset-shells, and machine telemetry in pravara-mes.
