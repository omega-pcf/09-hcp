# DEC-001 — open decisions of the citation layer of 09-hcp

| Field | Value |
|---|---|
| id | DEC-001 |
| Title | Five sites where the fix is the author's wording or his intended source |
| Status | rows 2 and 3 reverted (delivered text restored); rows 1, 4 and 5 pending, evidence in `CIT-002` |
| Date | 2026-12-15 |
| Version | v0.1.0 |

Scope: the citation sites a mechanical edit must not touch — each needs
either the author's intended source or his own rephrasing. `CIT-001`,
`AUD-001` and `AUD-002` carry the verification history; `CIT-002`
carries the full source traces for rows 1, 4 and 5 (verbatim quotes,
verified metadata, reuse status, ranked options). Every row states the
site, the finding and a proposed exact replacement; a checkmark in the
**Ruled** column closes a row, and the ruling commits under its own
message.

## Rows

| # | Site | Finding | Evidence | Proposed (exact text / options) | Ruled |
|---|---|---|---|---|---|
| 1 | `main.tex` ~line 996 — `…and for gravitons the subleading ones give poles at $\Delta=0$ and $\Delta=-1$~\cite{PPR2021}.` | The Snowmass white paper does not state these pole locations, so the cite asserts a content the source does not have. | Full evidence in **`CIT-002` §1**: the white paper's three pole passages (none gives the locations), the whole-document scans of `PRS2017`, Donnay–Puhm–Strominger 184 and `PRSY2019`, eight candidate sources each fetched with verbatim quotes and Crossref-verified metadata (SAGEX Chapter 11 the only one with all three values in one pole-language sentence; Donnay–Pasterski–Puhm 2020 the only one tying both values explicitly to gravity), and the corpus signal — inside this manuscript line 1336 derives the triple internally and line 1338 says *the soft theorems are from the literature* with no source named, so the intended source is not recoverable from the corpus. | `CIT-002` §1 ranked: (1) SAGEX Ch. 11 (new record), (2) Donnay–Pasterski–Puhm 2020 (new record), (3) reuse `AMS2022` (the tower Δ = 2, 1, 0, −1), (4) reuse `Pasterski2023` (residues at Δ = 1, 0, −1, −2), (5) drop the cite or reword to what `PPR2021` says. | ☐ |
| 2 | `main.tex` ~line 2608 — `In Scholze's image a diamond is known through the beams that enter and leave it~\cite{Scholze2014}.` | Rewritten on 2026-12-15 on pass 3's finding that the notes contain no beams — **that premise was refuted the same day**. | `AUD-002` obtained the version **the record itself names** (J. Weinstein's hosted draft, "Last updated on 29 Jan. 2015"): its **Figure 3 caption states the beams verbatim** — "The incoming light beam represents a morphism hY → D from a representable object. The outgoing light beam represents the pullback … If Y is a geometric point, then Y′ is a profinite union of copies of Y." Pass 3 had fetched a different, undated Rochester draft. The delivered attribution is true. | The delivered sentence was **restored byte-for-byte**; the record now carries the URL of the draft that proves it (`AUD-002`). | ☑ reverted 2026-12-15 |
| 3 | `main.tex` ~line 2899 — the `where`-clause of the Scholze illustration | Same reversal as row 2: the split rewrite rested on the refuted premise. | Same evidence as row 2; additionally `ScholzeWeinstein2020` is now CONFIRMED (Princeton 2020, full text from Scholze's own page, Figure 9.1 caption carries the diamond/impurity/profinitely-many-copies reading). | The delivered sentence was **restored byte-for-byte**. | ☑ reverted 2026-12-15 |
| 4 | `main.tex` ~line 1925, proposition `prop:r5-googly` — `… the double copy and the cohomology are from the literature;` | The retired `L` mark covered two sub-claims and the proposition contains no `\cite` at all. | **`CIT-002` §2**: the manuscript's own line 931 attributes the identical double-copy wording to `BCJ` (Crossref-verified, reuse); the cohomology is genuinely ambiguous among three reuse records — `Penrose1976` (the author's precedent at lines 710–714; full text paywalled, Serre coverage unverified), `ADM2017` (fetched: normal bundle O(1)⊕O(1), h⁰(N)=4, H¹(L,O(−2)); no *Serre*), `Witten2004` (fetched: O(−4) canonical, sheaf cohomology O(−2h−2); not the line's Serre duality). | Primary: `the double copy~\cite{BCJ} and the cohomology~\cite{Penrose1976} are from the literature`; variants A/B add `ADM2017` / `Witten2004`; alternate placement puts `~\cite{BCJ}` on the double-copy clause of item 1. | ☐ |
| 5 | `main.tex` ~line 2191, proposition `prop:r6-reading` — `… the flat distance is that of~\eqref{eq:m-hodges}.` | The retired `L` mark cited the equation; the proposition contains no `\cite` at all. | **`CIT-002` §3**: single candidate, high confidence — `Hodges2013` (reuse). The equation's definition site already cites it (lines 1021, 1029); *Hodges* appears in the manuscript only through it; and the equation is in the source verbatim (arXiv:0905.1473, JHEP 05 (2013) 135, Crossref-verified). | Primary: `the flat distance is that of~\eqref{eq:m-hodges}~\cite{Hodges2013}.`; alternate: put the cite on the item that names Hodges (~line 2189). | ☐ |

## Ruled

- **Rows 2 and 3 — reverted 2026-12-15.** The approved rewrites of
  earlier that day were applied (`e4af521`) and then withdrawn: `AUD-002`
  fetched the record's own version of the notes and its Figure 3 states
  the beams verbatim, so the delivered attribution was true and the
  rewrites had made the manuscript say something false. Both sentences
  are restored byte-for-byte; no residue of the rewrites remains in
  `main.tex`.

## Notes

- Rows 1, 4 and 5 carry their full evidence in `CIT-002`; nothing in
  the manuscript changes for them until they are ruled.
- The wave's unverifiable rows are closed by `AUD-002` (7 remain
  documented-unverifiable, 2 expected); they are not decisions.
