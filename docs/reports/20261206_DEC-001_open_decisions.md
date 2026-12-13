# DEC-001 — decisions that belong to the principal author

| Field | Value |
|---|---|
| **id** | `DEC-001` |
| **title** | Decisions that belong to the principal author: the citation provenance of one quotation and two DOI conflicts |
| **status** | all three rows resolved 2026-12-06 |
| **date** | 2026-12-06 |
| **version** | 1.0 |

One row per question, the evidence already exhausted, the recommendation
stated as a recommendation. Nothing in this document has been applied.

| # | Question | Evidence | Recommendation |
|---|---|---|---|
| 1 | Which source should carry the Penrose quotation of the Introduction, and at which site? | [`AUD-001`](20261206_AUD-001_four_pass_verification_of_the_citation_layer.md): the four clauses occur nowhere in the cited Nobel Lecture (seven whole-file probes, 0 hits; printed p. 82 = PDF p. 25 carries only the two-formulae material and *"any stable massive particle is, in effect, a perfect clock!"*); the wording is Penrose's on the **Lex Fridman Podcast #85**, 31 March 2020, **01:16:34–01:17:43** ("beautiful clocks" at 01:17:21), confirmed on two transcripts | **Option 1** — **applied 2026-12-06** (`fix(paper)`, `fix(citation)`): the lecture keeps the sentence its own page supports, the tail moved to the podcast, one bibitem and one record added |
| 2 | Add `10.4324/9780203090732` to `bhaskar2008`? | `06-law-instrument`'s verified report rejects it: the Crossref deposit is `issued 2013-01-28` (later Routledge e-book) against the cited 2008 reissue; pass A accepted it on the landing page, which describes the work rather than the deposit | **Yes — applied 2026-12-06** (`fix(citation): settle the two DOI conflicts with the register`): the authority pass resolved the mismatch as the same 2008 first edition with a 2013 e-book publication date (T&F landing page: “First Published 2008, eBook Published 27 January 2013”), so the DOI was added with that reasoning in the note; no print-edition DOI exists |
| 3 | Add `10.3792/chmm/1424377201` to `boecio`? | `06-law-instrument` rejects it under its key `boethius1867`: the container is the Cornell University Library digital reprint, a later deposit of a different artefact, even though the register preserves the 1867 Teubner imprint | **No — upheld 2026-12-06** (`fix(citation): settle the two DOI conflicts with the register`): the only Crossref record is the Cornell/Project Euclid digitized facsimile (deposit created 2020-11-01) and DataCite holds only other witnesses, so the 1867 original has no DOI; the evidence now lives in the record's note |

## Question 1 in full

**Current text** (`main.tex`, Introduction — verbatim):

> If you have a massive particle, that particle is a clock, with a very precise frequency. If you have mass, you have beautiful clocks. If you do not have mass, you do not have rulers, and without rulers we have no scale \cite[p.~82]{penrose2020}.

**Option 1 — split the attribution (recommended).** The lecture keeps the
sentence its own page supports; the tail moves to the podcast:

> Put together, mass and frequency are equivalent: an absolutely basic physical principle \cite[p.~82]{penrose2020}. If you have a massive particle, that particle is a clock, with a very precise frequency. If you have mass, you have beautiful clocks. If you do not have mass, you do not have rulers, and without rulers we have no scale \cite[01:16:34--01:17:43]{penroselexfridman2020}.

with the new bibliography entry:

> \bibitem{penroselexfridman2020} R. Penrose, ``Roger Penrose: Physics of Consciousness and the Infinite Universe,'' \emph{Lex Fridman Podcast}, ep.~85 (31 March 2020), \url{https://lexfridman.com/roger-penrose/}.

**Option 2 — single re-cite.** The whole passage moves to the podcast and
`\cite[p.~82]{penrose2020}` leaves the site. The lecture then has no use
left in the manuscript, so its bibitem and record would have to go with it —
which loses the source of the two-formulae material the passage paraphrases.
Not recommended.

Either option adds one bibitem and one record together, so the invariant the
build and `CIT-001` rest on (record ids = `\bibitem` keys = distinct `\cite`
keys) is kept: 179 → 180.
