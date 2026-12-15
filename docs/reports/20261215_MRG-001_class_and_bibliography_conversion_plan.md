# Conversion of the delivered `article` manuscript to the family's `amsart` and biblatex shape

| Field | Value |
|---|---|
| **id** | `MRG-001` |
| **title** | Plan for the class and bibliography conversion of `main.tex` |
| **status** | plan — nothing applied |
| **date** | 2026-12-15 |
| **version** | 1.0 |

The plan is written before `main.tex` is converted: the wave is judged
against the zones below. The received file's history is the scaffold's
(received → layout → frontmatter commits), so the diff degenerates to
*current state → family target* and is stated as such.

## Target

`main.tex` in the family's `amsart` shape — the siblings' current
preambles are the target, `08-sp-clock` being the freshest converted
copy — every citation coming out of `citation.csl.json` (178 records,
three passes recorded in `CIT-001`), and `pnpm run build` plus
`pnpm run validate` exiting 0.

## Order of operations

1. **Class and packages.** `\pdfoutput=1`,
   `\documentclass[11pt,reqno]{amsart}` in place of `article`; keep the
   author's `inputenc`/`fontenc`, `geometry` margin (`margin=1in`) and
   the used package set (`amsmath,amssymb,amsthm`, `mathtools`,
   `graphicx`, `float` — two `figure[H]` sites); adopt the family
   preamble's `lmodern`, `\DeclareUnicodeCharacter{2212}{-}` (biber
   passes a title's superscript minus as U+2212), `xcolor`,
   `hyphenat[htt]` and `\emergencystretch=3em`; `hyperref` with the
   family's `colorlinks` black; drop `placeins` (no `\FloatBarrier` in
   the body) and the unused `\placeholder` macro.
2. **biblatex contract.** The family line verbatim —
   `\usepackage[backend=biber,style=numeric,sorting=nyt,giveninits=true,doi=true,url=true,isbn=false]{biblatex}`
   — plus `\addbibresource{src/bibliography.bib}` and the
   `\AtEveryBibitem` URL clearance; `src/bibliography.bib` is generated
   by the sync from the committed `citation.csl.json`.
3. **Title and date.** Short title for the running head
   (`\title[The holographic celestial palace]{…}`); `\large` dropped
   (family precedent in the 08 conversion), the author's `\textbf`
   emphasis and `\\[4pt]` break kept; no `\thanks` DOI until the first
   deposit mints one;
   `\renewcommand{\datename}{\textbf{Received:}}` so the page-1
   footnote reads `Received: December 14, 2026; Last modified:
   \builddate; Version: \texttt{v0.1.0}` — the selfcite markers and the
   token's `\texttt{…}` stay exactly as committed (the received date is
   the round's delivery date, set canonically by the first deposit).
4. **Byline.** One `\author[…]` + `\address` (+ `\email`) per author in
   the manuscript's own order (J. A. González García, V. M. González
   García, I. M. Dressler Pérez, L. M. García Ordóñez); the delivered
   block declares no addresses, so the canonical family blocks are added
   from the siblings' roster (the three institutional e-mails with the
   first author, the independent author with her own) and reported as an
   addition. Addresses print at the END of the document (amsart's
   `\enddoc@text`) — family convention, not moved to page 1.
5. **Abstract and keywords before `\maketitle`** (amsart requires it;
   today they follow it at lines 65–88); the local `\keywords` macro is
   retired (amsart provides the command), `metadata.keywordsPrinted`
   keeps its body — the printed bytes do not move, so `keywords-parity`
   keeps passing against amsart's own `\keywords` — and the stray period
   after the call is dropped (amsart prints its own heading, so the line
   ends at `}`).
6. **Bibliography.** Delete the `thebibliography` block (lines
   2877–3200, 178 `\bibitem`) and put `\printbibliography` in its
   place — the step that makes the port compliant: no citation may come
   from a hand-written `\bibitem`. **No `\nocite`**: all 178 entries are
   cited once the optional-argument `\cite` forms are counted (the
   earlier "3 uncited" was the bare-form count, withdrawn in SCF-001).
7. **Gates.** `pnpm run build` exit 0 — the sync then writes
   `.zenodo.json`, regenerates `CITATION.cff` with its references block
   and `src/bibliography.bib`, and compiles
   `build/document-v0.1.0.pdf`; no `Float too large` in the log; page 1
   starts with the title; the last page lists every `\email` exactly
   once; `grep -c '\\entry{' build/main.bbl` = 178;
   `grep -c 'Citation .* undefined' build/main.log` = 0; a second build
   leaves `git status --porcelain` empty; `pnpm run validate` exit 0 —
   its `manifest:check` turns green with `.zenodo.json`, closing the
   last scaffold-red gate; `pdftotext -f 1 -l 1` reads
   `Received ≤ Last modified`; the rendered references come out
   alphabetical (first entries compared, not assumed); every record DOI
   prints exactly once (the `pdftotext` normalisation of the citation
   pipeline applies).

## Zones the conversion must NOT touch

- Any sentence of the body, displayed equation, proposition, proof,
  imported statement or remark: the conversion is frontmatter, preamble
  and bibliography only.
- The witness layer — the 137 `\tier` marks, the six `\Lean{…}` sites
  and the macros that serve them (`\tier`, `\Lean`) are not retyped; the
  witness wave owns them.
- The cited keys: renaming a `\cite` key is a manuscript-wide change
  and is out of scope.
- `citation.csl.json` — committed and audited by the three-pass wave;
  not part of this conversion.
- The numbers of `docs/counts.md` beyond what the class itself moves
  (section counts change with the class; the regions table is
  regenerated, never hand-edited).

## Defects already known from the siblings' conversions

- A stray period above the title: `\keywords{...}.` typesets the period
  where it stands — amsart prints its own heading, so the line ends at
  `}`.
- Missing author e-mails → bare address blocks on the last page; verify
  with `pdftotext -f <last> -l <last>`.
- `Misplaced alignment &`-class failures come from a `longtable`
  surviving the class change with the wrong column spec. Measured on
  this manuscript: no `longtable`, no `table` environment, no `booktabs`
  rule, no `multicolumn` (0 of each), so that defect class cannot arise
  here; the float path is the one to watch — two `figure[H]` sites,
  `float` kept, `Float too large` checked in the log.
- The delivered title wraps as `\textbf{…}\\[4pt]\large …`; the wave
  keeps the author's emphasis and the line break, drops only `\large`,
  and adds the short title for the running head.
