# WIT-003 — Fase F3: propuestas de conciliación de brackets (para ruling del autor principal)

- Date: 2026-12-20
- Status: **proposals only — nothing below has been applied; each row waits for an explicit GO**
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
