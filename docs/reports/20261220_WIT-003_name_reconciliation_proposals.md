# WIT-003 — Fase F3: propuestas de conciliación de brackets (para ruling del autor principal)

- Date: 2026-12-20
- Status: **application log below — A1, A2 and B1–B6 were applied on 2026-12-20 with the full `validate` green (356, EXIT=0); B7–B9 were applied as additions of the resolving candidates with the author's names kept (the swap variant is surfaced, not applied); A3, A4, B10, B11, C1–C4 and D4 remain pending an explicit GO**
- Sources: `20261220_AUD-004_witness_rule_divergence_checklist.md` (F1, 53 rows: 47 OK, 5 divergences, 1 deferred), `20261220_WIT-002a_mark_audit_lines_1_2100.md` (58 rows: 42 OK, 8 divergencias, 6 needs-author), `20261220_WIT-002b_mark_audit_lines_2101_end.md` (45 rows: 42 OK, 2 divergencias, 1 needs-author). Arithmetic: 58 + 45 = 103 = 101 real marks + 2 gloss marks; 88 bracketed (72 P, 16 N), 13 bare.

The three kinds of row never blur: **mechanical** (a documented rule is broken and the fix carries no editorial choice), **content** (the bracket's meaning changes — the author's ruling), and **needs-author** (the audit could not settle it from the workspace).

## A. Mechanical — propose, low risk

| # | Where | Finding (evidence) | Proposed | Note |
|---|---|---|---|---|
| A1 | macro, `main.tex` ~167 | F1-D1: the cite-in-tag `\PackageError` guards only the `\ifhmode` branch — the `\ifvmode` branch and `\witnessblock` have none (1 of 3 branches; the same structure sits in canonical 05-kkgt) | extend the identical guard to the other two branches | mechanical mirror of an existing guard; family-wide candidate |
| A2 | `scripts/tasks/witness-inventory.ts` | F1-D5: `countMacro` keeps the macro body's own tokens (`\string\witness\space` at 168, `\in@{\testref}` at 171) → the census prints `\witness` = 104 vs 103 body marks and `\testref` = 211 vs 210 real uses; the mark row and all gates are correct | exclude macro-body lines in `defLine`/`countMacro` so the census equals the body | tooling; the "measured, never typed" promise |
| A3 | `main.tex` 866, 1277, 2046 | F1-D3: the census calls these own-line (its `isOwnLine` treats "previous line ends with `\end{`" as vertical), but after an equation TeX is horizontal so the macro's `\ifvmode` branch does not fire — 3 sites print **inline** while the census says own-line (6 vs 3) | either insert `\leavevmode` at the three sites (render follows the source's intent; the 15 `\leavevmode` become 18) **or** correct `isOwnLine` to report them inline | the first is a placement edit (prose-adjacent, §6.3), the second is tooling; **operator picks** |
| A4 | `main.tex` 3525 (tab:W) | F1-D4: a witness mark sits inside a table cell; §6.8 gate 3 literally says "a table carries no P, N or P* label" (the "Tier" column count is 0, so the class-column sense holds) | rule the clause's scope: literal (mark must leave the table) vs intent (only class columns are banned) | **operator picks**; the mark itself is content |

## B. Content — the bracket's meaning changes (author's ruling)

| # | Site | Current | Finding | Proposed |
|---|---|---|---|---|
| B1 | 872 (P) | `cube_diagonal_kernel` with `in~\cite{ART9} and in~\cite{CW6}` | CW6 contains no such declaration (grep 0); ART9 holds it (6 hits) — half the attribution unverifiable | drop the CW6 half: cite ART9 alone (his prose — GO needed) |
| B2 | 1401 (P) | 13 names, **no `\testref`** | the proposition's checks (T91, T92, T308 confirmed in-line; F2a lists T89–T92, T96, T97, T106, T278, T308) are cited in the sentence but absent from the bracket, against the gloss's promise that the bracket carries the ids of the tests that check the claim | add the testref set (exact list re-verified at F4 before applying) |
| B3 | 1714 (P) | `worldline_modulus_is_GN`, `modular_generator_is_tower` attributed `in~\cite{LT}` | both resolve in CW6 (5659, 5133) and belong to the claim; the attribution names the wrong corpus | retarget to `in~\cite{CW6}` (his prose — GO needed) |
| B4 | 2046 (P) | `testref T22` | T22 checks the grid's resolving power (belongs to prop:r3-ring); the claim is prop:r3-colour, covered by T25 and T120 | replace T22 with T25 and T120 |
| B5 | 2318 (P) | `testref T248` only | the claim also asserts the twistor pairing n↦−n−4 and that the gap of 2 is deg N — T249/T250 verify those and are missing (F2b: 5 testrefs short) | add the missing set (re-verified at F4) |
| B6 | 3215 (N) | range `T317–T325` under the scope phrase "for its count" | T317–T321 check items 1–3 (warp, jump, 351, slopes, Λ(0)=3/G_N) — 5 of 9 ids lie outside the stated claim | trim the range to the ids that serve the count (re-verified at F4) |
| B7 | 1344 (P) | `shadow` (does not resolve in the workspace) | the claim is the fixed line of the functional equation; `functional_equation_fixed_line` (CW6:3813) and `functional_equation_fixed_at_half` (CW6:4167) state it literally | **(i)** add the two resolving CW6 names alongside, or **(ii)** swap — note `shadow` may be his own deposit-module declaration (known-absent-here), so a swap deletes an author declaration: **author picks** |
| B8 | 1929 (P) | `window_amplitudes`, `window_half` (neither resolves) | `window_crosses_half` (ART9:1152) and `window_half_iff` (ART9:1147) are the exact claims | same two options as B7 |
| B9 | 1105 (P) | `height_of_level`, `height_odd`, `pisot`, `cat_eigen` (none resolve) | `level_zero_is_clifford` (ART9:1450) is the literal claim (level 0 = Clifford torus, η = π/4) | same two options as B7 |
| B10 | 2022 (P) | `[T226–T228]`, no names | `repulsion_excludes_zero_spacing` (CW6:4072) formalises the pair-repulsion hypothesis the claim uses (partial: it does not declare R₂(u) = 1 − (sin πu/πu)²) | add the name, flagged partial — or decline as not exact enough: **author picks** |
| B11 | 2389 (P) | bracket carries the names of items 1 and 3, not item 2 | `regge_residue_degree` is named verbatim in T165's enunciado, resolves (CW6:1006), and is already used at 1195 attributed `in~\cite{CW6}` | add the name; **also settle its attribution** (CW6 vs own-file) — the same question B3 raises |

## C. Needs-author — the workspace cannot settle these

| # | Site | Question |
|---|---|---|
| C1 | 693 (P) | bare mark, no source cite, no test covers "the ratio of the pentagon cannot be kept by a lattice of the plane": cite a source, point a test, or reword? |
| C2 | 710 (N) ×2 | two bare `N` marks (icosahedron hexagons; tetrahedral group of order 12) with no numeric test among the 356: which check earns them, or do they become prose? |
| C3 | 1200 (P) | bare mark, no cite, no test (Kronecker / the three helices that do not close): same three options |
| C4 | 2274 (P) | `wC_jacobi` sits on a Λ=0 claim that asserts no Jacobi identity — Jacobi is asserted and tested only in the Λ≠0 proposition (2594, which carries `wLambda_jacobi`); `wC_jacobi` does not resolve here: is the name wrong, or is the claim's scope? |

## D. Carried, unchanged

- F1's DEFERRED row: contract §6.2 bicondicional — **D4**, ruled deferred by the operator until after the round merge; the panel is ready to present.
- The 21 inline-vs-block placements (WIT-001 open row): prose decision, author's pass.
- F2b's arithmetic and F2a's agree: 101 real marks + 2 gloss = 103, matching the inventory's mark row.

## E. Application log (2026-12-20)

Applied by the operator's GO («adelante con A1 A2 y B1-B6, las B7-B9 tambien revisar…»), gates green before landing: targeted `pytest test_sprint148 + test_estaciones` 36/36, `tsc` 0, `manifest:check` 53 shared files, `csl:check`/`csl:verify` 194 items 0 problems, `verify` 356/356, and the full `validate` **356 passed, VALIDATE_EXIT=0**.

| row | what landed |
|---|---|
| A1 | the cite-in-tag `\PackageError` now guards all three branches (`\ifvmode`, the `\else` arm, `\witnessblock`); `\if`/`\fi`/`\else` verified 9/9/9 balanced |
| A2 | `definitionSpans` in `scripts/tasks/witness-inventory.ts` excludes every counted macro's whole definition body — census regenerated: `\witness` 104→**103**, `\testref` 211→219 after the B edits; the file is a FAMILY file, so the fix was **ported to all nine repositories** with each `scripts/shared-files.json` refreshed (1-line diff each) |
| B1 | 872: the CW6 half of the attribution dropped (grep 0 in CW6, 6 hits in ART9) |
| B2 | 1401: the ten in-line checks now sit in the bracket as `\testref{T89--T92}, T96, T97, T106, T271, T278, T308` before the 13 names |
| B3 | 1714: `in~\cite{LT}` → `in~\cite{CW6}` (CW6:5659, CW6:5133) |
| B4 | 2046: `T22` removed (it checks prop:r3-ring); `T25`, `T120` were already there |
| B5 | 2318: `\testref{T248--T250}, \testref{T252}, \testref{T255--T256}` — the twistor O(−4), the googly and the det-N gap; `T251` (Fourier) excluded as out of claim |
| B6 | 3215: split by scope — P-mark `[\testref{T317--T323}, …names]` «for items 1--3 and the identities of item~4», N-mark `[\testref{T324--T325}]` «for its count». Mechanical consequence, disclosed: the four `assert "T317--T325"` in `tests/test_sprint148.py` (and its docstring) now assert the new citation `T317--T323`; T324/T325 never asserted the range. `docs/counts.md` regenerated (210→219 occurrences, 204→213 distinct) |
| B7–B9 | **reviewed**: the deposit carries no Lean code (all three zips: `.tex`/`.py` only), so the author's names (`shadow`, `window_amplitudes`, `height_of_level` …) are unverifiable in any workspace — that is the confusing half. The candidate↔claim correspondence, in contrast, is literal and was verified against the corpus: **applied as additions** — 1344 `+ functional_equation_fixed_line, functional_equation_fixed_at_half`; 1929 `+ window_crosses_half, window_half_iff`; 1105 `+ level_zero_is_clifford`. The author's names were kept. **Surfaced**: the swap variant (delete the unverifiable names) remains the author's option |

Still pending an explicit GO: **A3** (leavevmode at the three post-equation sites vs correcting `isOwnLine`), **A4** (scope of gate 3's table clause), **B10**, **B11**, **C1–C4**, and **D4** (the §6.2 iff panel).
