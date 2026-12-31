# solid-hyperobjects: status as of 2026-12-19

A dated snapshot for someone resuming from a fresh clone. **The
[open-PR list](https://github.com/madfam-org/solid-hyperobjects/pulls) is
authoritative**; when this file and GitHub disagree, GitHub wins. Operator
runbooks are kept privately. This repository deploys nothing itself: yantra4d
mounts it as its `projects/` submodule and picks up `main` through a commons
pin bump on its side.

## Where it stands

- `main` is `38ecea17`, with 625 cartridges; `SPEC_PIN` is the keystone at `3d7e5ca6`
  (hyperobjects-spec 0.25.0). The soft and sheet commons and Pliego pin the same commit.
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
| [#274](https://github.com/madfam-org/solid-hyperobjects/pull/274), [#275](https://github.com/madfam-org/solid-hyperobjects/pull/275), [#276](https://github.com/madfam-org/solid-hyperobjects/pull/276) | `string-nut`, `fingerboard` and `fretted-neck`, for guitar, bass and ukulele |
| [#278](https://github.com/madfam-org/solid-hyperobjects/pull/278) | `SPEC_PIN` to hyperobjects-spec 0.25.0, after a full sweep with findings identical to the old pin |
| [#277](https://github.com/madfam-org/solid-hyperobjects/pull/277) | Assembly C; its three cartridges move to `music` and take their size keys |

## Open PRs

None of them deploys.

| PR | Purpose | State |
|---|---|---|
| [#259](https://github.com/madfam-org/solid-hyperobjects/pull/259) | `mini-workstation`: a parametric desktop diorama | Merged 2026-12-25, after this snapshot |
| [#253](https://github.com/madfam-org/solid-hyperobjects/pull/253) | `candybar-handheld`: a handheld with every control a named part | Draft |
| [#82](https://github.com/madfam-org/solid-hyperobjects/pull/82) | `flange-plate`: bolt spacing derived from the count | Older draft |

## Next steps

1. **yantra4d's commons bump** past #277 needs the `music` domain in the platform's own
   manifest schema first ([yantra4d#358](https://github.com/madfam-org/yantra4d/pull/358)).
2. **Instrument accessories to `music`**: `capo`, `drum-hardware`, `instrument-hook`,
   `pick-holder`, `string-winder`, `reed-cap`, `pedal-mount` and `anklet-bell-shell` still
   declare other domains.
3. **Carried over from 2026-10-05, not rechecked for this snapshot:** the default drift in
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
