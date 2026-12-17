# Figure pipeline: the thirty adopted figures

| Field | Value |
|---|---|
| **document** | `docs/figures.md` |
| **status** | active |
| **version** | 1.1 |
| **date** | 2026-12-17 |
| **scope** | This repository's figures: what ships in `images/`, where it comes from, and what `pnpm run figures` does here. Repository-tied incidents live in `docs/reports/`. |

## What ships

Thirty figures, all delivered with round 261217-hcp and adopted from
`figuras/` into `images/`; `main.tex` references all thirty by bare file
name and `\graphicspath{{images/}}` resolves them. The fifteen the v1
round shipped were dropped together with their references — none
survived: nine came back renamed as framed `_marco` variants
(`fig_levels` as `fig_levels_torus_marco`, `fig_plate1` as
`fig_plate1_h_marco`, `fig_plate4` as `fig_plate4_marco`), and
`fig_background_art9.pdf` plus `fig_plate2/3/5.pdf` were dropped
entirely. No generator is registered in `scripts/figures/generators/`,
so `pnpm run figures` exits 0 with nothing to write.

| File | Label | Source in `reproduce_hcp_v1.py` | Tests the caption cites |
|---|---|---|---|
| `cadena_cerrada.png` | `fig:d-throat` | `_fig_poliedros` | — |
| `capa_varillas.png` | `fig:d-layer` | `_fig_capa` | — |
| `ciclotomia_poligonos.png` | `fig:d-cyclo` | `_fig_poliedros` | — |
| `cubo_dodecaedro_icosaedro.png` | `fig:d-solids` | `_fig_poliedros` | — |
| `demostracion_mapa.png` | `fig:d-map` | `_fig_mapa` | — |
| `diamante_celeste.png` | `fig:celestial-diamonds` | `_fig_diamante_celeste` | T332 |
| `esfera_fase_fibonacci_K.png` | `fig:d-phase` | `_fig_fase` | — |
| `farish_tres.png` | `fig:d-iso` | `_fig_farish_tres` | — |
| `fig_diamond_marco.png` | `fig:diamond` | `sprint92` (enmarcada por `sprint149`) | T288, T289 |
| `fig_dof_marco.png` | `fig:dof` | `sprint90 (figura90a)` (enmarcada por `sprint149`) | T285, T286, T287 |
| `fig_ewald2d_marco.png` | `fig:ewald2d` | `figura105` (enmarcada por `sprint149`) | T295 |
| `fig_ewald3d_marco.png` | `fig:ewald3d` | `figura105` (enmarcada por `sprint149`) | T295 |
| `fig_levels_torus_marco.png` | `fig:levels` | `figura88` (enmarcada por `sprint149`) | T276, T277, T278, T279, T280 |
| `fig_palace_marco.png` | `fig:palace-plate` | `sprint131` (enmarcada por `sprint149`) | T310, T311 |
| `fig_plate1_h_marco.png` | `fig:plate1` | `sprint149 (lámina 1)` | T301 |
| `fig_plate4_marco.png` | `fig:plate4` | `sprint149 (lámina 4)` | T304 |
| `fig_reading_marco.png` | `fig:reading` | `sprint90` (enmarcada por `sprint149`) | T281, T282, T283, T284, T287 |
| `fig_smith_marco.png` | `fig:smith` | `figura105` (enmarcada por `sprint149`) | T297 |
| `fig_superspace_marco.png` | `fig:superspace` | `figura105` (enmarcada por `sprint149`) | T296 |
| `garganta_disco_modular.png` | `fig:throat-disc` | `_fig_disco` | — |
| `garganta_icosaedro_densifica.png` | `fig:d-dense` | `_fig_densifica` | — |
| `garganta_pentagono_triangulo.png` | `fig:d-close` | `_fig_pentagono` | — |
| `k_teclado_grados.png` | `fig:d-keys` | `_fig_teclado` | — |
| `monge_esfera.png` | `fig:d-bulk` | `_fig_monge_farish` | — |
| `particulas_haces_masa.png` | `fig:d-particles` | `_fig_particulas` | — |
| `v3_celda.png` | `fig:d-cell` | `_fig_v3` | — |
| `v3_cuerda_k.png` | `fig:d-string` | `_fig_v3` | — |
| `v3_esfera_lineas.png` | `fig:d-five` | `_fig_v3` | — |
| `v3_fluido.png` | `fig:d-fluid` | `_fig_v3` | — |
| `v3_toro.png` | `fig:d-torus` | `_fig_v3` | — |

The labels are the manuscript's own (`\label` of the `figure` that
includes each file) and the source column is the delivered script's own
registry, `DIBUJA_FIGURA` in `reproduce_hcp_v1.py` — thirty keys, one per
reference, read from the script and not typed. The last column lists the
T-numbers each caption cites: those are the manuscript's citations, not
yet this suite's, because the v2 script's 356 checks land in `tests/`
at W6.

Provenance: the files came from the full package of round 261217-hcp
(`Paquete completo paper_v2 (con figuras).zip`, sha256
`cfa0285dcd04ba60…`), whose `figs/` holds 58 files; the manuscript
references 30 of them and the 28 unreferenced ones were dropped with the
adoption. The delivery is committed at `9fe99f7` under `figuras/`, the
adoption moves the 30 into `images/`, and the v1 assets leave the tree —
their bytes stay reachable in that commit.

## Where the figures come from

`reproduce_hcp_v1.py` (the round's script, at the repository root) runs
its checks first and draws each figure only after the tests of what it
draws pass. `sprint149()` is the driver of the thirty: the engraved
plates are drawn by the `_fig_*` functions, the manuscript's own
`fig_*` files are framed by `_enmarcar()` from the article folder, and
`FIGURAS_V2` is the script's own inventory with a size check per file.
The fold of `TST-001` moved the v1 computation into `tests/src/hcp/`;
the v2 script joins it at W6. Should any figure need regeneration from
the pipeline, its drawing code is still to be registered in
`scripts/figures/generators/`; until then the registry decides what
`pnpm run figures` writes — nothing.

The round ships generators for the first time (the `laminas_code/` zip:
`generar_laminas.py`, `ramanujan/`, `v3/`, `fichas/`). They are
provenance-recorded and **not yet wired**: routing them into
`scripts/figures/` with a fine-grained registry in `main.py` and a
`savefig` redirected to `images/` is a later step of W5, and they were
not run here — executing the author's code needs the operator's consent.

There is no byte pin for these figures in this repository: `FIGURE_MD5`
(the family's byte-stability constant, as in
`05-kkgt/tests/src/kkgt/constants.py`) has no counterpart under
`tests/src/hcp/`, and with no registered generator nothing regenerates
`images/` byte for byte to pin against.
