# AUD-002 — the owed extra pass over the unverifiable rows

| Field | Value |
|---|---|
| id | AUD-002 |
| Title | The browser-path pass over the 18 unverifiable rows of the citation wave |
| Status | applied |
| Date | 2026-12-15 |
| Version | 1.0 |

Scope: the pass `AUD-001` owed *before publication* — the same rows,
the same authorities plus the browser path. It edited `citation.csl.json`
only where hard evidence supported it (5 edits, validator green at
177 items / 0 errors after them), and it **refuted the premise of the
two `DEC-001` rewrites that had been applied earlier the same day**
(the reversal is recorded there and below).

## Verdicts

| Row | Verdict | Authority |
|---|---|---|
| `Penrose2015` | metadata confirmed · **Buckingham Palace site SETTLED** · Schücking-guidance site stays unverifiable | the article's own naming sentence quoted verbatim (Woit's page quoting the paper: "The majestic ambiance of the unusual location (Buckingham Palace)…"); Penrose's own Oxford slides for the Schücking account; the Royal Society full text stays paywalled |
| `BraginskyThorne1987` | metadata confirmed (Crossref + INIS/IAEA) · the formula site stays unverifiable | second-hand quote of the same functional form in arXiv:0909.0742 §2.1; the Nature letter's full text stays closed |
| `ScholzeWeinstein2020` | **CONFIRMED** | Crossref `10.23943/princeton/9780691202082.001.0001` — *Berkeley Lectures on p-adic Geometry*, Princeton 2020; full text from Scholze's own page; **Figure 9.1 caption** carries the diamond/impurity/profinitely-many-copies reading the manuscript invokes |
| `Scholze2014` | **ENRICHED** | the record's own version obtained: J. Weinstein's hosted draft (Boston University), first page "Last updated on 29 Jan. 2015" — **its Figure 3 caption states the beams**: "The incoming light beam represents a morphism hY → D from a representable object. The outgoing light beam represents the pullback … If Y is a geometric point, then Y′ is a profinite union of copies of Y." URL field added, note rewritten |
| `Poncelet1822`, `Desargues1639`, `Euclid`, `Pacioli1509`, `Vignola1562`, `Monge1799`, `Huygens1673`, `Huygens1690`, `Argand1806` | CONFIRMED (details in the row table below) | BnF catalogue arks, Soane/BAL, Gallica scan; residual gaps: Euclid's source edition, Vignola's printer/place, Argand's Paris imprint |
| `Boethius`, `Alberti1435`, `Alberti1452` | ENRICHED | earliest printed editions located (BnF arks) and recorded in the notes |
| `LAW`, `HCPcode` | expected-unverifiable, notes confirmed accurate | in-preparation manuscript; this repository's deposit is minted only at release (Zenodo and DataCite both return 0 today) |

## The reversal this pass forced

Pass 3 had judged the delivered Scholze attribution **wrong** — "no
`beam` and no `light` anywhere" — from the Rochester mirror's undated
draft, and `DEC-001` rows 2–3 were rewritten on that basis and applied
(`e4af521`). This pass obtained the version **the record itself names**
(29 January 2015, hosted by J. Weinstein) and its Figure 3 caption
states the incoming/outgoing light beams and the profinite reading
verbatim. The delivered sentences were therefore true all along: both
rewrites were **reverted byte-for-byte** and `DEC-001` rows 2–3 close
as *delivered text restored*. The lesson for the family: an unverifiable
row's draft must be the record's named version before a claim about its
content is trusted.

## Rows that remain unverifiable (7 + 2 expected)

`Penrose2015` (Schücking site only — corroborated first-hand by
Penrose's slides and by `Penrose1987`, not by the cited work itself),
`BraginskyThorne1987` (the coefficient of the formula), `Argand1806`
(the Paris imprint), `Vignola1562` (printer/place), `Euclid` (source
edition), `LAW`, `HCPcode` (both expected). Each keeps its delivered
metadata and an honest note; none was guessed.

## Gates

| Gate | Result |
|---|---|
| `csl-validate --strict` after the 5 edits | 177 items, 0 errors, 0 warnings |
| Edits touching anything else | none — `main.tex`, `docs/` untouched by this pass |

## Related documents

- `docs/reports/20261215_AUD-001_three_pass_verification_of_the_citation_layer.md` — the pass that owed this one.
- `docs/reports/20261215_DEC-001_open_decisions.md` — rows 2–3 reversed here; row 1 carries `CIT-002`.
- `docs/reports/20261215_CIT-002_source_traces_for_open_attributions.md` — the two source traces this same batch returned.
