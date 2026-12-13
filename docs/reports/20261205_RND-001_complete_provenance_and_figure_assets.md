# RND-001 — receipt of the complete provenance and of the figure assets

| Field | Value |
|---|---|
| **id** | `RND-001` |
| **title** | Receipt of the complete provenance (`build_articulo_presentacion_v1_en.zip`) and of the figure assets |
| **status** | applied |
| **date** | 2026-12-05 |
| **version** | 1.0 |

Scope: the second delivery of this manuscript, received after the scaffold,
and what it changed in the repository. As the family rule has it, the archive
is not committed: it stays outside the tree, and its sha256, its manifest and
the two commits that consumed it are what this report records.

## The archive

| Field | Value |
|---|---|
| file | `build_articulo_presentacion_v1_en.zip` (651656 bytes, mtime 2026-12-05 17:28:33 CST) |
| sha256 | `86fae22727274220767565f0a5cacf857462188aee3772fb85b0f901a5ebed05` |
| received into | the figure assets, in `fix(figures): replace the figure assets with the delivered ones` |
| kept | outside the tree, at the operator's Downloads |

`LEEME.txt` of the archive states the build (pdflatex three passes, no
BibTeX — the bibliography is the manuscript's own `thebibliography`), names
the three external figures, and maps the sources: `figura1_background_v207.py`
→ `fig_background.pdf`, `figura7_niveles_v206.py` → `fig_levels_clock.pdf`,
`anamorfosis_cabezas_vector.svg` → the plate of Figure 1.

| member | sha256 |
|---|---|
| `articulo_presentacion_v1_en.tex` | `96e3828042f0645fd844cbd113b66b133579ae5feae013dbf86127fded488dff` |
| `anamorfosis_cabezas_vector.pdf` | `e777ad7d5d5d63bbef9cb714809b9c9d0da3595f99acb3f1fc8d2443207b851f` |
| `fig_background.pdf` | `f7755cb32caf89bf05c08de8200ee16ea2262e99e2b31df2e13e14c2d031c15f` |
| `fig_levels_clock.pdf` | `7064da3b6c03d4338e01c7a00545d0a6d5add1f1ac092f6cfed443a3bed363f9` |
| `fuentes_figuras/anamorfosis_cabezas_vector.svg` | `8770047c63985e52f7d19d4e9776c0b0c44651006c8a6d297948816b516a9c20` |
| `fuentes_figuras/figura1_background_v207.py` | `8dfcd5056cde62fa023572e017794173ee4672115272c0a4e6c32793ef6612cc` |
| `fuentes_figuras/figura7_niveles_v206.py` | `55a9796279ecc18686af4841913de14fda4ebf6f667f0dfa062f7cbd852a795e` |
| `LEEME.txt` | `b51e3ed262070fd704ce72054e033835160775681b1a7a6875a456cc63b6af48` |

## The diff, measured

**Manuscript: none.** The archive's tex is byte-identical to the file this
repository received in `chore: add manuscript sources as received` (sha256
`96e38280…` on both sides), so the delivered text has not moved. The
differences between the archive's tex and this repository's `main.tex` are
exactly this repository's own frontmatter layer and nothing else:
`\graphicspath{{images/}}`, the `\builddate` input with its comment, the
page-1 date line between the selfcite markers, and the keyword line
re-expressed as a call to the local `\keywords` macro.

**Figures: all three.** This is the significant diff, and it confirmed the
operator's reading that the figures were wrong:

| figure | carried before | delivered | was wrong because |
|---|---|---|---|
| `anamorfosis_cabezas_vector.pdf` | `3e6084d0…` — a raster stand-in taken from the page the caption cites (561×403 JPEG wrapped in PDF) | `e777ad7d…` | the round ships the vector plate itself |
| `fig_background.pdf` | `faac0307…` — carried from `05-kk-golden-throat/images/` | `f7755cb3…` | a sibling's render, not this round's figure |
| `fig_levels_clock.pdf` | `44c77277…` — carried from `05-kk-golden-throat/images/` | `7064da3b…` | ditto |

The swap is `fix(figures): replace the figure assets with the delivered ones`,
the re-render `chore(build): re-render the v0.1.0 artifacts with the
delivered figures`. Verified on the rendered pages after the swap: page 10
keeps the four plates XXXVI–XXXIX sharp (vector line art), page 26 shows
figure 4's nine panels (a)–(i) complete, page 27 shows figure 5's five
columns against the seven levels — no empty box, no overflow, no overlap.

**Sources: left outside.** `fuentes_figuras/` (one SVG, two Python drivers)
is the round's own material and is not committed: this repository registers no
figure generator, per the operator's ruling that its figures are illustrative
and carry no data. Their sha256s are recorded above, so the round stays
reconstructible from the archive, and they join `scripts/figures/` only if the
deterministic pipeline is ordered later.

## Not done, by order

The class migration (`article` → amsart with biblatex and
`\printbibliography`) was assessed as viable and deferred as not currently
relevant; it remains the `MRG-001`-shaped open item recorded in `SCF-001`.
