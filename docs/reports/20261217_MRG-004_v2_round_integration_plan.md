# MRG-004 — Plan for integrating author round 261217-hcp (manuscript v2)

- Date: 2026-12-17
- Status: **applied** — all eight waves landed; the close is recorded in the Wave W8 section below
- Provenance: `~/Downloads/261217-hcp/` — five artifacts, sha256 recorded in the intake probe (below); extracted to scratch `round261217/` (`paper/`, `laminas/`, `full/`, `probe/`).
- Baseline for the three-way: `a165662 chore: add manuscript sources as received` (the v1 received tex `holographic_celestial_palace.tex`, 480,939-byte script) against the integrated `main.tex` at HEAD (`488a2c4`).

## Rulings in force (verbatim, with their operational translation)

1. **Principal author, 2026-12-17**: «tenemos nuevo provenance, me indica autor principal que es un major version ya que hay cambios significativos en todo el manuscript, por lo que convendra que el primer merge tenga feat!: para bump ese major cuando hagamos el release.» → **W1's commit carries `feat!:`**; `release-it` with `bumpStrict` maps `feat!`/`BREAKING CHANGE` to major, so the next release computes **v1.0.0** from v0.2.0. This overrides the reference's default («no `!` appears anywhere in the campaign»), which assumed an identity-preserving round; the principal author has declared the identity-changing one.
2. **Operator, same message**: «granularity esta excluido, al respecto de pendientes de decision tendremos que diferir hasta despues de este nuevo merge» → `05-granularity`'s six bracketless marks (D5) and **all decision pendings D1–D6** are deferred until after this merge; they are carried in this plan's decision log as tiered pendings and are NOT re-presented during the waves.
3. Standing from the v1 campaign (still in force): the L/R retirement to prose (FTI-001 precedent), the frozen P/N alphabet with `\witness[ids]{X}`, bibliography 100 % manual, no invented citation, never port the author's date/version block.

## Intake probe (scratch, before any tree change)

### Provenance (sha256 of the received artifacts)

| Artifact | sha256 (first 16) |
|---|---|
| `Codigo laminas Palacio Celeste v2.zip` | `4a1899c301008632` |
| `Codigo paper Palacio celeste v2.zip` | `793d7bc35d12dd5b` |
| `Paquete completo paper_v2 (con figuras).zip` | `cfa0285dcd04ba60` |
| `Palacio celeste v2 (final) (1).pdf` | `0cccf6db2a32e1a6` |
| `Palacio celeste v2.docx` | `c4bfd6972006a717` |

No handoff document declares a competing hash (the package ships `VERIFICACION.md` and `REVISION_2.md`, neither carrying a hash) — single-anchor provenance; nothing supersedes anything.

### The manuscript: `hcp_v2.tex` (3,779 lines, 341,712 bytes)

| Measure | v1 received | v2 received |
|---|---|---|
| `\bibitem` keys | 178 | **195** (+17, 0 removed) |
| distinct `\cite` keys | — | 195 (equals the bibitem count) |
| `\label` / `\ref` | — | 259 / 645 |
| sections / subsections | 36 | 34 (7 top sections) |
| marks | legacy `\tier`/`\Lean` | **192 `\tier`** (P 77, N 23, L 28, R 64) + **66 `\Lean`** (350 names - 351 comma slots, one delivered list ends in a comma), 0 `\witness`, 0 `\testref`, 0 `P*` |
| `\tableofcontents` | yes | yes |
| `\keywords{}` | — | **absent** (family frontmatter to restore in W2) |
| `thebibliography` | 1 | 1 (line 3420 → 3776; the second grep hit is the author's comment `--- entradas nuevas para … ---`, not a second block) |
| `\input`/`\include` | — | none (self-contained) |
| engine | — | `pdflatex` (his `compile.sh`), utf8/T1, amsmath+mathtools+graphicx+float+placeins+geometry+hyperref+multicol+longtable+array |
| graphics | 15 | **30, kept from v1: 0** — every reference changed |

Author's delta (base → theirs): **+2,473 −1,880 over 156 hunks**; ours since base (base → ours): +329 −480 over 108 hunks. The round is a wholesale rewrite — the principal author's «cambios significativos en todo el manuscript» is confirmed by measurement.

### Compile probe (his tex + his figs, three pdflatex passes, scratch)

**0 errors, 86 pages, 0 undefined references, 0 undefined citations, 1 `Float too large`, 28 `Overfull`** — the round already compiles clean under `article`, so no unblocking wave is needed. (His `VERIFICACION.md` quotes 84 pages for the DOCX path; the pdflatex render is 86.)

### Bibliography delta (the 17 new keys)

`ACT25, BTVW2011, DESI25, DESILya26, Dovekie26, Israel66, KikkawaYamasaki1984, MLS16, Manin2010, Manin2014, Mil99, MontonenOlive1977, OOSV2018, Papadopoulos2026, SakaiSenda1986, Tao2019, Weil1940` — authored in W3 from the `\bibitem` text with the usual verification (DOI checks against Crossref; a record that cannot be verified stays UNVERIFIABLE, never invented). `REVISION_2.md` states three of them were «verificadas en OpenAlex» by the author (Background 2.1 duality paragraph).

### Script and run log

- `reproduce_hcp_v1.py`: **781,946 bytes** (v1 received: 480,939), md5 `c8c29f359a5bfb712` — the three delivered copies (paper zip, laminas zip, full package) are byte-identical; v1's md5 was `bdec84a06fbfb9ca` → the script changed.
- Shipped log `reproduce_salida_16dic.log` (666 lines) + `VERIFICACION.md`: **356 checks, 355 OK on the 16-dic run; the single failure (T266, coverage of the tests cited in the article) was fixed in `hcp_v2.tex` fase 9 and re-run 2026-12-17 → 356/356 OK.** Our suite currently holds 319 tests → +37 to port (W6).
- The script self-locates the article by name (`hcp_v2.tex` then `holographic_celestial_palace.tex`, line 10823) — after the layout rename it must open `main.tex`; the untracked-symlink rule applies until W6 repoints the sites in the fold.
- **A local run of the delivered script at the probe was attempted and blocked (no operator consent within the window)** — recorded as such; the shipped log is the cross-check baseline and the run is re-requested at W6, which needs the code executing anyway.

### Figures

- The full package ships `figs/` with **58 files**; the manuscript references **30**.
- Of the v1's 15 references, **none survives**: 9 return renamed as framed variants (`fig_diamond` → `fig_diamond_marco`, likewise `fig_dof`, `fig_ewald2d/3d`, `fig_palace`, `fig_reading`, `fig_smith`, `fig_superspace`, `fig_levels` → `fig_levels_torus_marco`, `fig_plate1` → `fig_plate1_h_marco`), `fig_plate4` → `fig_plate4_marco`, and **`fig_background_art9.pdf`, `fig_plate2/3/5` are dropped entirely**.
- 15 genuinely new drawings (`cadena_cerrada`, `capa_varillas`, `ciclotomia_poligonos`, `cubo_dodecaedro_icosaedro`, `demostracion_mapa`, `diamante_celeste`, `esfera_fase_fibonacci_K`, `farish_tres`, `garganta_disco_modular`, `garganta_icosaedro_densifica`, `garganta_pentagono_triangulo`, `k_teclado_grados`, `monge_esfera`, `particulas_haces_masa`, `v3_celda`, `v3_cuerda_k`, `v3_esfera_lineas`, `v3_fluido`, `v3_toro` — counted with the v3 group).
- The round also ships figure **generators** for the first time: `laminas_code/` (`generar_laminas.py`, `ramanujan/laminas_rr_A.py`, `laminas_rr_C.py`, `v3/{common,plates_v3,plate_compacta}.py`, `fichas/{nuevas_laminas,fichas_laminas_v2}.tex`) — the family pattern for shipped generators applies in W5 (place under `scripts/figures/`, wire `generate:figures`, adapt routing only, compare produced hashes against the round's own PDFs).

### Author's own documents in the package

- `VERIFICACION.md` (script verification state, quoted above; also notes the Lean module was NOT recompiled on his machine — no toolchain access).
- `REVISION_2.md` (his continuity review: definitions restored to first-use stations, `[R]` readings restored, the (P1)–(P4) palacial conditions, the GUE passage with tests T226–T228, a new Background 2.1 duality paragraph with three new references, `check_linear.py` showing zero forward references, the ζ₅ letter unification, the 89-tile chain corrected to the level-7 ring; and a «found and not changed (author's decision)» list — 17 announced propositions, two instanton sizes, the ring radius convention, letters with several uses, the conclusions' closing line, and «La pasada de estilo frase por frase de las 84 páginas no está hecha»).
- `build_paper_v2.py` + `fase1..11_block.py` (his paper builder), `notation_box.tex`, `introduction.tex`, `appendix_criteria.tex`, `discusion_v3_congelada/`, an esqueleto PDF, the DOCX and the rendered PDF. These are the author's working set: **provenance-recorded, not tracked** (the repo tracks sources; the renderings are redundant with the build).

## Conflict classes (preliminary; refined per wave)

| # | Class | Count / extent | Delicate item |
|---|---|---|---|
| C1 | Preamble and frontmatter (`article` shell vs amsart family shell) | whole preamble + front matter | the shims for his 192 `\tier` and 66 `\Lean` calls must land in the same commit as the class swap or the build dies (`\tier` is undefined in our preamble); the counts regions (7) must exist exactly once or `counts.ts` hard-fails before LaTeX runs |
| C2 | Bibliography (`thebibliography` 195 → biblatex 194 records) | 476 `\cite` sites untouched; the block 3420–3776 | W3 must read the block before deleting it; the v1 duplicate-merge (two Broglie entries, one DOI) must be re-checked against his 195 |
| C3 | Figures (all 30 references new) | 15 old references dropped, 9 renames by content, 19 additions, 28 unreferenced files in `figs/` | content comparison by text extract, not md5 (his renderer is not deterministic); `FIGURE_MD5` pins move in the same commit as their images |
| C4 | Script and tests (480,939 → 781,946 bytes; 319 → 356 checks) | +37 tests to port | the fold must be redone from the v2 source; every new `N[ids]` earns its id by a test that actually runs |
| C5 | Witness apparatus (192 `\tier` + 66 `\Lean` = 258 sites, 350 names) | whole manuscript | claim-by-claim migration (never blind replace); our gloss, `\testref` anchors and retired-macro block vanish with W1 and must be restored before W7 edits marks |
| C6 | Our layer since v1 (gloss, P/N alphabet, `\witness` macro, counts, DOI thanks) | +329 −480 | restored from `git show HEAD:main.tex` in W2, re-expressed over his new sentences |

## Wave plan

Gates are re-run by the parent before each commit; subagents never commit.

- **W1 — upsert as received (`feat!:`)**: swap the manuscript in at its delivery name (`hcp_v2.tex`), add the delivered script and the 58 `figs/` at the delivery path (`figuras/`), commit byte-exact with **`feat!: add author round 261217-hcp sources as received`** (the ruling's type; the subject states the major-version motive). Gate: `git status` shows only delivered files; sha256 of the committed tex equals the probe's.
- **W2 — structural conversion (`refactor(class)` + `refactor(bibliography)` + `chore(build)` as separate commits)**: amsart shell, biblatex wiring, graphicspath, the seven counts regions, the family frontmatter (title short form, abstract his, keywords from `package.json`, date line with selfcite markers, `\tableofcontents` his), the compatibility shims for `\tier`/`\Lean` inside `\makeatletter` marked `removed in W7`, `longtable`/`placeins`/`multicol` kept as his body needs, and the restoration of our apparatus from HEAD's `main.tex` (gloss placeholder, `\testref` anchors, retired-macro block). Gate: `grep -c '^!' build/main.log` = 0 with the undefined-key list declared (the manual block still stands), counts markers exactly one pair each.
- **W3 — citations (`feat(citation)`)**: author the 17 new records from the `\bibitem` text (verified, never invented), re-check the Broglie duplicate against his 195, then swap to `\addbibresource` + `\printbibliography` in its own commit. Gate: `csl:check` 0/0, `csl ids == bibitem keys == distinct cite keys`.
- **W4 — Lean**: N/A as a build (this repository carries no Lean suite, SCF-001); the statement guard for the 351 `\Lean` names runs against the external corpora (`03-crystalline-worldsheet/lean/`) inside W7.
- **W5 — figures (`feat(figures)`)**: adopt the 30 referenced files from `figuras/` into `images/`, drop the 15 unreferenced old ones and the 28 unreferenced delivered ones, content-compare the 9 renames by text extract, re-pin `FIGURE_MD5` in the same commit as each image, place the shipped generators under `scripts/figures/` and wire `generate:figures` (routing only, never his numerics), update every counting doc (`docs/figures.md`, `tests/REPORT.md`). Gate: every `\includegraphics` target exists, no orphan tracked figure, byte-stability pins green.
- **W6 — numerical port (`test(tests)`)**: fold the v2 script into `tests/src/hcp/` (the consolidated module rebuilt from the 781,946-byte source), port the +37 checks as disjoint new pytest modules via two agents, produce the section→node-id map W7 consumes, cross-check every printed value against `reproduce_salida_16dic.log` and a closed form. **Requires running the delivered code — consent re-requested here.** Gate: full pytest green at 356+ parity, `verify:py`, no named-old-entry-point in the manuscript.
- **W7 — witness migration (`WIT-001`, own report — the index numbers it, not this plan)**: census → map → apply → verify, claim by claim: `\Lean{names}` → `\witness[names]{P}` with the statement guard both ways; `\tier{P}` → `\witness[name]{P}` from the sentence; `\tier{N}` → `\witness[\testref{earned-id}]{N}` only where a test that runs earns the id; **`L` (28) → mark deleted, citation stays; `R` (64) → mark deleted** (standing ruling); re-anchor our `\testref` pins against his rewritten sentences (they are re-derived, never copied); turn his front-matter legend into the in-body gloss at the first mark, reusing our approved gloss text. Gate: the four census tests, 0 `\tier`, 0 `\Lean`, counts refreshed.
- **W8 — close**: counts, census, gates twice, the literal file-reference audit, the coverage audit at REST, fresh-eyes re-measurement of this plan's numbers, `validate` exit 0, push.

Do-not-port list: his date/version block (the build regenerates it); the script's own prose pointers where they rename artifacts our manuscript does not name; the auxiliary documents (`build_paper_v2.py`, `fase*_block.py`, the DOCX, the esqueleto, `discusion_v3_congelada/`, the plates fichas as manuscript content) — recorded as provenance, not tracked; the 28 unreferenced `figs/` files after W5; any resurrected convention the family removed (handled claim-by-claim in W7, never blind-replaced).

## Decision log

| # | Item | State |
|---|---|---|
| R1 | `feat!:` on W1, major bump at release | **ruled** (principal author, verbatim above) |
| R2 | D1–D6 + granularity deferred past this merge | **ruled** (operator, verbatim above) — carried as tiered pendings, not re-presented |
| R3 | L/R retirement, P/N alphabet, manual bibliography, no invented citation | standing from v1 |
| O1 | Local run of the delivered script | **open** — blocked at the probe (no consent); re-requested at W6 |
| I1 | The 17 new records land as records (merge artifact) | informational |
| I2 | `\keywords` restored from `package.json`; the date line regenerated; the DOI `\thanks` restored | informational merge artifacts (a decided change that visibly alters his document) |
| I3 | His dropped figures (`fig_background_art9`, plates 2/3/5) and the `_marco` frame convention | informational — his content, integrated, never gated |
| I4 | 86 pages (pdflatex) vs his 84 (DOCX) | informational — measurement of the render path |
| I5 | His `VERIFICACION.md` state (356/356; Lean not recompiled on his machine) | informational; the Lean note is moot here (no local suite) |
| G1 | Whether the Broglie duplicate survived in his 195 | provenance gap to measure in W3 |
| G2 | Whether any of the 17 new keys verifies without a DOI | provenance gap to record in W3, never filled by guess |

## Tiered pendings carried (per R2)

- **After the merge**: D1 (Δ=0/−1 source), D2 (double copy + cohomology), D3 (Hodges), D4 (contract §6.2 iff), D5 (05-granularity's six marks — excluded by the operator), D6 (`\subjclass`/MSC codes).
- **Release condition**: no `P*` exists in this round (measured: 0) — nothing of that class blocks v1.0.0.

---

## Wave W1 — applied (2026-12-17, `9fe99f7`)

`feat!: add author round 261217-hcp sources as received`. The round's bytes swapped in unedited: `main.tex` equals the probe's `hcp_v2.tex` (sha256 `5e7f62515b720aaa`), the script equals the delivered 781,946-byte file (sha256 `507be4a3198da6cf...`, md5 `c8c29f359a5bfb712`), `figuras/` carried all 58 delivered figures. The build is red between W1 and W2 by design (counts regions absent); the wave gates were the sha and the status, per plan.

## Wave W3a — applied (2026-12-17, `549c2cd`)

`feat(citation): author the 17 records of round 261217-hcp by hand`. All 17 records hand-written from the bibitem text and verified: 14 Crossref DOIs, 3 arXiv DOIs via DataCite + doi.org, 2 honestly DOI-less (`Manin2010` — no Crossref deposit for the chapter; `Tao2019` — a blog post with none assigned), both annotated UNVERIFIABLE in the note. Key-vs-venue mismatches documented, not smoothed: `Manin2014` (key 2014, venue 2013), `Weil1940` (letter 1940, collected volume 1979). Gate: `csl:check` → 194 items, 0 errors, 0 warnings, no duplicate ids. **Carried to W3b**: the author keeps and cites BOTH Broglie bibitems; the record set holds only `dB25`, so `\cite{deBroglie1925}` needs the retarget at the swap (its own `fix(citation)`). Also measured: 195 bibitems, 192 distinct cited keys, 3 uncited (`Bhaskar1975`, `Heisenberg1971`, `IUCr1992`).

## Wave W5a — applied (2026-12-17, `8604d07`)

`feat(figures): adopt the 30 figures of round 261217-hcp`. The 30 referenced files adopted into `images/` (byte-checked against the delivered package), the 15 v1 figures removed, the 28 unreferenced delivered files removed with `figuras/`; delivered bytes remain in history at `9fe99f7`. Rename verdicts by OCR text extract: four frame-only (`fig_diamond`, `fig_dof`, `fig_ewald2d`, `fig_superspace`), five drawing-changed (`fig_ewald3d` +K-point sampling/k_out legend, `fig_palace` +the (d) Slab entry, `fig_reading`/`fig_smith` +colorbars, `fig_levels` → the torus variant). Gates: `counts:check` 30/30, `manifest:check`, includegraphics coverage 30/30, 0 orphans. **Correction to the wave's own report**: this repository has no `FIGURE_MD5` pins (architecture row 7 — no generators registered yet); the claimed pin update was not applicable and no test file was touched. De-embed audit re-run over the correct set (the first pass measured a phantom name set): OCR of the 30 PNGs against their captions → 17 overlapping tokens total, concentrated in `fig_plate4_marco` (6) and `fig_levels_torus_marco` (4); reported, not acted on (regeneration needs the author's generators and the consent to run them). Generator wiring (`laminas_code/` → `scripts/figures/`) deferred: it needs the operator's consent to execute the author's code and a pin-mechanism decision (his renderer is not byte-deterministic).

## Wave W2 — applied (2026-12-17, `7f560f0` + `3e79abd`, geometry corrected in the same window)

`refactor(class): convert round 261217-hcp to the amsart shell`. The shell restored from `488a2c4` (preamble, biblatex wiring, graphicspath, theorem block, hyphenat/emergencystretch), his body's packages kept (`multicol`, `longtable`, `array`, `placeins`), the mark-macro shims ported verbatim inside `makeatletter..makeatother` (measured: 192 one-argument `\tier` calls, 66 one-argument `\Lean` lists, 0 optional forms, 0 `\LeanCW`), the family frontmatter rebuilt (his abstract verbatim, family keywords — his list, trailing period dropped, short title + Zenodo thanks, shell byline blocks with the round's order equal to the shell's, the date line with selfcite markers carrying `fff856b`'s Received = first deposit's date, December 16), our P/N gloss restored as first body apparatus (his four-tier legend row in the notation box stays for W7), seven counts regions anchored 7/7.

**Correction to the wave's brief**: the instruction to drop `geometry` rested on a false premise — all ten sibling amsart repos and our own pre-W1 shell load it, and the A/B attributed the whole regression to its absence (108 pages / 30 overfulls without it against 82 / 19 with `\usepackage[margin=1in]{geometry}`, the shell's own line 11). The line was restored and the gates re-measured at those numbers. **Correction to the wave's own report**: this repository's `counts.ts` registers no prose regions (`REGIONS` is empty by design), so the seven anchors are inert documentation — the red gate the wave inherited was the selfcite version marker, fixed by restoring the date line.

Gates: build exit 0, 0 fatals, 0 undefined references, undefined citations exactly `deBroglie1925` (gap G1), Float too large 1 (probe 1), Overfull 19 (probe 28), 82 pages (probe 86), page 1 starts with the title and prints the keywords heading and the gloss.

## Wave W3b — applied (2026-12-17, `80c1aa5` + `82f67f4` + `75b6344`)

`fix(citation)` first: the second Broglie cite retargeted at `dB25` — the round keeps and cites both bibitems, the v1 merge established one work with one DOI, and after the swap both textual citations reference the one printed entry. Gate: build 0 fatals, **undefined citations 0**. Then `refactor(bibliography)`: the 195-bibitem manual block and its two-column `multicols` wrapper replaced by the family's bare `\printbibliography` (the `FloatBarrier` stays; nothing else used the `multicols` pair). The round's compact two-column reference typography becomes the family's single-column normal size: 87 pages against 82 — informational merge artifact. Gates: build 0 fatals, undefined citations 0, biber clean, Float 1, Overfull 19, printed entries exactly `[1]..[194]` — csl ids, cited keys and printed entries in 194 = 194 = 194 correspondence.

**Correction to the W3a section above**: the "3 uncited bibitems" figure was a regex artifact — `Bhaskar1975`, `Heisenberg1971` and `IUCr1992` are cited with optional arguments (`\cite[p.~41]{...}`), which the pass's pattern missed. The multiline-aware count is 194 distinct cited keys after the retarget, matching the 194 records and the 194 printed entries exactly.

## Wave W6 — applied (2026-12-17, `00d8e0e`)

`test(tests): re-fold the round's script and port the 37 new checks`. The fold rebuilt from the delivered 781,946-byte source (+4,897/−107 against the v1 fold — difflib with autojunk off, the campaign’s method; git --numstat gives 4,898/108; +53/−52 against the delivered bytes, confined to the fold's standing adaptations: paths, the manuscript located by walking up to `main.tex`, the log at the repo root, figures through `dir_figuras()`, T266's widened inputs, no `__main__`). Delta measured by AST: defs 88→114 in consolidado.py (+26), steps 47→50, distinct T-ids 311→348 (+37 = T312..T348), RESULTADOS 319→356, prints 106→203 with none removed; six enunciados aligned to the manuscript (the script follows `main.tex` — 4.232/0.938 are the manuscript's values) and T173's boolean tightened. Figures: the article's dropped drawings are still computed by the script for its own map thumbnails, so T289/T299 keep passing — only their presence in `main.tex` fell.

Port: three disjoint modules (`test_sprint148` T312–T331, `test_sprint149` T332, `test_estaciones` T333–T348), 0 retired (the source removes no def, key or print). **356 = 348 T + 8 R, gap 0** against the delivered script's RESULTADOS; the two look-alike gaps explained (the script's own census prints 347 — T59 sits in a dict literal; the shipped log's 355/356 is the author's 16-dic T266 failure, resolved by his fase-9 fix and our integrated manuscript). The shipped 666-line run lands at `tests/data/` as the cross-check source. W7's deliverable: `tests/section_node_map.py` → `tests/SECTION_NODE_MAP.md` (635 lines), regenerated from the manuscript's census rules and the collected node ids — 348/348 T and 8/8 R carry an in-repo id, 16 of the 23 `tier{N}` marks resolve, 7 are no-id-possible with the motive, no id invented.

Gates re-run by the parent: collect 356; `counts:check`, `inventory:check` (regenerated — the manuscript integration had drifted it), `manifest:check`, `csl:check`, `type-check` all 0; `verify:py` 356 passed EXIT=0; `validate` EXIT=0 over the whole chain. **Carried to the manuscript waves**: `main.tex`'s suite-not-slow region still states 319 tests — re-state at 356 in W7/W8.

## Wave W7 — applied (2026-12-17, report `WIT-001`)

`witness migration`: the 258 delivered sites closed as **258 = 157 converted + 94 retired + 7 no-id-possible**. `	ier{` and `\Lean` at 0; 103 `\witness` marks (81 P, 22 N — 99 on claims plus the gloss's 4 demonstratives); `	estref` 210 occurrences / 204 distinct, every id a suite node (T1–T348, R1–R8), none invented; `\leavevmode` 15. L (28) retired with every `\cite` standing; R (64) retired along FTI-001 (21 where the prose already says reading, 26 where the token was the predicate → "is a reading", 13 trailing-sentence, 4 telegraphic fragments kept as written, 2 legend); 8 grammar repairs after the cuts, class word only, the author's wording otherwise byte for byte, each recorded in `docs/generated/w7_report.json`. The Lean guard over 350 real names: 41 attributed (21 of 28 CW6 names resolve in the workspace copy, 13 of 13 ART9 names in `05-kkgt`; the 7 misses trace to the workspace copy differing from the Zenodo deposit AUD-001 audited — reported, not repaired), 309 unattributed because `holographic_celestial_palace.lean` exists nowhere in the workspace (the manuscript itself says the module ships in the deposit) — no name changed, added or dropped. Gloss/legend: the delivered four-tier legend (notation-box row, the `ssec:m-units` block, the four-tier sentence, the Introduction sentence) retired; our P/N gloss survives word for word and now sits at the first mark where §6.10 puts it; the import sentence inside the retired block was caught being over-deleted and restored as prose. The 36 flat `(test TNNN)` mentions on 35 lines stay flat: **no test in this repository fixes a pin set** — the four census gates live in siblings 02/05-kkgt/08 — so wrapping them would rewrite the author's prose to satisfy a gate that does not exist here; their four intentions were measured directly instead (210 anchors in tags all resolving; no numbered sections; the one named script is the repo's current delivered entry point; no citation key inside a tag). The suite-not-slow regions now read `$356$ tests`.

Gates: build exit 0, 0 fatals, 0 undefined citations/references (the loose "undefined" hits are font-shape warnings), 87 pages; `inventory:check` and `counts:check` green (testref 210/204, images 30); census greps `	ier{`=0 `\Lean`=0; the four census intentions measured literal; **gate 6 (full pytest) re-run by the parent after the wave's truncated session** — recorded in the commit that lands this section. Open rows carried: 21 mid-paragraph inline placements the contract's §6.3 makes a prose decision (author's pass), the two surviving prose occurrences of "tiers" (lines 605, 710 — DEC-003 notes the v1 title was "Units and marks"), the 7 CW6 names for the author to settle against the deposit, and line 1711's two names attributed `in~\cite{LT}` that resolve in CW6's file (the citation stays as delivered).

## Wave W8 — applied (2026-12-18)

The close, in the order executed, each step with its evidence:

1. **Foreign waves absorbed.** After the campaign's push (`488a2c4..d5b473c`), two propagate waves merged into local main: `d3d9d35` (F4+F5 multi-artifact build, the merged ∞ citation emitter, the DEC-002-family backfill, the biblatex protective-brace fix, the four family files) and the Received-conditional pair (`c71715b` + `f931752`) with its rámala (`e3da285` + `4455409`) — the page-1 Received now prints only while `metadata.receivedDate` is non-blank, the usage doc follows, and the eleven foreign commits ride this close's push.
2. **Gates re-measured at HEAD by this session.** `pnpm run validate` → **EXIT=0** over the whole chain (`selfcitations`, `parity`, `counts`, `inventory`, `manifest`, `csl` 194 items 0/0, `type-check`, 34 node tests, `verify:py` **356 passed** in 36m17s) — log `scratch/w8_validate.log`; re-run after this session's own edits rather than inherited from the wave's mid-flight run, exactly as the handoff required.
3. **`pnpm run build` refreshed, red on one gate.** The log is current (0 fatals, 87 pages, 0 undefined citations/references) but the build now fails at the propagate wave's new `assertLogGate` (`compile.ts`) on the single `Float too large` — 62.61829pt at input line 432. The gate has no acceptance path; the committed artifact was correctly not swapped.
4. **The v2 float accepted, measured (DEC-002 row 2).** The author's `figs 1-3 together` block (lines 404–432) was rendered and inspected on page 5: all three figures and captions fully on the page, nothing clipped, no overlap with the page number, the last caption inside the 1-inch bottom margin (62.6 < 72pt). Accepted under option (c) with the evidence — and recorded honestly as **release-blocking**: the release cannot cut while the gate fails, so this row joins the author's decisions (options (a)/(b) are his body edits; a gate extension is the family's).
5. **The ART9 handoff deposited (`HAND-001`).** `docs/reports/20261215_handoff_art9_lambda.md`: the received bytes verbatim under a provenance header — sha256 `a279a9f34fbd02f4…` re-measured at deposit and equal to MRG-002 §0.2, the operator's 2026-12-18 Q3 ruling with its functional coverage map (six prose sites of the delivered file; the nine checks as T312–T331), the traveling flags (the author's §4.5/§4.6 pointer mismatch, L4-as-candidate), and `verifica_lambda.py` registered as **not shipped** — it exists only as the quoted listing, and the suites recompute it.
6. **`preprint-notes` restored.** Red since `d652c15` (the HCPcode note had lost its trailing token): `pnpm run preprint-notes` restored «Preprint, version 0.2.0» (`5823692`) and the derived files followed (`2daa615`); `preprint-notes:check` green.
7. **Headers and index synced.** MRG-004's status line and its index row pass to *applied*; `HAND-001` joins the index; DEC-002's status carries both rows.
8. **Fresh-eyes evidence carried.** AUD-003 §2 (the gates re-measured at rest) and §4 (the literal-file audit, with `TorreKK_LYR_v41.lean` as its single NO IDENTIFIED) remain the close's audit; its ten documentation discrepancies were corrected in `d5b473c`.

Carried forward unchanged: the author's rows (`TorreKK_LYR_v41.lean`, the seven CW6 names, the 21 inline placements, «tiers» at 605/710, the four telegraphic fragments), the deferred D1–D6, and now DEC-002 row 2 as a release condition. **The release is not cut** — it waits for the operator's order and would compute v1.0.0 (the probe reads `1.0.0`).
