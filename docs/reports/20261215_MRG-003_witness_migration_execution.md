# The `\tier` → `\witness` migration of this manuscript, executed

| Field | Value |
|---|---|
| id | MRG-003 |
| Title | What the 137 delivered `\tier` marks became under the witness contract |
| Status | applied |
| Date | 2026-12-15 |
| Version | 1.0 |
| Rules | `docs/reports/20261215_DEC-003_witness_migration_decisions.md` (the author's ruling), `docs/witness-contract.md` §6, `02-odd-zeta/docs/reports/20261122_FTI-001_tier_uses_migration_map.md` §5–§6 |

Scope: `main.tex` only (plus the two generated ledgers and this report). No
`git commit`, no `git push`; the working tree is left for review. The
concurrent wave owns `reproduce_hcp_v1.py`, `tests/`, `pyproject.toml` and
`package.json`; none of them was touched.

## 1. Census — delivered, and now

| measure | delivered | now |
|---|--:|--:|
| `\tier{…}` marks | 137 (68 P, 42 R, 25 L, 2 N) | **0** |
| `\providecommand{\tier}` | 1 | 0 (replaced by the 05-kkgt macro block) |
| `\Lean{…}` sites (uses + definition) | 6 + 1 | **0** (definition retired with the device) |
| `\witness` marks in the body | 0 | **71** |
| … own-line `\witness[ids]{P}` | — | 2 |
| … inline `\witness[ids]{P}` | — | 62 |
| … inline `\witness{P}` (bare) | — | 5 |
| … inline `\witness{N}` (bare) | — | 2 |
| `\testref{…}` occurrences / distinct | 0 / 0 | 191 / 185 |
| marks in `\caption{…}` | 1 (an `R`) | 0 (contract §6.5 rule 8) |

71 = the 70 delivered P/N marks converted + one illustrative
`\witness[\testref{T147}]{P}` in the gloss (a definition, not a claim — the
gloss is exempt from rule 3).

Disposition of the 137:

- **70 converted** to `\witness` (68 `P`, 2 `N`): 63 carry ids, 7 are bare.
- **67 retired to prose** on the FTI-001 route: 25 `L` (the mark deleted, the
  adjacent `\cite` carrying the source) and 42 `R` (the mark deleted, the
  sentence carrying the word *reading*).
- Of the 41 non-gloss `R` sites: **6 sentences already said *reading***
  (original lines 742, 776, 846, 1342, 2130, 2764) and **35 gained it**.
  Of those 6, four still needed a grammar repair because the mark was the
  predicate of the sentence (`are \tier{R}.` → `are readings.`,
  `is \tier{R}.` → the verb dropped, `\tier{R} for the reading of …` →
  `the reading of …`).
- Of the 24 non-gloss `L` sites: **3 had their source inside the clause**
  (1009 → `For the rule of~\cite{Witten2004};`, 2018 → `the algebra is
  that of~\cite{TaylorZhu2024,BBHKMS2024}.`, 2217 → `… is that of 't~Hooft
  and Mandelstam~\cite{tHooft1981,Mandelstam1976};`), **19 carried a
  citation in the sentence or the paragraph**, and **2 had no source
  anywhere** — listed in §4 as unresolved-attribution.

## 2. The gloss now in `main.tex` (lines 774–779)

```latex
unit $\ell=\sqrt2\,\ell_P$, in which $G_N=\tfrac12$~\cite{ART9,LT}. Each claim carries one of two marks:
\witness{P} proved, in the article or in the cited source; \witness{N} checked numerically. Each mark
carries, in the bracket after the letter, the identifiers of the tests and declarations that check the
claim, \witness[\testref{T147}]{P}. A statement imported from~\cite{CW6} or~\cite{ART9} and tagged
\witness{P} is proved there and formalised in the Lean~4 development of that paper; the article uses that
Lean code, not a new one, and names its declarations in brackets.
```

The manuscript's own definitions of `P` and `N` are kept verbatim; the `L`
and `R` definitions are dropped; one clause states what the mark now carries
(its ids, in the bracket after the letter). The subsection title became
`Units and marks` (line 772) and the device-sense prose at the old line 905
now reads `tagged \witness{P} or \witness{N}`. No other prose occurrence of
`tier` remains: `grep -n 'tier' main.tex` outside the macro block's
identifiers (`tierP`, `tierN`, `tierW`, `tierPs`, `tierids`, `\l__tier_*`)
returns nothing.

## 3. Mechanical rows — applied without a decision

Grouped by pattern; every row below is a straight substitution of the mark
by its contract form, no author input needed.

| pattern | n | form used |
|---|--:|---|
| `P` + `(tests …)` / `(test …)` of test ids only | 53 | `\witness[\testref{T…}, …]{P}` |
| `P` + `\Lean{names}` (external declarations) | 5 | `\witness[names]{P} in~\cite{key}` — names raw, never wrapped, never a key |
| `P` bare (gloss ×2, verification ×1, source beside it ×2) | 5 | `\witness{P} in~\cite{key}` / `\witness{P} for …` |
| `N` bare (gloss + verification subsection) | 2 | `\witness{N}` |
| id paren that also carries prose (1319, 2017) | 2 | ids folded into the tag, the prose kept outside it: `\witness[…]{P} (the density for $p\le31$, $k\le3$)`, `\witness[…]{P} (T264 on $18\,225$ pairs of Hamiltonians)` |
| scope phrase written before the id paren (775, 1010, 2030) | 3 | tag first, scope after: `\witness[\testref{T309}]{P} for the representations` |
| two id lists in one sentence, one per source (736) | 1 | two tags, each beside its own `\cite`: `\witness[A]{P} for the identities, in~\cite{CW6}` / `and \witness[B]{P} in~\cite{ART9}` (rule 1: one claim, one tag; each external name set beside the citation that carries it) |
| test ranges | — | kept as written in one anchor: `\testref{T58--T62}` — no test id renumbered, expanded or invented; the manuscript's own range notation prints exactly as it did |

Test ranges are the one place where a mechanical choice was made: a range is
carried as a single `\testref{T58--T62}` rather than expanded into its
members, so the printed text is unchanged and no id that this wave cannot
resolve is asserted.

## 4. Sites that needed a decision — and what was decided

### 4.1 Placement (contract §6.10) — 20 sites

**Two sites moved to a line of their own** (all four gates + heuristic `p`):

| original line | now | k | L | r | i | u | p | verdict |
|--:|--:|--:|--:|--:|--:|---|:-:|---|
| 1269 | **1402** | 10 | 57 | 0 | 0 | abstains (not in a list) | 1 | own line: `k≥2`, `L≥35`, `r=0` hold, `p=1` (the mark closes the paragraph before `\end{proposition}`) sets it; `d` never reached (no other block in the paragraph) |
| 1424 | **1559** | 6 | 52 | 0 | 0 | abstains (the `enumerate` ended at 1413) | 1 | own line, same reading |

Both are written with a blank line before the mark and no terminal
punctuation (§6.12 S5); the sentence closes before the block (gate `r = 0`).

**Eighteen sites kept inline at a paragraph head** with `\leavevmode`
(02-odd-zeta's device, `02-odd-zeta/main.tex:290` — it opens the paragraph,
keeps its `\parindent` and leaves `\hmode`, which is the branch the macro
takes). Each of them is at a vertical-mode position (after
`\end{equation}` / `\end{enumerate}` / a heading) where the mark would
otherwise render as a block, and each fails a gate:

| original line → now | gate that keeps it inline |
|---|---|
| 667 → 806 | gate 3: `r ≥ 1` — `in~\cite{CW6}` follows the mark |
| 947 → 1080 | gate 1 (absolute): `k = 1` |
| 1051 → 1184, 1449 → 1584, 1842 → 1972 | gate 2: `L = 29`, `28`, `22` — all below 35 |
| 1342 → 1475, 1639 → 1770, 1791 → 1921, 1821 → 1951, 2030 → 2159, 2058 → 2187, 2130 → 2259, 2164 → 2293, 2190 → 2319, 2217 → 2346, 2238 → 2366, 2277 → 2405, 2305 → 2433 | gate 3 (absolute): `r ≥ 1` — the retired `L`/`R` clause or a trailing clause still follows the mark |

Original line 1113 (now 1245) was given a `\leavevmode` in error — it sits
mid-paragraph, not at a paragraph head — and the prefix was removed again;
it is counted with the marks that kept their position.

The other 51 marks (50 delivered sites plus the gloss example) were already
mid-paragraph (`\hmode`) and kept their position exactly; no site other than
the two in the first table was moved.

### 4.2 Wording — the retired classes

- **`L`, 24 sites**: the mark deleted; the scope phrase kept as prose and
  completed into a clause (`the prism is from the literature.`,
  `the AF and Morita statements are from the literature.`, …) or left to the
  citation that is already there (`For the rule of~\cite{Witten2004};`,
  `the algebra is that of~\cite{TaylorZhu2024,BBHKMS2024}.`). No citation was
  invented anywhere.
- **`R`, 41 non-gloss sites**: the mark deleted; `a reading` / `A reading.`
  written where the sentence lacked the word, and the grammar repaired where
  the mark was the predicate.

### 4.3 Unresolved attribution — 2 sites (left as prose, listed here)

| site | what it claims | what was done |
|---|---|---|
| `main.tex:1921` (was 1791) | `\tier{L} for the double copy and the cohomology` | mark deleted, claim kept as prose: `… \witness[…]{P}; the double copy and the cohomology are from the literature; …`. The proposition (1768–1793) contains **no `\cite` at all**, so no source could be attached without inventing one. |
| `main.tex:2187` (was 2058) | `\tier{L} for~\eqref{eq:m-hodges}` | mark deleted, claim kept as prose: `… \witness[…]{P}; the flat distance is that of~\eqref{eq:m-hodges}.` The proposition (2043–2059) contains **no `\cite` at all**; `Hodges` is named in the item above but never cited in the paragraph. |

Both are candidates for the author to source; nothing was guessed for them.

## 5. Gates, as measured

| gate | result |
|---|---|
| `pnpm run build` | **exit 0** (67 pages, `build/document-v0.1.0.pdf`) |
| `pnpm run validate` | see §5.1 |
| `pnpm run counts` → `pnpm run counts:check` | regenerated, **exit 0** (`testref.occurrences=191`, `testref.distinct=185`, `images.files=15`) |
| `pnpm run witness:inventory` → `pnpm run inventory:check` | regenerated, **exit 0** — 71 marks, 2 own-line / 69 inline |
| `grep -c '\tier{' main.tex` | **0** |
| `grep -c '\\tier' main.tex` | **8** — every one is a line of the adopted 05-kkgt block's `\tierids` helper; `05-kkgt/main.tex` measures the same 8. The gate as written (`\\tier` = 0) is unreachable while the block is adopted byte-identically, because `\tierids` is part of it and the contract names it (§6.7); the mark gate (`\tier{` = 0) holds. |
| `\cite` token inside a `\witness[…]` argument | **0** (`grep -E '\\witness\[[^]]*\\cite'` → no match; the inventory's citation-key lint reports **0 failures**) |
| marks in `\caption{…}` | **0** |
| own-line vs inline, census | 2 own-line (the two §4.1 blocks) / 69 inline — matches the placement decisions |
| PDF opens, page 1 | `pdftotext -f 1 -l 1 …` → `THE HOLOGRAPHIC CELESTIAL PALACE …` ✓; 64 `P[…]` marks extract from the text, one per bracketed mark |
| `\Lean` uses | 0 |

### 5.1 `pnpm run validate` — **exit 0**

The chain passes `selfcitations:check`, `parity`, `counts:check`,
`inventory:check`, `manifest:check`, `csl:check`, `type-check` and
`test:build` (34/34 node tests), then its last step `verify:py`
(`uv run pytest tests/ -q -m 'not slow'`), which the concurrent wave added
to `verify` during this migration: **319 passed, 1 warning, 800.41 s**.
`validate exit=0`.

## 6. Notes

- The wave's own edits were made with the repository tools; an
  `execute_code` script that would have applied all 130 substitutions at
  once was refused pending a consent that never arrived, so the same
  substitutions were applied one `patch` at a time and each was checked
  against its diff.
- `docs/reports/README.md` indexes the reports of this repository; it is
  outside this wave's write scope, so this report is **not** added to it —
  the index needs one line.
- The build regenerated `build/document-v0.1.0.pdf` and `checksums.txt`
  (both tracked); that is the effect of running the required
  `pnpm run build`, not a hand edit.
- Not touched: `reproduce_hcp_v1.py`, `tests/`, `pyproject.toml`,
  `package.json`, `uv.lock` (the concurrent wave's).
