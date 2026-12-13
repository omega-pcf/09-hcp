# AUD-001 — the four-pass verification of the citation layer

| Field | Value |
|---|---|
| **id** | `AUD-001` |
| **title** | The four-pass verification of the citation layer: missing DOIs, double-check of the changed records, citation-to-manuscript correspondence |
| **status** | applied |
| **date** | 2026-12-06 |
| **version** | 1.0 |

Scope: the audit ordered after the complete provenance landed — four
independent passes over `citation.csl.json` and `main.tex`, plus a fifth pass
that settled the provenance of the one quotation the correspondence audit
flagged. Nothing outside the citation layer was touched; the manuscript was
read-only throughout.

## The passes

| pass | subject | keys | result |
|---|---|---:|---|
| A | records carrying no DOI — does one exist at the registers? | 79 | 12 found, 67 confirmed absent |
| B | the records this repository's own waves had changed | 15 | 14 CONFIRMED, 1 WRONG (`manin2008`) |
| C1 | citation-to-manuscript correspondence, first half | 90 | 90 MATCH |
| C2 | citation-to-manuscript correspondence, second half | 89 | 88 MATCH, 1 MISMATCH (`penrose2020`) |
| P | provenance of the flagged quotation | 1 | settled: a different source |

Method for A and B: Crossref (`api.crossref.org`) and DataCite
(`api.datacite.org`) through the donsetch MCP, with the bladebro MCP as an
second path, plus doi.org handle resolution and publisher landing pages. A DOI
was accepted only when it resolves to the same work — title, authors, venue,
year; a deposit whose metadata differs from the citation (another edition,
another year, a later e-book) is rejected, and every rejection carries its
query in the evidence file.

## What changed

**Ten DOIs added** (`fix(citation): add the ten DOIs the authority pass found,
restore manin2008's`, then `chore(build): regenerate the artifacts after the
DOI additions`): `archer1998` (10.4324/9781315008592), `aristotelesfisica`
(10.1093/actrade/9780198720683.book.1), `burdick2012`
(10.7551/mitpress/9248.001.0001), `caramello2017`
(10.1093/oso/9780198758914.001.0001), `crowther2014`
(10.48550/arXiv.1410.0345), `heydeman2016` (10.48550/arXiv.1605.07639),
`maclane1971` (10.1007/978-1-4612-9839-7), `newton1704`
(10.5479/sil.302475.39088000644674), `vitruvio` (10.1515/9783111327549), and
`manin2008` restored.

**One previous change refuted and reverted:** `manin2008`'s DOI
(10.48550/arXiv.0809.1564) had been dropped with the reason "HTTP 404 in
Crossref". The double-check refuted it: `10.48550` is a DataCite prefix, not a
Crossref one, so the query was aimed at the wrong register — the DOI is
registered and resolves to the same work at `api.datacite.org/dois/…` and at
the doi.org handle, both quoted in the evidence. The record's note, which
recorded the drop, was rewritten.

**Two of the twelve deliberately not applied**, because the family's own
verified report rejects exactly those two artefacts — carried to
[`DEC-001`](20261206_DEC-001_open_decisions.md) rather than settled against
the precedent:

| key | DOI | why held |
|---|---|---|
| `bhaskar2008` | 10.4324/9780203090732 | `06-law-instrument` rejected it: the Crossref deposit is `issued 2013-01-28` (a later Routledge e-book) against the cited 2008 reissue. Pass A accepted it on the Taylor & Francis landing page, which advertises the 1998/2008 first edition — the landing page describes the work, the deposit describes the artefact. |
| `boecio` | 10.3792/chmm/1424377201 | `06-law-instrument` rejected it (under its key `boethius1867`) as the Cornell University Library digital reprint of the 1867 Teubner text — a later deposit of a different artefact, even though the register preserves the 1867 imprint. |

## The correspondence audit

179 keys, every use of every `\cite` read with its surrounding paragraph,
the claim each citation backs stated, and the record compared against the
invoked work. **178 MATCH.** One MISMATCH:

### `penrose2020` — the quotation is not in the cited source

The manuscript's Introduction attributes to Penrose, with `\cite[p.~82]`,
the passage "If you have mass, you have beautiful clocks. If you do not have
mass, you do not have rulers, and without rulers we have no scale".

Settled by a dedicated pass (`penrose_quote.md`, its probes and URLs quoted
here):

- The cited Nobel Lecture was downloaded from the bibitem's own URL (38
  pages; printed p. 82 = PDF p. 25). Seven whole-file probes — `ruler`,
  `beautiful`, `If you have mass`, `if we have mass`, `have clocks`,
  `no scale`, `perfect clock` — return **0 hits for every clause** except
  `perfect clock`, which occurs exactly once, on printed p. 82: *"any stable
  massive particle is, in effect, a perfect clock!"*
- Printed p. 82 does carry the other half of the passage the manuscript
  builds on — the two formulae, energy–mass and energy–frequency
  equivalence, and "mass and frequency are equivalent … any stable massive
  particle is, in effect, a perfect clock!"
- The four flagged clauses come from **Roger Penrose on the Lex Fridman
  Podcast, episode #85, "Roger Penrose: Physics of Consciousness and the
  Infinite Universe", published 31 March 2020**, at timestamps
  **01:16:34–01:17:43** ("If you have mass, you have beautiful clocks" at
  **01:17:21**), confirmed on two independent transcripts
  (`lexfridman.com/roger-penrose/`, HappyScribe full transcript, YouTube
  `Y3VBCWIDEzk`). The manuscript's intervening sentences track the same
  segment (01:16:34–01:17:11).
- Corroborating but not the wording's source: Closer To Truth and IAI
  interviews carry the same idea in different words; the Nobel Prize
  interview carries it too ("if you don't have any mass … you don't have any
  way of scaling the size of the universe"), without "beautiful clocks" or
  "rulers".

The correction itself is the author's call (which site keeps which source),
so it is packaged as
[`DEC-001`](20261206_DEC-001_open_decisions.md) with the replacement text
verbatim, and no manuscript line was touched.

## Evidence

The five evidence tables of the passes are the source of this report: pass A
(`nodoi_wA.md`, 79 rows with the query that settled each), pass B
(`doublecheck_wB_evidence.md`, 15 rows), passes C1/C2 (`context_wC1.md`,
`context_wC2.md`, one row per key with the quoted location), pass P
(`penrose_quote.md`, the probes, the page text and the transcript segment).
They are held outside the tree with the rest of the session's working
material; this report carries their findings.

## Gates after the wave

```
$ pnpm run csl:check
[csl] citation.csl.json: 179 items — 0 error(s), 0 warning(s) ✓
$ pnpm run validate        → VALIDATE_EXIT=0
$ pnpm run build           → BUILD_EXIT=0 (artifacts regenerated with the new records)
```
