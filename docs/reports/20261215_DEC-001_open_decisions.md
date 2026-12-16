# DEC-001 — open decisions of the citation layer of 09-hcp

| Field | Value |
|---|---|
| id | DEC-001 |
| Title | Three sites where the fix is the author's wording or his intended source |
| Status | rows 2 and 3 applied 2026-12-15 (approved text); row 1 in deep trace |
| Date | 2026-12-15 |
| Version | v0.1.0 |

Scope: the three `WRONG` rows of the citation wave's pass 3 that a
mechanical edit must not touch — each needs either the author's intended
source or his own rephrasing. `CIT-001` and `AUD-001` carry the evidence
in full; every row below states the site, the finding, and a proposed
exact replacement for the author to rule on. A checkmark in the **Ruled**
column closes a row; the ruling commits under its own message.

## Rows

| # | Site | Finding | Evidence | Proposed (exact text / options) | Ruled |
|---|---|---|---|---|---|
| 1 | `main.tex` line 837 — `…and for gravitons the subleading ones give poles at $\Delta=0$ and $\Delta=-1$~\cite{PPR2021}.` | The Snowmass white paper does not state these pole locations, so the cite asserts a content the source does not have. | The white paper (arXiv:2111.11392) was fetched in full: its three pole passages are the general "residues of simple poles in the corresponding external dimension $\Delta$" sentence, a soft-photon $\Delta=1$ sentence, and a discussion of poles along an integration contour — none gives $\Delta=0$ or $\Delta=-1$ for gravitons. The claim itself is standard (reviews give the leading/subleading soft graviton theorems at $\Delta=1$ and $\Delta=0$ and the sub-subleading at $\Delta=-1$). Two further candidates were checked and do not state it either: `PRS2017` (gauge theory only) and Donnay–Puhm–Strominger, *Conformally soft photons and gravitons* (JHEP 01 (2019) 184, two focused fetches). | Options: **(a)** name the source you intended — a record is added and the cite retargeted; **(b)** drop the cite: the claim is field-standard and the clause reads without it; **(c)** reword the clause to what `PPR2021` does say (the residues-of-poles framing) and keep it there. | ☐ |
| 2 | `main.tex` line 2458 — `In Scholze's image a diamond is known through the beams that enter and leave it~\cite{Scholze2014}.` | The beams are not in Scholze's image; the sentence attributes the manuscript's own figure to the notes. | The only obtainable rendering of the notes (Rochester mirror, 198 pp., revised Fall 2014, fetched in full) contains no "beam" and no "light" anywhere; its Figure 3 (p. 60) is the wireframe gem with the impurity/reflections caption — confirmed visually at 110/200 dpi. The beams enter and leave the diamond in this manuscript's own `fig_diamond`. | Replacement: `In the image of Figure~\ref{fig:diamond} a diamond is known through the beams that enter and leave it.` (no cite — the figure is the manuscript's own) — or your own wording that keeps Scholze's name only for what his notes carry. | ☑ applied 2026-12-15 |
| 3 | `main.tex` line 2748 — `It follows the illustration of a diamond in Scholze's lectures~\cite{Scholze2014,ScholzeWeinstein2020}, where an incoming beam of light represents a map to the diamond and an outgoing beam its pullback, which over a geometric point is a profinite union of copies of that point.` | The `where`-clause attributes the beams to Scholze's lectures; only the second half (the profinite copies) is his. | Same source as row 2: no beams in any obtainable draft; the notes' Figure 3 caption reads (verbatim) "Here the geometric point is a profinite union of copies of itself" — so the profinite reading *is* Scholze's, and the beam reading is the manuscript's. `ScholzeWeinstein2020`'s full text was not obtainable in this pass (listed unverifiable in `AUD-001`). | Split proposal: keep the cite on the illustration — `It follows the illustration of a diamond in Scholze's lectures~\cite{Scholze2014,ScholzeWeinstein2020}, whose figure reads the geometric point as a profinite union of copies of itself; in this manuscript an incoming beam of light represents a map to the diamond and an outgoing beam its pullback.` — or your own wording of the same split. | ☑ applied 2026-12-15 |

## Ruled

_None ruled yet._

## Notes

- Rows 1–3 are the pass-3 `WRONG` rows that were **not** corrected in
  `a8f9ee6` (that commit fixed `MonteiroOConnell2011` and `CFKP1997`);
  nothing in the manuscript changes for these sites until a row is ruled.
- The unverifiable rows of the wave (`Penrose2015`, `BraginskyThorne1987`,
  `ScholzeWeinstein2020`, `HCPcode`, the pre-DOI classics) are not
  decisions and live in `AUD-001`, with the further pass owed at merge
  close.
