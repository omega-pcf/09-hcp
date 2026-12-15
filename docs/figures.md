# Figure pipeline: the fifteen delivered figures

| Field | Value |
|---|---|
| **document** | `docs/figures.md` |
| **status** | active |
| **version** | 1.0 |
| **date** | 2026-12-14 |
| **scope** | This repository's figures: what ships in `images/`, where it comes from, and what `pnpm run figures` does here. Repository-tied incidents live in `docs/reports/`. |

## What ships

Fifteen figures, all delivered with the round and committed as assets in
`images/`; `main.tex` references all fifteen by bare file name and
`\graphicspath{{images/}}` resolves them. No generator is registered in
`scripts/figures/generators/`, so `pnpm run figures` exits 0 with nothing
to write.

| File | Label | Source in `reproduce_hcp_v1.py` | Tests |
|---|---|---|---|
| `fig_ewald2d.png` | `fig:ewald2d` | `figura105` (desde `sprint105`) | T295 |
| `fig_ewald3d.png` | `fig:ewald3d` | `figura105` (desde `sprint105`) | T295 |
| `fig_superspace.png` | `fig:superspace` | `figura105` (desde `sprint105`) | T296 |
| `fig_smith.png` | `fig:smith` | `figura105` (desde `sprint105`) | T297 |
| `fig_background_art9.pdf` | `fig:background` | `_figura_background_art9` (desde `sprint113`) | T299 |
| `fig_dof.png` | `fig:dof` | `sprint90` | T201, T285–T287 |
| `fig_levels.png` | `fig:levels` | `sprint88` | T276–T280 |
| `fig_reading.png` | `fig:reading` | `sprint90` | T281–T284, T287 |
| `fig_plate1.pdf` | `fig:plate1` | `_laminas` → `construir1` (desde `sprint124`) | T301 |
| `fig_plate2.pdf` | `fig:plate2` | `_laminas` → `construir2` (desde `sprint124`) | T302 |
| `fig_plate3.pdf` | `fig:plate3` | `_laminas` → `construir3` (desde `sprint124`) | T303 |
| `fig_plate4.pdf` | `fig:plate4` | `_laminas` → `construir4` (desde `sprint124`) | T304 |
| `fig_plate5.pdf` | `fig:plate5` | `_laminas` → `construir5` (desde `sprint124`) | T305 |
| `fig_palace.png` | `fig:palace-plate` | `_PALACIO_SRC` + `sprint131` | T310, T311 |
| `fig_diamond.png` | `fig:diamond` | `sprint92` | T288, T289 |

The labels and test ids are the round's own (its manifest `LEEME.md`,
sha256 `cbb0fcbb4a97db087e7486738ce969ed162ca36cb8fddbdb25cfa4e10351c1f9`),
and the figure files themselves were delivered in `figuras_hcp.zip`
(sha256 `40582b4539ce9c5509ce937a727fd79facbfd1f880e6750e47ddf41b294ba68f`).

## Where the figures come from

`reproduce_hcp_v1.py` (the round's script, at the repository root) runs
the 319 checks first and draws each figure only after the tests of what it
draws pass; the fold of `TST-001` moved the computation into
`tests/src/hcp/` and the checks into pytest, and the root script is now
the thin runner over them. Should any figure need regeneration from the
pipeline, its drawing code is still to be registered in
`scripts/figures/generators/`; until then the registry decides what
`pnpm run figures` writes — nothing.
