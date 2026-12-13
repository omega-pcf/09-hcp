# CIT-001 — the 179 reference records and their verification

| Field | Value |
|---|---|
| **id** | `CIT-001` |
| **title** | The 179 reference records of `citation.csl.json` and their per-row verification |
| **status** | applied |
| **date** | 2026-12-05 |
| **version** | 1.0 |

Scope: the citation source of this repository, one record per `\bibitem` of
`main.tex` (179), authored from the bibitem text and confirmed row by row
through the donsetch MCP. The records landed in `feat(citations): add the 179
manuscript references`, the seven DOIs of the dedicated gap pass in
`fix(citation): add and restore the seven DOIs of the gap check`, and the
regenerated `src/bibliography.bib`, `references:` of `CITATION.cff`,
`.zenodo.json` and PDF in `chore(build): generate the v0.1.0 artifacts`.
Nothing outside `citation.csl.json` was authored by this wave.

## Method

- No parser converts `thebibliography` into CSL: every record was written by
  hand from its `\bibitem`, and the fetch confirms what the hand proposes.
- Before authoring, the family's own `citation.csl.json` files were searched
  for the same work (title and DOI, not only the cite key). Where a sibling
  already carries a verified record of the work it was reused verbatim and
  re-keyed to this manuscript's cite key; the sibling's own verification is
  then the authority for that row.
- The remaining records were authored from the bibitem and confirmed per row:
  a DOI present in the bibitem is fetched at `api.crossref.org/works/<DOI>`
  and kept only when title, authors, venue and year match; a row without one
  goes through the Crossref bibliographic query, then the DOI handle at
  doi.org, then the publisher or arXiv. arXiv (`10.48550/…`) and Zenodo
  (`10.5281/…`) identifiers resolve through DataCite, their register.
- A DOI is added only when it resolves and matches the same work; none was
  invented. A DOI that resolves to a different artefact — another venue,
  another year, a later e-book deposit, a database entry — is rejected and
  the reason recorded in the row.
- `type` follows the CSL 1.0.2 enum only: a preprint or working paper posted
  to a repository is `article` with the repository as its `container-title`;
  an in-preparation work of the program is `manuscript`; `posted-content` is
  Crossref vocabulary and fails the schema validator as an error.
- Titles stay in their original language, diacritics included; a title is
  never translated and never restyled.

## Execution

The 179 keys were split into four disjoint ranges and each range was given to
one worker with its own bibitem extract; a fifth worker filled the keys the
third range lost, and a sixth pass checked every record that carried no DOI.

| shard | assigned keys | keys in the final file | authored | reused | DOIs verified |
|---|---|---:|---:|---:|---:|
| 1 | `abernathy1978` … `carroll1871` | 45 | 37 | 8 | 14 Crossref + 6 outside it |
| 2 | `chakravartty2017` … `gresle2006` | 45 | 33 | 12 | 24 (23 Crossref + 1 DataCite) |
| 3 | `gubser2017` … `monge1799` | 16 of 45 | see reconciliation | see reconciliation | 28 across the fragment it delivered |
| 4 | `mueller1958` … `yavetz1998` | 44 | 30 | 14 | 20 Crossref + 1 DataCite |
| 5 (gap fill) | the 29 keys shard 3 did not deliver | 29 | 12 | 17 | 18 |
| **total** | — | **179** | **112** + 16 from shard 3 | **51** + shard 3's share | — |

### Reconciliation of shard 3

The third worker's brief carried its 45 keys explicitly, and its evidence table
states the range as *bibitem positions 91–135 in manuscript order* — a
different slicing from the alphabetical ranges of the brief. Its delivered
fragment is internally consistent (its evidence rows and its record ids agree)
but covers keys owned by shards 1, 2 and 4: 29 of its 45 records duplicated a
neighbouring range, 28 of those 29 differing in content from the owning
worker's record, and 29 of its own keys were absent from it.

Resolution: for every duplicated key the record of the worker that owned the
range was kept and the stray dropped; the 29 absent keys were authored by a
dedicated gap worker against their own bibitems. The final file therefore holds
exactly one record per `\bibitem`, in manuscript order, with no id outside the
manuscript and none missing.

## Shape of the file

179 records: 100 carry a `DOI`, 79 carry none, 63 carry a `note`, 34 carry a
`URL`. Types: 69 `article-journal`, 44 `book`, 27 `chapter`, 13 `article`,
8 `webpage`, 6 `report`, 4 `manuscript`, 4 `paper-conference`, 2 `thesis`,
1 `review`, 1 `article-magazine`.

The 60 DOIs the bibitems themselves state match their records with **zero
mismatches**; 33 further records carry a DOI the bibitem does not state, each
one confirmed at its register; 79 carry no DOI, the pre-DOI works, the
websites and the in-preparation records of the program among them.

## Where the verdicts bite

- **A wrong family DOI found and corrected (2):** `julia1990` — the family
  record's `10.1007/978-3-642-75405-0_3` resolves to Ooguri's chapter, pp.
  33–43, not to Julia's *Statistical theory of numbers*, pp. 276 ff.; the
  verified `_30` replaced it. `manin2008` — the family record's
  `10.48550/arXiv.0809.1564` returns HTTP 404 at Crossref; the record keeps
  its arXiv URL and carries no DOI.
- **DOI gap pass (15 records without one):** 6 added — `ryu2006`
  (10.1103/PhysRevLett.96.181602), `schellekens2013`
  (10.1103/RevModPhys.85.1491), `wensveen2014` (10.4324/9781315758466-25),
  `murrayvonneumann1936` (10.2307/1968693), `witten2001`
  (10.48550/arXiv.hep-th/0106109), `susskind2003`
  (10.48550/arXiv.hep-th/0302219); 1 restored — `saad2019`
  (10.48550/arXiv.1903.11115), which this repository's own file had lost and
  which four siblings carry; 8 confirmed to have no DOI anywhere — `brown2008`
  (Crossref indexes no Harvard Business Review article), `dorst2003`,
  `abernathy1978`, `schubring2001`, `jaffewitten2006` (the AMS volume is not
  registered), `sayer1981`, `farish1822`, `brenner2016` (the book's front
  matter has no chapter DOI).
- **Candidates rejected as a different work (2):** `susskind2003` —
  10.1017/CBO9781107050990.018 resolves to the 2007 Cambridge chapter, not the
  2003 arXiv preprint the bibitem cites; `farish1822` — 10.1163/… is a
  de Gruyter/Brill *dataset* entry with no author and no year, not the 1822
  *Transactions* article.
- **Titles that follow the publisher over the bibitem (2):**
  `giddingsstrominger1989` — Crossref deposits *Baby universe, third
  quantization…* (singular) while the bibitem prints *Baby universes*;
  `goodong2015` — Crossref deposits *Are black holes springlike?* while the
  bibitem prints *Are black holes springy?*. Both records keep the deposited
  title; the bibitem wording is untouched, being the author's text.
- **Records adjusted for the CFF reference block (4):** a `publisher-place`
  without a publisher serialises as an empty `publisher:` entity and fails
  `CITATION.cff` validation. `niceron1638`, `desargues1639` and `bushnell2013`
  moved the place into an honest `note`; `cie1976` gained the issuer its own
  bibitem names (Commission Internationale de l'Éclairage). No sibling
  carries this combination — the case was new here.
- **Sibling comparison:** of the keys this manuscript shares with
  `06-law-instrument` (31 present in both files at the time of comparison),
  17 are identical but for the `citation-key`, 14 are richer or retargeted to
  this manuscript's own bibitem, and 1 regression was found and fixed:
  `saad2019` had lost the arXiv DOI its sibling record carries.

## Gates

```
$ pnpm run csl:check
[csl] citation.csl.json: 179 items — 0 error(s), 0 warning(s) ✓
$ pnpm run validate
selfcitations:check ✓ … parity ✓ … counts:check ✓ … inventory:check ✓ …
manifest ✓ … [csl] citation.csl.json: 179 items — 0 error(s), 0 warning(s) ✓
VALIDATE_EXIT=0
$ pnpm run build
✓ citation.csl.json validated (179 items) ✓ src/bibliography.bib generated
✓ Compiled build/document-v0.1.0.pdf … ✅ Build completed successfully for v0.1.0
```

Id sets: the record ids equal the `\bibitem` keys — 179, same order, no
duplicate, none missing — and the manuscript's 179 distinct `\cite` keys are
exactly that set.

## Per-row verification (179 rows)

The rows below are the evidence tables the six passes produced, one section
per pass, in the order the keys appear in the manuscript where the pass
recorded them.


---

### Pass 1 — shard `abernathy1978` … `carroll1871` (45 keys)

### Evidence table — worker 1 fragment (45 cite keys)

- Source manuscript: `this repository/main.tex` (read-only; **no file in that repository was modified**).
- Bibitem text: `w1_bibitems.md` (worker 1 of `manifest.json`, 45 keys).
- Records: `records_w1.json` (45 CSL records, JSON array, validated against `scripts/schemas/csl-data.json` — 0 errors, 0 warnings).
- Verification date: 2026-12-05; all lookups made through the donsetch MCP (`web_fetch`).

#### Summary

| Measure | Count |
|---|---|
| Records authored from the bibitem text | 37 |
| Records reused from `06-law-instrument/citation.csl.json` (identical cite keys) | 8 (alamoudi2007, archer1988, archer1998, barthes1953, benioff1976, bhaskar2008, borger2009, caramello2017) |
| Records carrying a DOI | 19 |
| **DOIs verified against Crossref** | **14** |
| DOIs verified outside Crossref (4× DataCite for Zenodo, 1× DataCite for arXiv, 1× publisher landing page) | 6 |
| Cite keys not verifiable by any available source (no registry hit, no family record) | 21 |

Crossref-verified DOIs (14): `10.1007/978-3-319-26100-3_2`, `10.2307/1970147`, `10.1007/JHEP04(2015)163`, `10.1177/1350508407078052`, `10.3390/universe5100212`, `10.1088/1126-6708/2009/09/075`, `10.1088/1126-6708/2004/01/060`, `10.1088/1742-5468/ab02f2`, `10.1063/1.522953`, `10.1063/1.522954`, `10.1088/1126-6708/2000/06/006`, `10.1103/PhysRevD.85.045007`, `10.1007/978-3-319-26100-3_1`, `10.2307/1511637`.

Verified elsewhere (6): `10.5281/zenodo.21681394`, `10.5281/zenodo.17619486`, `10.5281/zenodo.24815812`, `10.5281/zenodo.24772101`, `10.34663/9783945561355-05`, `10.48550/arXiv.0906.3146` — each returns HTTP 404 from `api.crossref.org` because the prefix is registered with DataCite (Zenodo, arXiv) or is a non-Crossref publisher DOI (10.34663); each was confirmed at its own registry/landing page instead.

**No DOI was kept unless it resolved to the work described by the bibitem.** One wrong-target DOI was rejected: `10.1007/978-3-319-26100-3` (whole book) is not attached to `brenner2016`, which cites only the foreword.

#### Per-key evidence

| # | Cite key (CSL `id`) | Type | DOI in record | Verification (endpoint → result) | Action |
|---|---|---|---|---|---|
| 1 | `abernathy1978` | article-journal | — | Crossref bibliographic query (`?query.bibliographic=Patterns+of+industrial+innovation+Abernathy+Utterback`): no matching record in top 3; MIT Technology Review article not registered | no DOI present in bibitem; none added |
| 2 | `abrell2016` | chapter | 10.1007/978-3-319-26100-3_2 | Crossref `works/10.1007/978-3-319-26100-3_2/transform/application/x-bibtex` → HTTP 200: `@inbook{Abrell_2016, … pages={25–39}}`, Springer, ISBN 9783319261003 — title/author/pages match bibitem | DOI kept |
| 3 | `adams1960` | article-journal | 10.2307/1970147 | Crossref `works/10.2307/1970147/transform` → HTTP 200: `@article{Adams_1960, title={On the Non-Existence of Elements of Hopf Invariant One}, volume={72}, journal={The Annals of Mathematics}, year={1960}}` — match (case-only title difference) | DOI kept |
| 4 | `adh2015` | article-journal | 10.1007/JHEP04(2015)163 | Crossref bibliographic query → `10.1007/jhep04(2015)163`, title `Bulk locality and quantum error correction in AdS/CFT`, Almheiri/Dong/Harlow, JHEP 2015(4) — exact match to bibitem | DOI added (was absent) |
| 5 | `agile2001` | webpage | — | no registry record possible (movement manifesto); bibitem cites https://agilemanifesto.org only | no DOI |
| 6 | `alamoudi2007` | article-journal | 10.1177/1350508407078052 | Crossref query → `10.1177/1350508407078052`, title `Redrawing Foucault's Social Ontology`, Al-Amoudi, *Organization* 14(4) 543–563 (2007) — exact match; same DOI as the reused family record | DOI kept (reused record) |
| 7 | `alexander1964` | book | — | book, 1964 Harvard University Press; no Crossref record queried/needed (family records carry no book DOIs) | no DOI |
| 8 | `alonsoserrano2019` | article-journal | 10.3390/universe5100212 | Crossref `works/10.3390/universe5100212/transform` → HTTP 200: Alonso-Serrano & Jannes, *Universe* 5(10), 212 (2019), MDPI — match | DOI kept |
| 9 | `alpoge2026` | webpage | — | web announcement (alpo.ge/remark.pdf); not a registry object | no DOI; record title supplied editorially from the bibitem description |
| 10 | `anninos2009` | article-journal | 10.1088/1126-6708/2009/09/075 | Crossref `works/10.1088/1126-6708/2009/09/075/transform` → HTTP 200: Anninos, JHEP 2009(09) 075 — match | DOI kept |
| 11 | `antiquus2026` | webpage | — | blog post; not a registry object | no DOI |
| 12 | `archer1988` | book | — | record reused verbatim from `06-law-instrument/citation.csl.json` (same cite key); no DOI in family record | no DOI (reused) |
| 13 | `archer1998` | book | — | record reused verbatim from `06-law-instrument` (same cite key) | no DOI (reused) |
| 14 | `aristotelesfisica` | book | — | 1983 Clarendon Press translation; classical work cited by Bekker numbers, no registry object | no DOI |
| 15 | `art10` | manuscript | — | in-preparation manuscript; nothing to verify yet | no DOI |
| 16 | `art2` | manuscript | — | in-preparation manuscript | no DOI |
| 17 | `art3` | manuscript | — | in-preparation manuscript | no DOI |
| 18 | `art3b` | manuscript | — | in-preparation manuscript | no DOI |
| 19 | `art4` | thesis | — | undergraduate thesis, ENPEG La Esmeralda; not in any registry queried | no DOI |
| 20 | `art5` | article | 10.5281/zenodo.21681394 | Crossref `works/10.5281/zenodo.21681394` → HTTP 404 (Zenodo DOIs are DataCite-registered); DataCite `api.datacite.org/dois/10.5281/zenodo.21681394` → HTTP 200: creators González García/González García/Dressler Pérez/García Ordóñez, *Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents*, Zenodo, 2026 — same deposit (title wording differs from the bibitem by the clause “formally verified in Lean 4”; not a different work) | DOI kept (verified outside Crossref) |
| 21 | `art6` | article | 10.5281/zenodo.17619486 | Crossref → HTTP 404; DataCite `api.datacite.org/dois/10.5281/zenodo.17619486` → HTTP 200: `The Hilbert–Pólya Operator and the Primitive Structure of the Complex Plane: Between 𝔽₁, String Theory, and Ancient Geometry`, Zenodo, 2026 — exact match | DOI kept (verified outside Crossref) |
| 22 | `art7` | article | 10.5281/zenodo.24815812 | Crossref → HTTP 404; DataCite `api.datacite.org/dois/10.5281/zenodo.24815812` → HTTP 200: `Odd Zeta Values from Pentagonal 𝔽₁-Descent: a Λ-structure on ℤ[φ], the character χ₅, and the zeta function`, Zenodo, 2026 — exact match | DOI kept (verified outside Crossref) |
| 23 | `art9` | article | 10.5281/zenodo.24772101 | Crossref → HTTP 404; DataCite `api.datacite.org/dois/10.5281/zenodo.24772101` → HTTP 200: `One object instead of a choice of vacuum to put the observer in de Sitter space: …`, Zenodo, 2026 — exact match | DOI kept (verified outside Crossref) |
| 24 | `ashokdouglas2004` | article-journal | 10.1088/1126-6708/2004/01/060 | Crossref query → `10.1088/1126-6708/2004/01/060`, `Counting Flux Vacua`, Ashok & Douglas, JHEP 2004(01) 060 — exact match | DOI added (was absent) |
| 25 | `baakegrimm2019` | article-journal | 10.1088/1742-5468/ab02f2 | Crossref `works/10.1088/1742-5468/ab02f2/transform` → HTTP 200: Baake & Grimm, J. Stat. Mech. 2019(5) 054003 — match | DOI kept |
| 26 | `baltrusaitis1955` | book | — | 1955 Olivier Perrin book; no registry record queried | no DOI |
| 27 | `barthes1953` | book | — | record reused verbatim from `06-law-instrument` (same cite key) | no DOI (reused) |
| 28 | `benioff1976` | article-journal | 10.1063/1.522953 | Crossref query → two DOIs for the two halves cited: `10.1063/1.522953` (pp. 618–628) and `10.1063/1.522954` (pp. 629–640), Benioff, J. Math. Phys. 17(5) (1976). The bibitem cites both parts, so the reused family record keeps part I in `DOI` and records part II in `note` | DOI kept (reused record, part II in note) |
| 29 | `bertin1967` | book | — | 1967 Gauthier-Villars/Mouton book; no registry record queried | no DOI |
| 30 | `bettini1642` | book | — | 1641–1642 Bologna imprint; no registry record queried | no DOI |
| 31 | `bhaskar2008` | book | — | record reused verbatim from `06-law-instrument` (same cite key) | no DOI (reused) |
| 32 | `boecio` | book | — | 1867 Friedlein/Teubner edition of a classical work; no registry record queried | no DOI |
| 33 | `boltz2019` | chapter | 10.34663/9783945561355-05 | Crossref `works/10.34663/9783945561355-05` → HTTP 404 (prefix 10.34663 is not Crossref-registered); resolved `https://doi.org/10.34663/9783945561355-05` → HTTP 200, MPRL chapter page: “5 The Chinese Sexagenary Cycle and the Origin of the Chinese Writing System, William G. Boltz, 2019, DOI 10.34663/9783945561355-05” — exact match | DOI kept (verified at publisher, not Crossref) |
| 34 | `borger2009` | article | 10.48550/arXiv.0906.3146 | record reused verbatim from `06-law-instrument`; its `10.48550/arXiv.0906.3146` → Crossref HTTP 404 (DataCite prefix), DataCite `api.datacite.org/dois/10.48550/arXiv.0906.3146` → HTTP 200: Borger, `Lambda-rings and the field with one element`, arXiv, 2009 — match | DOI kept (reused; verified outside Crossref) |
| 35 | `boussopolchinski2000` | article-journal | 10.1088/1126-6708/2000/06/006 | Crossref `works/10.1088/1126-6708/2000/06/006/transform` → HTTP 200: Bousso & Polchinski, JHEP 2000(06) 006 — match | DOI kept |
| 36 | `boussosusskind2012` | article-journal | 10.1103/PhysRevD.85.045007 | Crossref query → `10.1103/physrevd.85.045007`, `Multiverse interpretation of quantum mechanics`, Bousso & Susskind, Phys. Rev. D 85 (2012) — exact match | DOI added (was absent) |
| 37 | `brenner2016` | chapter | — | Crossref query for the foreword returns only the book `10.1007/978-3-319-26100-3` and chapter `_1`; the book DOI resolves to the whole volume, not to this foreword, so it is deliberately NOT attached | no DOI (book-level DOI dropped as a wrong-target DOI) |
| 38 | `brennerabrell2016` | chapter | 10.1007/978-3-319-26100-3_1 | Crossref `works/10.1007/978-3-319-26100-3_1/transform` → HTTP 200: Brenner/Uebernickel/Abrell, pp. 3–21, Springer — match | DOI kept |
| 39 | `brown2008` | article-journal | — | Crossref bibliographic query (`Design thinking Brown Harvard Business Review`) → no record for this HBR article in top 3; HBR articles of 2008 are not DOI-bearing in Crossref | no DOI |
| 40 | `buchanan1992` | article-journal | 10.2307/1511637 | Crossref query → `10.2307/1511637`, `Wicked Problems in Design Thinking`, Buchanan, *Design Issues* 8(2) (1992) — exact match (Crossref page field truncated to “5”; bibitem pages 5–21 retained) | DOI added (was absent) |
| 41 | `burdick2012` | book | — | MIT Press 2012 book; no registry record queried | no DOI |
| 42 | `bushnell2013` | paper-conference | — | Crossref query (`Using a dark horse prototype … Bushnell Steber`) → no matching record; IDEMI 2013 proceedings not registered | no DOI |
| 43 | `caramello2017` | book | — | record reused verbatim from `06-law-instrument` (same cite key); that record carries the note that OUP published on 2018-02-21 although the cite key says 2017 | no DOI (reused) |
| 44 | `carroll1865` | book | — | 1865 Macmillan book; no registry record queried | no DOI |
| 45 | `carroll1871` | book | — | 1871 Macmillan book; no registry record queried | no DOI |

#### Keys with no verification available (21)

`abernathy1978`, `agile2001`, `alexander1964`, `alpoge2026`, `antiquus2026`, `aristotelesfisica`, `art10`, `art2`, `art3`, `art3b`, `art4`, `baltrusaitis1955`, `bertin1967`, `bettini1642`, `boecio`, `brenner2016`, `brown2008`, `burdick2012`, `bushnell2013`, `carroll1865`, `carroll1871` — books, web pages, classical/ancient works, in-preparation manuscripts and one thesis: no Crossref/DataCite object exists or was located, and no family record covers them. Their metadata is transcribed from the bibitem and is marked unverified.

Five of the reused records (`archer1988`, `archer1998`, `barthes1953`, `bhaskar2008`, `caramello2017`) carry family-vetted metadata from `06-law-instrument` but were not re-verified independently in this run; three other reused records (`alamoudi2007`, `benioff1976`, `borger2009`) were re-verified here against Crossref/DataCite.

#### Notes carried into the records

- `art5`: the Zenodo deposit title reads “… Euler's identity over the known Mersenne prime exponents”; the bibitem adds “formally verified in Lean 4”. Same deposit, same DOI — the bibitem wording was kept.
- `benioff1976`: the bibitem spans two papers; `DOI` holds part I (`10.1063/1.522953`) and `note` records part II (`10.1063/1.522954`), as in the reused family record.
- `art3`, `art3b`, `art4`: original-language titles kept; the English/Spanish glosses live in `note` (titles are never translated).
- `art4`: title kept in Spanish; genre and institution recorded in `genre`/`publisher`.
- `alpoge2026`: no title exists in the bibitem, so a descriptive title was supplied editorially and flagged in `note`.
- `caramello2017`: reused record keeps `issued` 2018 with its explanatory note (cite key says 2017).

---

### Pass 2 — shard `chakravartty2017` … `gresle2006` (45 keys)

### Evidence table — worker 2 (45 cite keys)

| Field | Value |
|---|---|
| fragment | worker 2 of 4, keys `chakravartty2017` … `gresle2006` (from `w2_bibitems.md`, claim `claim_w2.txt`) |
| records | `records_w2.json` (45 CSL records, one per `\bibitem`, array order = `w2_bibitems.md` order) |
| counts | authored 33 · reused 12 · DOIs in records 24 · DOIs verified 24 (23 Crossref + 1 DataCite) · unverifiable 14 |
| source of truth | `citation.csl.json` conventions of `docs/citations.md` (07-rep-wh): `type` from the CSL enum only, `id` = cite key, original-language titles, DOI without `doi:` prefix, fields omitted rather than null-padded |
| verification | every DOI resolved through the donsetch MCP (`mcp__donsetch__web_fetch`) against `api.crossref.org` (`/works/{DOI}/transform/application/x-bibtex`, plus `query.bibliographic` for discovery and a direct `/works/{DOI}` read for `10.4324/9780203743867`) and `api.datacite.org` for the Zenodo DOI |
| gates | `node_modules/.bin/tsx scripts/tasks/csl-validate.ts records_w2.json` → **45 items, 0 errors, 0 warnings ✓**; `jq` confirms 45 ids identical to the 45 keys of `w2_bibitems.md` in order; `git -C this repository status --porcelain` → empty (repository untouched) |

Legend for **provenance**: `authored` = built from the bibitem and verified here; `reused <repo>` = taken from that family repository's `citation.csl.json` (adaptations listed in *notes*).

Legend for **DOI check**: `Crossref ✓` = DOI resolves in Crossref and title/authors/journal/volume/year match the record; `DataCite ✓` = same via DataCite; `—` = no DOI carried by the record.

| # | cite key | type | provenance | DOI | DOI check | notes |
|---|---|---|---|---|---|---|
| 1 | chakravartty2017 | webpage | authored | — | — | SEP page fetched: "Scientific Realism", substantive revision 12 Jun 2017 → Summer 2017 edition confirmed |
| 2 | cie1931 | report | authored | — | — | no registry record for CIE proceedings; title/venue taken from the bibitem → **unverifiable** |
| 3 | cie1976 | report | authored | — | — | CIE publication, not in Crossref; year **1978 follows the bibitem** although the key says `cie1976` (search did not resolve the conflict) → **unverifiable** |
| 4 | clpw2023 | article-journal | authored | 10.1007/jhep02(2023)082 | Crossref ✓ (direct resolve) | discovered by Crossref query; title, four authors, JHEP 2023(02), article 082 all match the bibitem |
| 5 | collier1998 | chapter | reused 06-law-instrument | — | — | added `page 258-281` and `chapter-number 9` from the bibitem; Crossref query found no record for the 1998 chapter → **unverifiable** |
| 6 | coxeter1979 | article-journal | authored | 10.2307/1574078 | Crossref ✓ (direct resolve) | JSTOR-registered DOI; title/author/Leonardo 12(1) 1979 match; Crossref stores start page `19`, bibitem gives 19–25 (kept) |
| 7 | crary1990 | book | authored | — | — | Crossref returns only **reviews** of the book (10.2307/3105851, 10.2307/1213046, 10.1353/tech.1992.0190); review DOIs are never used for the book (family rule) → no DOI adopted; book corroborated by Monoskop (1990 scan) and those reviews |
| 8 | cross1982 | article-journal | authored | 10.1016/0142-694X(82)90040-0 | Crossref ✓ (direct resolve) | discovered by Crossref query; Design Studies 3(4) 221–227, 1982 ✓ |
| 9 | crowther2014 | thesis | reused 06-law-instrument | — | — | no registry/repository check performed in this task → **unverifiable** |
| 10 | currano2012 | chapter | authored | 10.1007/978-3-642-21643-5_6 | Crossref ✓ | title, three authors, pp. 89–105 ✓; Crossref online date 2011-07-13, print volume year 2012 (bibitem year kept) |
| 11 | cw6 | article | reused 05-kk-golden-throat | 10.5281/zenodo.21343602 | DataCite ✓ (Crossref 404 — DataCite is the registrant) | title (`𝔽₁`), publicationYear 2026 and creator order (Jorge Armando, Víctor Manuel, Luz María, Itzel Marion) confirmed at `api.datacite.org`; **the bibitem orders the authors J, L, V, I — the Zenodo deposit order was used** |
| 12 | danermark2002 | book | authored | — | candidate **rejected** | Crossref has `10.4324/9781351017831` but it is a **2019 reissue with only three authors** (Jakobsen missing) → DOI dropped per the no-mismatched-DOI rule; cited 2002 edition not confirmed elsewhere → **unverifiable** |
| 13 | darvill2022 | article-journal | authored | 10.15184/aqy.2022.5 | Crossref ✓ | Antiquity 96(386) 319–335, 2022 ✓ |
| 14 | desargues1639 | book | authored | — | — | 1639 work, no registry record → **unverifiable** |
| 15 | designcouncil2007 | report | authored | — | — | title and year (2007) corroborated by web search (Design Council PDF mirror) |
| 16 | designcouncil2019 | report | authored | — | — | publisher page fetched: "Framework for Innovation", Double Diamond, **CC BY 4.0** ✓ |
| 17 | dhokerphong1988 | article-journal | reused 06-law-instrument | 10.1103/RevModPhys.60.917 | Crossref ✓ | Rev. Mod. Phys. 60(4) 917–1065, 1988 ✓ |
| 18 | dolata2016 | chapter | authored | 10.1007/978-3-319-26100-3_5 | Crossref ✓ | pp. 67–83 ✓; editors from the bibitem (Brenner, Uebernickel) |
| 19 | domingo2020 | paper-conference | authored | 10.1017/dsd.2020.176 | Crossref ✓ | pp. 1687–1696 ✓; authors stored as initials (Crossref deposits initials; full names not invented) |
| 20 | doringisham2008 | article-journal | reused 06-law-instrument | 10.1063/1.2883740 | Crossref ✓ | DOI absent from the bibitem; the sibling DOI resolves to the exact title, J. Math. Phys. 49(5), 2008 → kept |
| 21 | dorst2003 | chapter | authored | — | — | Crossref query found no record for the conference chapter → **unverifiable** |
| 22 | dorstcross2001 | article-journal | authored | 10.1016/S0142-694X(01)00009-6 | Crossref ✓ | Design Studies 22(5) 425–437, 2001 ✓ |
| 23 | douglas2003 | article-journal | authored | 10.1088/1126-6708/2003/05/046 | Crossref ✓ (direct resolve) | JHEP 2003(05) 046 ✓ (the query also returned an unrelated proceedings paper 10.1142/9789812702463_0014 — not used) |
| 24 | dow2012 | chapter | authored | 10.1007/978-3-642-21643-5_8 | Crossref ✓ | pp. 127–153 ✓; Crossref online year 2011, print volume 2012 (bibitem year kept) |
| 25 | edelman2012 | chapter | authored | 10.1007/978-3-642-21643-5_3 | Crossref ✓ | pp. 31–51 ✓; same online/print year note as dow2012 |
| 26 | euler1748 | book | authored | — | — | pre-modern work, no registry record → **unverifiable** |
| 27 | fanton2019 | article-journal | authored | 10.1051/ijmqe/2019005 | Crossref ✓ | Int. J. Metrol. Qual. Eng. 10, art. 5, 2019 ✓ |
| 28 | farish1822 | article-journal | authored | — | — | 1822 paper, no registry record → **unverifiable** |
| 29 | ferreiros2007 | book | authored | 10.1007/978-3-7643-8350-3 | Crossref ✓ | Birkhäuser, 2007 ✓ |
| 30 | fletcher2017 | article-journal | authored | 10.1080/13645579.2016.1144401 | Crossref ✓ | IJSMR 20(2) 181–194 ✓; Crossref `issued` is 2016-02 (online), issue year 2017 per the bibitem (kept) |
| 31 | fontanagiusti2013 | book | authored | 10.4324/9780203743867 | Crossref ✓ (direct resolve) | title, Gordana Fontana-Giusti, Routledge, 2013 all match |
| 32 | foucault1966 | book | reused 06-law-instrument | — | — | subtitle completed from the bibitem (`Une archéologie des sciences humaines`); English-translation note added → **unverifiable** (no registry for Gallimard printings) |
| 33 | foucault1969 | book | reused 06-law-instrument | — | — | translation note added ("cited by the pages of the translation") → **unverifiable** |
| 34 | foucault1973 | book | authored | — | — | Fata Morgana, 1973; translation note added → **unverifiable** |
| 35 | foucault1975 | book | reused 06-law-instrument | — | — | sibling record keeps the full title `Surveiller et punir. Naissance de la prison` → **unverifiable** |
| 36 | fraser2003 | review | authored | — | — | MathSciNet `MR1943162` blocked by an anti-bot wall, not in Crossref → **unverifiable**; MR number taken from the bibitem |
| 37 | freundwitten1987 | article-journal | reused 06-law-instrument | 10.1016/0370-2693(87)91357-8 | Crossref ✓ | Phys. Lett. B 199(2) 191–194, 1987 ✓ |
| 38 | frigghartmann | webpage | reused 06-law-instrument | — | — | URL replaced by the bibitem's `archives/spr2025` snapshot; live SEP entry confirms **substantive revision 2 Apr 2025** ✓, but the spr2025 snapshot itself renders "substantive revision Feb 4, 2020" — the bibitem's snapshot/revision pairing is inconsistent (flagged, date follows the bibitem and the live entry) |
| 39 | frigghartmann2012 | webpage | reused 06-law-instrument | — | — | **corrected**: sibling record carried `issued 2018` and an `archives/sum2018` URL; the archive page confirms Fall 2012 edition, revised 25 Jun 2012 → 2012 + `fall2012` URL |
| 40 | frobenius1878 | article-journal | reused 06-law-instrument | 10.1515/crll.1878.84.1 | Crossref ✓ | title/author/pages 1–63/1878 ✓; De Gruyter deposits the legacy quirk `volume 1878, issue 84` — the record keeps volume 84 as cited |
| 41 | gabrysiak2012 | chapter | authored | 10.1007/978-3-642-21643-5_7 | Crossref ✓ | pp. 107–126 ✓ |
| 42 | giddingsstrominger1989 | article-journal | authored | 10.1016/0550-3213(89)90353-2 | Crossref ✓ | Nucl. Phys. B 321(2) 481–508, 1989 ✓; **title differs**: registered title is "Baby universe, third quantization…" (singular) vs bibitem "Baby universes…" → registered title used, flagged |
| 43 | goodong2015 | article-journal | authored | 10.1103/PhysRevD.91.044031 | Crossref ✓ | same work confirmed (Good & Ong, Phys. Rev. D 91, 044031, 2015); **title differs**: published title "Are black holes springlike?" vs bibitem/arXiv preprint "Are black holes springy?" → published title used, flagged |
| 44 | graham2004 | book | authored | — | — | paulgraham.com ("O'Reilly, 2004, 272 pages, ISBN 0596006624") and Wikipedia corroborate title, author, publisher, year |
| 45 | gresle2006 | article-journal | authored | 10.1080/02564710608530401 | Crossref ✓ | J. Lit. Stud. 22(3–4) 211–228, 2006 ✓ |

#### DOI ledger

* **Verified (24):** clpw2023, coxeter1979, cross1982, currano2012, cw6 (DataCite), darvill2022, dhokerphong1988, dolata2016, domingo2020, doringisham2008, dorstcross2001, douglas2003, dow2012, edelman2012, fanton2019, ferreiros2007, fletcher2017, fontanagiusti2013, freundwitten1987, frobenius1878, gabrysiak2012, giddingsstrominger1989, goodong2015, gresle2006.
* **Rejected DOIs (never written to a record):**
  * `10.4324/9781351017831` for danermark2002 — resolves to a 2019 reissue with a three-author record, not the cited 2002 edition.
  * `10.2307/3105851`, `10.2307/1213046`, `10.1353/tech.1992.0190` — these are **reviews of** Crary's book, not the book.
* **No DOI asserted** for the remaining 19 keys: SEP entries, CIE publications, Gallimard/Fata Morgana printings, pre-1900 works (Desargues, Euler, Farish, Frobenius has one), theses, conference/proceedings chapters without a registered DOI, Design Council reports, MIT Press/O'Reilly books and the Mathematical Reviews notice. None was forced, per `docs/citations.md` §5.

#### Unverifiable keys (14)

`cie1931`, `cie1976`, `collier1998`, `crowther2014`, `danermark2002`, `desargues1639`, `dorst2003`, `euler1748`, `farish1822`, `foucault1966`, `foucault1969`, `foucault1973`, `foucault1975`, `fraser2003`

For each of these no authoritative external source could be reached in this task (no Crossref/DataCite record, publisher page blocked or not found); the metadata comes from the bibitem, and — for `collier1998`, `foucault1966`, `foucault1969`, `foucault1975` — additionally from the family file `06-law-instrument/citation.csl.json`, which was not re-verified here.

#### Deviations from the bibitem worth the orchestrator's attention

1. **goodong2015** — published title is *Are black holes springlike?*; the bibitem uses the arXiv title *Are black holes springy?*. The record uses the published title (same DOI, same article).
2. **giddingsstrominger1989** — registered title has *Baby universe* (singular); the bibitem has *Baby universes*. The registered title was used.
3. **cw6** — the bibitem's author order (J, L, V, I) differs from the Zenodo deposit (J, V, L, I); the deposit order was used.
4. **frigghartmann** — archive snapshot (`spr2025`) and revision date (2 Apr 2025) in the bibitem do not agree with each other; the date was kept and flagged.
5. **frigghartmann2012** — the reused sibling record had the wrong year and URL (2018 / `sum2018`); corrected to 2012 / `fall2012`.
6. **cie1976** — key says 1976, bibitem says 1978; the bibitem year was kept and flagged.

---

### Pass 3 — shard `gubser2017` … `monge1799` (45 keys delivered, 16 in range)

### Shard 2 evidence — 45 cite keys of `this repository/main.tex`

Shard: bibitem positions **91–135** (0-indexed 90–134) of the 179 `\bibitem`s, in manuscript order.
Delegation: `deleg_32346835`, task 2. Records: `task-2_records.json` (45 objects).

#### Method

- One record per `\bibitem`, written **by hand from the bibitem text** (the family forbids parsing
  `thebibliography` into CSL), then verified row by row through the **donsetch MCP** (`web_fetch`,
  `web_search`) — no `curl`, no direct HTTP.
- Authorities used: Crossref REST (`api.crossref.org/works?filter=doi:…&select=…` and
  `?query.bibliographic=…`), DataCite (`api.datacite.org/dois/…`) for arXiv DOIs, `doi.org` +
  publisher page for a DOI Crossref does not hold, `inspirehep.net/api` for two physics records,
  `arxiv.org/abs/…`, and the target pages themselves (SEP, nobelprize.org, alpo.ge,
  leanprover-community.github.io).
- Fetches were serialised in small batches with cooldowns; Crossref returned `429` repeatedly
  (four shards share one authority) and every failed row was retried until it answered.
  The donsetch browser tier cannot launch in this environment (no X server), so browser-only
  escalations failed and were re-driven over the HTTP tier or a different authority.
- Titles follow the `\bibitem` wording, with LaTeX normalised to plain Unicode (no `--`, `$…$`,
  `\_`, `\,`); every authority-side title variant is recorded below rather than silently adopted.
- Titles are never translated; original-language titles are kept (`kant1783`, `quack2018`,
  `frobenius1878`).
- Gate: `pnpm exec tsx scripts/tasks/csl-validate.ts --strict <shard>` run **from** the repository
  (read-only) → `45 items — 0 error(s), 0 warning(s) ✓`, exit 0; `git status --porcelain` clean
  before and after. No file inside `this repository` was written.

#### Per-key evidence table

| # | key | type | DOI in record | authority fetched (donsetch) | verdict | provenance / note |
|---|-----|------|---------------|------------------------------|---------|-------------------|
| 1 | kapustinwitten2007 | article-journal | **added** `10.4310/cntp.2007.v1.n1.a1` | `api.crossref.org/works?filter=doi:10.4310/CNTP.2007.v1.n1.a1` | verified — title, Kapustin/Witten, vol 1, issue 1, pp 1–236, 2007 all match | reused `06-law-instrument/kapustinwitten2007`; given names expanded from the Crossref deposit |
| 2 | takeuti1981 | chapter | **added** `10.1007/978-1-4613-3228-2_19` | Crossref `filter=doi:` (direct) after a `query.bibliographic` hit | verified — "Quantum Set Theory", Takeuti, 1981, *Current Issues in Quantum Logic*, pp 303–322 | reused `06-law-instrument/takeuti1981`; `publisher-place` New York from the bibitem; record title keeps the bibitem casing (Crossref/06 print "Quantum Set Theory") |
| 3 | crary1990 | book | none | `query.bibliographic=Techniques of the Observer …Crary` | **unverifiable** — top hits are *reviews* of the book (`10.2307/3105851`, `10.1353/tech.1992.0190`); review DOIs rejected | authored; no DOI exists for the MIT Press 1990 book |
| 4 | najar2022 | article-journal | kept `10.1162/desi_a_00668` (bibitem carries LaTeX `desi\_a\_00668`) | Crossref `filter=doi:` | verified — Najar, *Design Issues* 38(1), 29–38, 2022 | authored; Crossref title is title-case ("Problematizer Design: A Foucaultian Approach"), bibitem sentence case kept |
| 5 | murrayvonneumann1936 | article-journal | none | candidate `10.2307/1968433` tested → **rejected** (resolves to Eisenhart, *Separable Systems of Stackel*, Ann. Math. **35** (1934)); `query.bibliographic=On rings of operators Murray von Neumann` | **unverifiable** — the query returns only "On Rings of Operators IV" (`10.2307/1969107`, 1943) and "II" (1937); no record for the 1936 vol. 37 paper | authored; a wrong-work DOI was found and dropped, not kept |
| 6 | clpw2023 | article-journal | **added** `10.1007/JHEP02(2023)082` | Crossref `filter=doi:` | verified — Chandrasekaran/Longo/Penington/Witten, JHEP 2023(02) 082 | reused `05-kk-golden-throat/CLPW23`; given names expanded |
| 7 | baakegrimm2019 | article-journal | kept `10.1088/1742-5468/ab02f2` | Crossref `filter=doi:` | verified — Baake/Grimm, JSTAT 2019(5) 054003 | authored; `issue` "5" added from Crossref (bibitem had none) |
| 8 | merlin1985 | article-journal | kept `10.1103/PhysRevLett.55.1768` | Crossref `filter=doi:` | verified — all five authors, PRL 55, 1768–1770, 1985 | authored; bibitem `GaAs--AlAs` resolved to the publisher's hyphen "GaAs-AlAs" (Crossref literal) |
| 9 | alonsoserrano2019 | article-journal | kept `10.3390/universe5100212` | Crossref `filter=doi:` | verified — Alonso-Serrano/Jannes, *Universe* 5(10) 212, 2019 | authored |
| 10 | hawking1977 | article-journal | kept `10.1007/BF01626516` | Crossref `filter=doi:` | verified — Hawking, CMP 55(2) 133–148, 1977 | reused `02-odd-zeta/hawking77` (+`https://doi.org/…` URL per `docs/citations.md` §5) |
| 11 | holly2001 | article-journal | kept `10.1080/00029890.2001.11919803` | Crossref `filter=doi:` | verified — Holly, AMM 108(8) 721–728, 2001 | authored; Crossref title carries HTML `<i>p</i>` → stored as plain "p-adic" |
| 12 | viereck1929 | article-magazine | none | `query.bibliographic=What life means to Einstein …Viereck` | **unverifiable** — no matching record (hits unrelated) | authored; type `article-magazine` is the correct CSL type for a magazine interview (schema-valid, but not previously used in the family — flagged for the orchestrator) |
| 13 | witten2024 | article-journal | kept `10.1007/JHEP03(2024)077` | Crossref `filter=doi:` (parentheses URL-encoded) | verified — Witten, JHEP 2024(03) 077 | reused `05-kk-golden-throat/Wit24` |
| 14 | witten2001 | article | **added** `10.48550/arXiv.hep-th/0106109` | DataCite `api.datacite.org/dois/10.48550/arXiv.hep-th/0106109` | verified — Witten, "Quantum Gravity In De Sitter Space", arXiv, 2001 (Crossref holds no arXiv DOIs) | reused `05-kk-golden-throat/Wit01` |
| 15 | lyr2026 | article | **added** `10.48550/arXiv.2610.31458` | DataCite `api.datacite.org/dois/10.48550/arXiv.2610.31458` **and** `arxiv.org/abs/2610.31458` | verified — Le Yaouanc / François Richard, title, v4, submitted 22 Oct 2026 | reused `05-kk-golden-throat/LYR26`; title stored with the arXiv hyphen "Kaluza-Klein" (bibitem has LaTeX `--`); sibling note "(October 26, 2026)" contradicts the arXiv v1 date → note rewritten from the bibitem |
| 16 | rs1999 | article-journal | **added** `10.1103/PhysRevLett.83.3370` | Crossref `filter=doi:` **and** `inspirehep.net/api/literature?q=doi:…` | verified — Randall/Sundrum, PRL 83, 3370–3373, 1999 | reused `05-kk-golden-throat/RS99`, title restored to "A large mass hierarchy…": the Crossref deposit omits the leading "A", INSPIRE gives "A Large mass hierarchy from a small extra dimension" (matches the bibitem) |
| 17 | carroll1865 | book | none | `query.bibliographic=Alice's Adventures in Wonderland …Macmillan 1865` | **unverifiable** — hits are later chapters *about* the book (`10.1515/9783110376715-020`, `10.4159/9780674287105-003`) | authored |
| 18 | carroll1871 | book | none | `query.bibliographic=Through the Looking-Glass …1871` | **unverifiable** — hits are a 2022 OUP edition and a lexikon entry | authored |
| 19 | danermark2002 | book | none | `query.bibliographic=Explaining Society …Danermark` → candidate `10.4324/9781351017831` **rejected** | **unverifiable** — the candidate is a later Routledge e-book deposit (issued 2019-03-20) and its author list omits L. Jakobsen | authored; family rule: later e-book deposits are not the cited artefact |
| 20 | fletcher2017 | article-journal | kept `10.1080/13645579.2016.1144401` | Crossref `filter=doi:` | verified — Fletcher, IJSRM 20(2) 181–194 | authored; Crossref `issued` = 2016-02-29 (online-first) while vol. 20(2) is the 2017 issue → `issued` 2017, discrepancy carried in `note` |
| 21 | frigghartmann | webpage | none | `plato.stanford.edu/archives/spr2025/entries/models-science/` and `plato.stanford.edu/entries/models-science/` | verified (URL) — canonical page: "First published Mon Feb 27, 2006; substantive revision **Wed Apr 2, 2025**", matching the bibitem | reused `06-law-instrument/frigghartmann`, URL aligned to the bibitem's archive URL. **Reported discrepancy:** the archive URL's own header reads "substantive revision Tue Feb 4, 2020" while the canonical entry reads Apr 2 2025; the bibitem's "revised 2 April 2025" is corroborated by the canonical page only |
| 22 | frigghartmann2012 | webpage | none | `plato.stanford.edu/archives/fall2012/entries/models-science/` | verified (URL) — "substantive revision Mon Jun 25, 2012" | reused `06-law-instrument/frigghartmann2012` (06 carries a Summer-2018 archive URL and `issued` 2018) → aligned to this bibitem's Fall 2012 edition, `issued` 2012 |
| 23 | kant1783 | book | none | `query.bibliographic=Prolegomena zu einer jeden künftigen Metaphysik Kant 1783` | **unverifiable** — hits are modern *Kant-Handbuch* chapters about it | authored; the English translation named in the bibitem is carried in `note` |
| 24 | archer1988 | book | none | `query.bibliographic=Culture and Agency …Archer` → candidate `10.1017/CBO9780511557668` **rejected** | **unverifiable** — CUP e-book deposit issued 1996-09-26, not the 1988 book | reused `06-law-instrument/archer1988` (+`publisher-place` Cambridge from the bibitem) |
| 25 | lawson1997 | book | **added** `10.4324/9780203195390` | Crossref `filter=doi:` (direct, after the bibliographic hit) | verified — "Economics and Reality", Tony Lawson, Routledge, 1997-01-02 (same artefact and year) | authored |
| 26 | kaplan1964 | book | none | `query.bibliographic=The Conduct of Inquiry …Kaplan` → candidate `10.4324/9781315131467` **rejected** | **unverifiable** — Routledge reissue issued 2017-07-12 | reused `06-law-instrument/kaplan1964` (+San Francisco from the bibitem) |
| 27 | maslow1966 | book | none | `query.bibliographic=The Psychology of Science …Maslow` | **unverifiable** — top hit is a 1966 *Science* **review of the book** (`10.1126/science.153.3733.284`), rejected as a review DOI | reused `06-law-instrument/maslow1966` (+New York from the bibitem) |
| 28 | johnsonpimpinelli2008 | article | kept `10.1038/npre.2008.2153.1` | Crossref `filter=doi:` | verified — Johnson/Pimpinelli, *Nature Precedings*, 2008-08-05 | authored; *Nature Precedings* is a preprint repository → `type: article`, `container-title: "Nature Precedings"`, `note: "Preprint"` (Crossref labels it `journal-article`) |
| 29 | mackie2012 | article-journal | **added** `10.46472/cc.01216.0215` | Crossref `filter=doi:` (direct, after the bibliographic hit) | verified — MacKie, *Culture and Cosmos* 16, 89–107, 2012-10 | authored; Crossref issue code `0102` = combined issues 1–2 → stored `1-2` (bibitem 16(1–2)); given "Euan W." (Crossref "Euan", bibitem "E. W.") |
| 30 | fanton2019 | article-journal | kept `10.1051/ijmqe/2019005` | Crossref `filter=doi:` | verified — Fanton, IJMQE 10, article 5, 2019 | authored |
| 31 | darvill2022 | article-journal | kept `10.15184/aqy.2022.5` | Crossref `filter=doi:` | verified — Darvill, *Antiquity* 96(386) 319–335, 2022 | authored |
| 32 | maglibelmonte2023 | article-journal | kept `10.15184/aqy.2023.33` | Crossref `filter=doi:` | verified — Magli/Belmonte, *Antiquity* 97, 2023 | authored; `issue` 393 and pages 745–751 added from Crossref (the bibitem had neither); bibitem's backtick quotes normalised to ‘…’ |
| 33 | quack2018 | article-journal | kept `10.13173/zeitdeutmorggese.168.1.0015` | Crossref `filter=doi:` + `query.bibliographic` | verified — ZDMG 168(1), 2018 | authored; Crossref splits the author as one literal "Joachim Friedrich Quack" → `given`/`family` split; Crossref title uses an en dash where the bibitem uses a colon (bibitem wording kept); Crossref page field is `15`, bibitem `15-40` (bibitem range kept) |
| 34 | boltz2019 | chapter | kept `10.34663/9783945561355-05` | Crossref `filter=doi:` → `total-results: 0` (**DOI not in Crossref**); then `doi.org/10.34663/9783945561355-05` → MPRL chapter page | verified via `doi.org` + publisher page (title, William G. Boltz, 2019, *Culture and Cognition*) | authored; the one DOI in this shard that Crossref does not hold |
| 35 | chakravartty2017 | webpage | none | `plato.stanford.edu/entries/scientific-realism/` | verified (URL) — "First published Wed Apr 27, 2011; substantive revision Mon Jun 12, 2017" (Summer 2017) | authored |
| 36 | anninos2009 | article-journal | kept `10.1088/1126-6708/2009/09/075` | Crossref `filter=doi:` | verified — Anninos, JHEP 2009(09) 075 | authored |
| 37 | adams1960 | article-journal | kept `10.2307/1970147` | Crossref `filter=doi:` | verified — Adams, Ann. Math. 72(1), 1960 | reused `05-kk-golden-throat/Ada60` (same record also in `01-hilbert-polya/adams60`); Crossref's `page` field is `20`, the published range 20–104 kept from the bibitem/siblings |
| 38 | frobenius1878 | article-journal | kept `10.1515/crll.1878.84.1` | Crossref `filter=doi:` for **both** `10.1515/crll.1878.84.1` and `10.1515/crelle-1878-18788403` | verified — both DOIs resolve to the *same* article (J. reine angew. Math. **1878**(84), pp 1–63, "Ueber lineare Substitutionen und bilineare Formen") | reused `06-law-instrument/frobenius1878`. **Duplicate flagged:** `05-kk-golden-throat/Fro78` carries `10.1515/crelle-1878-18788403` for the same work — orchestrator to pick one. Bibitem "Über" kept (all three siblings store "Über" too) |
| 39 | freundwitten1987 | article-journal | kept `10.1016/0370-2693(87)91357-8` | Crossref `filter=doi:` (parentheses URL-encoded) | verified — Freund/Witten, Phys. Lett. B **199**(2) 191–194, 1987 | reused `06-law-instrument/freundwitten1987` |
| 40 | manin1989 | chapter | **added** `10.1016/B978-0-12-218100-9.50017-0` | Crossref `filter=doi:` (direct, after the bibliographic hit) | verified — Manin, *Conformal Invariance and String Theory*, 1989, pp 293–303 | reused `06-law-instrument/manin1989` (+Boston from the bibitem); Crossref's title carries the dedication "**Dedicated to Alexander Grothendieck on his 60th birthday**" → bibitem wording kept |
| 41 | jaffewitten2006 | chapter | none | `query.bibliographic=Quantum Yang-Mills theory Jaffe Witten Millennium Prize Problems` | **unverifiable** at Crossref (no record of the chapter); title/dash confirmed instead by `claymath.org/library/monographs/MPPc.pdf` → "QUANTUM YANG–MILLS THEORY" (en dash) and pages 129–152 corroborated | authored; bibitem `Yang--Mills` rendered as the en dash the printed chapter uses |
| 42 | alpoge2026 | document | none | `alpo.ge/remark.pdf` | verified (URL) — live PDF dated 2026-11-20 | authored; the source carries no title → title taken from the bibitem's description; author "Levent Alpöge" corroborated by the Lean community blog (`leanfro2026`'s page) |
| 43 | leanfro2026 | webpage | none | `leanprover-community.github.io/blog/posts/riemann-hypothesis/` | verified (URL) — "2026-11-21 13:55", byline "Lean FRO and Mathlib Initiative", joint statement | authored; collective authors stored as two `literal` objects |
| 44 | penrose2020 | document | none | `nobelprize.org/uploads/2024/02/penrose-lecture.pdf` | verified (URL) — "Nobel Lecture, December 8, 2020 by Roger Penrose" | authored |
| 45 | ludlow2015 | article-journal | kept `10.1103/RevModPhys.87.637` | Crossref `works/10.1103/RevModPhys.87.637` (single-work endpoint) + `query.bibliographic` + `inspirehep.net/api` | verified — Ludlow/Boyd/Ye/Peik/Schmidt, Rev. Mod. Phys. **87**(2) 637–701, 2015 | authored; the `filter=doi:` form of this URL repeatedly failed on transport, three other Crossref/INSPIRE routes confirmed it |

#### Counts

- **authored 28** — written from the bibitem + my own verification fetches.
- **reused 17** — base record taken from an existing family `citation.csl.json` (each named above:
  `06-law-instrument` ×10, `05-kk-golden-throat` ×6, `02-odd-zeta` ×1), then aligned to this
  manuscript's bibitem (id, URL, `issued`, wording). Family rule: the record body is identical
  family-wide; only the cited `id` is per-repo.
- **dois_verified 28** — every DOI present in the final records was confirmed to resolve to the
  same work: 25 through Crossref, 2 through DataCite (`witten2001`, `lyr2026`), 1 through
  `doi.org` + the publisher page (`boltz2019`, absent from Crossref).
- **unverifiable 11** — `crary1990`, `murrayvonneumann1936`, `viereck1929`, `carroll1865`,
  `carroll1871`, `danermark2002`, `kant1783`, `archer1988`, `kaplan1964`, `maslow1966`,
  `jaffewitten2006`. Each has no DOI and no authority record for the cited artefact; every
  candidate that did surface was a review, a later e-book deposit, a different edition or a
  different work, and was **rejected and recorded** rather than kept.

#### Rejected candidates (wrong-work DOIs found and dropped)

| candidate | surfaced for | why rejected |
|-----------|--------------|--------------|
| `10.2307/1968433` | murrayvonneumann1936 | Eisenhart, *Separable Systems of Stackel*, Ann. Math. 35 (1934) |
| `10.2307/3105851`, `10.1353/tech.1992.0190` | crary1990 | 1992 **reviews** of the book, not the book |
| `10.1126/science.153.3733.284` | maslow1966 | 1966 *Science* **review** of the book |
| `10.1017/CBO9780511557668` | archer1988 | CUP e-book deposit issued 1996, cited book is 1988 |
| `10.4324/9781315131467` | kaplan1964 | Routledge reissue issued 2017, cited book is 1964 |
| `10.4324/9781351017831` | danermark2002 | Routledge e-book deposit issued 2019, cited book is 2002; author list also incomplete |
| `10.1007/978-3-642-49211-2_14`, `10.1007/978-3-476-…_6` etc. | frobenius1878, kant1783 | later collected-works reprint / modern handbook chapter, not the cited original |

---

### Pass 4 — shard `mueller1958` … `yavetz1998` (44 keys)

### Evidence table — worker 4 (44 cite keys of `this repository/main.tex`)

- Records file: `w4_records.json` — JSON array of 44 CSL-JSON objects, `id` = cite key, one per `\bibitem`.
- Every DOI carried by those records was checked against Crossref (`https://api.crossref.org/works/{DOI}/transform/application/x-bibtex`) through the donsetch MCP `web_fetch` tool.
- Provenance: **authored** = built from the `\bibitem` text; **reused** = metadata copied from an existing family `citation.csl.json` (re-keyed to this manuscript's cite key) and then re-checked against the bibitem.
- No file inside `this repository` was written.

| cite key | provenance | CSL type | DOI in record | Crossref check (donsetch web_fetch) | verdict / notes |
|---|---|---|---|---|---|
| `mueller1958` | authored | article-journal | 10.2307/2708045 | Crossref: Mueller, “The Hegel Legend of ‘Thesis-Antithesis-Synthesis’”, J. Hist. Ideas 19(3) 411 (1958) → MATCH | verified against Crossref |
| `munsell1905` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `muratovski2017` | authored | chapter | 10.1007/978-981-10-7524-7_1 | Crossref: Muratovski, “Towards Evidence-Based Research and Cross-Disciplinary Design Practice”, in Creativity, Design Thinking and Interdisciplinarity, pp. 3–15 (2017) → MATCH | verified against Crossref |
| `murrayvonneumann1936` | authored | article-journal | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `najar2022` | authored | article-journal | 10.1162/desi_a_00668 | Crossref: Najar, “Problematizer Design: A Foucaultian Approach”, Design Issues 38(1) 29–38 (2022) → MATCH | verified against Crossref |
| `newton1672` | authored | article-journal | 10.1098/rstl.1671.0072 | Crossref: Newton, “A letter of Mr. Isaac Newton, Professor of the Mathematicks … his new theory about light and colors”, Phil. Trans. R. Soc. 6(80) 3075–3087 (1672) → MATCH (Crossref carries the full unabbreviated title) | verified against Crossref |
| `newton1704` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `nguyen2020` | reused: 06-law-instrument (nguyen2019) | article-journal | 10.1093/bjps/axz010 | Crossref: Nguyen, “It’s Not a Game: Accurate Representation with Toy Models”, BJPS 71(3) 1013–1041 (2020) → MATCH | verified against Crossref; note: Cite key year 2020 is the volume year; first published online in 2019. |
| `niceron1638` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `penrose2020` | authored | report | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Nobel Lecture, 8 December 2020. |
| `polandrychkovvichi2019` | reused: 05-kk-golden-throat (PRV19) | article-journal | 10.1103/RevModPhys.91.015002 | Crossref: Poland, Rychkov, Vichi, “The conformal bootstrap: Theory, numerical techniques, and applications”, Rev. Mod. Phys. 91(1) (2019) → MATCH | verified against Crossref |
| `polyakov1981` | reused: 06-law-instrument (polyakov1981) | article-journal | 10.1016/0370-2693(81)90743-7 | Crossref: Polyakov, “Quantum geometry of bosonic strings”, Phys. Lett. B 103(3) 207–210 (1981) → MATCH | verified against Crossref |
| `poncelet1822` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `quack2018` | authored | article-journal | 10.13173/zeitdeutmorggese.168.1.0015 | first call HTTP 429 (rate limit), retried: Crossref: Quack, “Der ägyptische bürgerliche Kalender – Forschungsstand, Probleme und Perspektiven”, ZDMG 168(1) 15–40 (2018) → MATCH | verified against Crossref |
| `rajan2018` | authored | paper-conference | 10.18420/infdh2018-15 | Crossref HTTP 404 (10.18420 is not a Crossref prefix); doi.org handle resolves to dl.gi.de/handle/20.500.12116/16995 and the DataCite record returns the exact title, authors and year 2018 → DOI is CORRECT but NOT verifiable against Crossref | kept; unverifiable against Crossref |
| `reutlinger2018` | reused: 06-law-instrument (reutlinger2018) | article-journal | 10.1093/bjps/axx005 | Crossref: Reutlinger, Hangleiter, Hartmann, “Understanding (with) Toy Models”, BJPS 69(4) 1069–1099 (2018) → MATCH | verified against Crossref |
| `ries2011` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `rittelwebber1973` | reused: 06-law-instrument (rittelwebber1973) | article-journal | 10.1007/BF01405730 | DOI added from the family record (absent from the bibitem); Crossref: Rittel, Webber, “Dilemmas in a general theory of planning”, Policy Sciences 4(2) 155–169 (1973) → MATCH | verified against Crossref |
| `rs1999` | reused: 05-kk-golden-throat (RS99) | article-journal | 10.1103/PhysRevLett.83.3370 | DOI added from the family record (absent from the bibitem); Crossref: Randall, Sundrum, “Large Mass Hierarchy from a Small Extra Dimension”, PRL 83(17) 3370–3373 (1999) → MATCH (Crossref omits the leading “A”; bibitem wording kept) | verified against Crossref |
| `rudwick1976` | authored | article-journal | 10.1177/007327537601400301 | Crossref: Rudwick, “The Emergence of a Visual Language for Geological Science 1760—1840”, History of Science 14(3) 149–195 (1976) → MATCH | verified against Crossref |
| `ryu2006` | authored | article-journal | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `saad2019` | reused: 06-law-instrument (saad2019) | article | — | no DOI asserted in the bibitem; none added | no DOI to verify; family record's `10.48550/arXiv…` DOI dropped: HTTP 404 in Crossref and not asserted by the bibitem; arXiv id kept in `note` |
| `sayer1981` | authored | article-journal | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Reprinted in M. Archer, R. Bhaskar, A. Collier, T. Lawson and A. Norrie (eds.), Critical Realism: Essential Re…; primary = 1981 Radical Philosophy article; 1998 reprint recorded in `note` |
| `schellekens2013` | authored | article-journal | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `schubring2001` | authored | chapter | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `scrum2020` | authored | report | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: The Scrum Guide, November 2020 revision. |
| `shamiyeh2016` | authored | chapter | 10.1007/978-3-319-26100-3_14 | Crossref: Shamiyeh, “Designing from the Future”, in Design Thinking for Innovation, pp. 193–219 (2016) → MATCH | verified against Crossref |
| `susskind2003` | authored | article | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: arXiv:hep-th/0302219 |
| `swingle2012` | reused: 05-kk-golden-throat (Swi12) | article-journal | 10.1103/PhysRevD.86.065007 | DOI added from the family record (absent from the bibitem); Crossref: Swingle, “Entanglement renormalization and holography”, Phys. Rev. D 86(6) (2012) → MATCH | verified against Crossref |
| `takeuti1981` | reused: 06-law-instrument (takeuti1981) | chapter | 10.1007/978-1-4613-3228-2_19 | DOI added from the family record (absent from the bibitem); Crossref: Takeuti, “Quantum Set Theory”, in Current Issues in Quantum Logic, pp. 303–322 (1981) → MATCH | verified against Crossref |
| `thompsonklein2017` | authored | chapter | 10.1007/978-981-10-7524-7_4 | Crossref: Klein, “Creativity, Design, and Transdisciplinarity”, in Creativity, Design Thinking and Interdisciplinarity, pp. 53–68 (2017) → MATCH | verified against Crossref |
| `tufte1983` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `tukey1977` | reused: 06-law-instrument (tukey1977) | book | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `vasari1568` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Cited: introduction to painting, ch. I. |
| `veneziano1968` | reused: 05-kk-golden-throat (Ven68) | article-journal | 10.1007/BF02824451 | Crossref: Veneziano, “Construction of a crossing-simmetric [sic], Regge-behaved amplitude …”, Nuovo Cim. A 57(1) 190–197 (1968) → MATCH (Crossref carries the typo “simmetric”; same article) | verified against Crossref |
| `vial2017` | authored | chapter | 10.1007/978-981-10-7524-7_9 | Crossref: Vial, “The Project or the Specificity of Design Thinking”, in Creativity, Design Thinking and Interdisciplinarity, pp. 135–148 (2017) → MATCH | verified against Crossref |
| `viereck1929` | authored | article-magazine | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Interview of Albert Einstein by George Sylvester Viereck. |
| `vitruvio` | authored | book | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Original work written c. 30-15 BC; record describes the 1912 Teubner edition cited. |
| `viviani1654` | authored | chapter | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Written 1654. English trans. in S. Gattei (ed.), On the Life of Galileo: Viviani's Historical Account and Othe… |
| `weil1948` | reused: 06-law-instrument (weil1948) | book | — | no DOI asserted in the bibitem; none added | no DOI to verify; note: Actualités scientifiques et industrielles, no. 1041. |
| `wensveen2014` | authored | chapter | — | no DOI asserted in the bibitem; none added | no DOI to verify |
| `witten2001` | reused: 05-kk-golden-throat (Wit01) | article | — | no DOI asserted in the bibitem; none added | no DOI to verify; family record's `10.48550/arXiv…` DOI dropped: HTTP 404 in Crossref and not asserted by the bibitem; arXiv id kept in `note` |
| `witten2024` | reused: 05-kk-golden-throat (Wit24) | article-journal | 10.1007/JHEP03(2024)077 | Crossref: Witten, “A background-independent algebra in quantum gravity”, JHEP 2024(03) 077 (2024) → MATCH | verified against Crossref |
| `yavetz1998` | authored | article-journal | 10.1007/s004070050017 | Crossref: Yavetz, “On the Homocentric Spheres of Eudoxus”, Arch. Hist. Exact Sci. 52(3) 221–278 (1998) → MATCH | verified against Crossref |

#### Tally
- cite keys: 44 · authored: 30 · reused: 14
- DOIs carried by the records: 21 · verified against Crossref: 20 · unverifiable against Crossref: 1 (`rajan2018`, DataCite-registered; content confirmed correct via DataCite + handle).
- No DOI resolved to a different article; none was dropped for mismatch.
- 23 keys carry no DOI (none in the bibitem, none invented): `ryu2006`, `scrum2020`, `schellekens2013`, `schubring2001`, `niceron1638`, `saad2019`, `viviani1654`, `vitruvio`, `vasari1568`, `wensveen2014`, `munsell1905`, `tufte1983`, `tukey1977`, `murrayvonneumann1936`, `viereck1929`, `penrose2020`, `weil1948`, `newton1704`, `sayer1981`, `ries2011`, `susskind2003`, `poncelet1822`, `witten2001`.
- Reused sources: `nguyen2020` ← 06-law-instrument (nguyen2019), `polandrychkovvichi2019` ← 05-kk-golden-throat (PRV19), `polyakov1981` ← 06-law-instrument (polyakov1981), `reutlinger2018` ← 06-law-instrument (reutlinger2018), `rittelwebber1973` ← 06-law-instrument (rittelwebber1973), `rs1999` ← 05-kk-golden-throat (RS99), `saad2019` ← 06-law-instrument (saad2019), `swingle2012` ← 05-kk-golden-throat (Swi12), `takeuti1981` ← 06-law-instrument (takeuti1981), `tukey1977` ← 06-law-instrument (tukey1977), `veneziano1968` ← 05-kk-golden-throat (Ven68), `weil1948` ← 06-law-instrument (weil1948), `witten2001` ← 05-kk-golden-throat (Wit01), `witten2024` ← 05-kk-golden-throat (Wit24).

---

### Pass 5 — gap fill, the 29 keys pass 3 did not deliver

### Evidence table — gap worker 5 (29 cite keys of `w5_bibitems.md`)

- Records file: `records_w5.json` — JSON array of 29 CSL-JSON objects, `id` = cite key, one per `\bibitem`.
- Every DOI carried by those records was checked against Crossref (`https://api.crossref.org/works/{DOI}/transform/application/x-bibtex`) through the donsetch MCP `web_fetch` tool; bibliographic queries (`https://api.crossref.org/works?query.bibliographic=…`) were used to look for DOIs on records that carry none.
- Provenance: **authored** = built from the `\bibitem` text; **reused** = metadata copied from an existing family `citation.csl.json` (re-keyed to this manuscript's cite key) and then re-checked against the bibitem.
- No file inside `this repository` was written (the file was read only).

| cite key | action | DOI or identifier | authority URL | note |
|---|---|---|---|---|
| `gubser2017` | reused: 06-law-instrument (gubser2017) | 10.1007/s00220-016-2813-6 | https://api.crossref.org/works/10.1007/s00220-016-2813-6 | Crossref: Gubser, Knaute, Parikh, Samberg, Witaszczyk, “p-Adic AdS/CFT”, Comm. Math. Phys. 352(3) 1019–1059 (2017) → MATCH |
| `happy2015` | reused: 06-law-instrument (pastawski2015) | 10.1007/JHEP06(2015)149 | https://api.crossref.org/works/10.1007/JHEP06(2015)149 | Crossref: Pastawski, Yoshida, Harlow, Preskill, JHEP 2015(06) 149 → MATCH |
| `haraway1988` | reused: 06-law-instrument (haraway1988) | 10.2307/3178066 | https://api.crossref.org/works/10.2307/3178066 | Crossref: Haraway, Feminist Studies 14(3) 575 (1988) → MATCH (Crossref carries the start page only; bibitem range 575–599 kept) |
| `harremadden1998` | reused: 06-law-instrument (harremadden1975) | — | https://api.crossref.org/works?query.bibliographic=Harre+Madden+Conceptual+and+natural+necessity | no DOI asserted in the bibitem; Crossref bibliographic search returns no record of this chapter → none added; record describes the 1998 Routledge reprint (ch. 4, pp. 104–119) with the 1975 Blackwell origin in `note` |
| `hauy1784` | authored | — | — | 1784 Paris imprint, no DOI exists (pre-digital); none added |
| `heydeman2016` | authored | arXiv:1605.07639 | https://arxiv.org/abs/1605.07639 | bibitem cites the 2016 preprint → `type: article`, `container-title: arXiv`; the family records (02/05/06) describe the published Adv. Theor. Math. Phys. 22 (2018) 93–176 version, which is recorded in `note` instead of replacing the citation; no DOI added (10.4310/ATMP.2018.v22.n1.a4 belongs to the later journal version) |
| `hirst1993` | authored | — | https://api.crossref.org/works?query.bibliographic=Hirst+Foucault+and+architecture+AA+Files | no DOI asserted; Crossref search returns no record of this article (nearest hit is an unrelated 2013 pamphlet) → no DOI |
| `houde1997` | reused: 06-law-instrument (houdehill1997) | 10.1016/B978-044481862-1.50082-0 | https://api.crossref.org/works/10.1016/B978-044481862-1.50082-0 | Crossref: Houde, Hill, “What do Prototypes Prototype?”, Handbook of Human-Computer Interaction, pp. 367–381 (1997) → MATCH |
| `huggettwuthrich` | reused: 06-law-instrument (huggettwuthrich) | 10.1093/oso/9780198758501.001.0001 | https://api.crossref.org/works/10.1093/oso/9780198758501.001.0001 | Crossref: Wüthrich, Huggett, Out of Nowhere, Oxford University Press (Mar 2025) → MATCH (Crossref lists the authors reversed; bibitem order kept) |
| `julia1990` | reused: 06-law-instrument (julia1990) | 10.1007/978-3-642-75405-0_30 | https://api.crossref.org/works/10.1007/978-3-642-75405-0_30 | family DOI 10.1007/978-3-642-75405-0_3 checked first → resolves to Ooguri, “Conformal Field Theory on a Riemann Surface”, pp. 33–43 = wrong article, DROPPED; correct chapter DOI `_30` verified: Julia, “Statistical Theory of Numbers”, Number Theory and Physics, pp. 276–293 (1990) → MATCH |
| `krautli2016` | authored | — | https://researchonline.rca.ac.uk/1787/ | conference paper with repository URL from the bibitem; Crossref search returns no record → no DOI |
| `lawsonB2005` | authored | — | https://api.crossref.org/works?query.bibliographic=Brian+Lawson+How+Designers+Think+2005+Architectural+Press | no DOI asserted; Crossref’s only “How Designers Think” match is the Routledge (10.4324) e-book reprint, not the cited 2005 Architectural Press 4th ed. → no DOI added |
| `lim2008` | reused: 06-law-instrument (limstoltermantenenberg2008) | 10.1145/1375761.1375762 | https://api.crossref.org/works/10.1145/1375761.1375762 | Crossref: Lim, Stolterman, Tenenberg, ACM TOCHI 15(2) 1–27 (2008) → MATCH; bibitem’s “art. 7” kept in `note` |
| `lindberg2012` | authored | 10.1007/978-3-642-21643-5_13 | https://api.crossref.org/works/10.1007/978-3-642-21643-5_13 | Crossref: Lindberg, Köppen, Rauth, Meinel, in Design Thinking Research, pp. 229–240 → MATCH; Crossref deposits the chapter in 2011 while the bibitem dates the volume 2012 (recorded in `note`) |
| `liu2021` | authored | 10.1038/s41467-021-25477-8 | https://api.crossref.org/works/10.1038/s41467-021-25477-8 | Crossref: Liu, Dehmamy, Chown, Giles, Wang, Nature Communications 12 (2021) → MATCH |
| `luczak2017` | reused: 06-law-instrument (luczak2016) | 10.1016/j.shpsb.2016.11.002 | https://api.crossref.org/works/10.1016/j.shpsb.2016.11.002 | Crossref: Luczak, “Talk about toy models”, Stud. Hist. Phil. Mod. Phys. 57, 1–7 (2017) → MATCH; online-first 2016 noted |
| `maclane1971` | authored | — | https://api.crossref.org/works?query.bibliographic=Mac+Lane+Categories+for+the+Working+Mathematician | no DOI asserted; Crossref’s Mac Lane records are for the 1978 2nd ed. (10.1007/978-1-4757-4721-8), a different edition from the cited 1971 1st ed. → no DOI added |
| `mactutorargand` | reused: 01-hilbert-polya (mactutor_argand) | — | https://mathshistory.st-andrews.ac.uk/Biographies/Argand/ | web page; family record re-keyed, site split into `container-title` + publisher, `accessed` 4 November 2026 added from the bibitem; year 2000 from the family record (bibitem gives no year) |
| `maldacena1998` | reused: 06-law-instrument (maldacena1998) | 10.4310/atmp.1998.v2.n2.a1 | https://api.crossref.org/works/10.4310/atmp.1998.v2.n2.a1 | Crossref: Maldacena, Adv. Theor. Math. Phys. 2(2) 231–252 (1998) → MATCH (International Press prefix 10.4310 is registered with Crossref) |
| `manin1995` | reused: 06-law-instrument (manin1995) | — | — | no DOI asserted in the bibitem; Astérisque 228 (1995) has no DOI → none added; family record’s seminar note kept |
| `manin2004` | reused: 06-law-instrument (manin2004) | 10.1007/978-3-642-18908-1_23 | https://api.crossref.org/works/10.1007/978-3-642-18908-1_23 | Crossref: Manin, “Real Multiplication and Noncommutative Geometry (ein Alterstraum)”, in The Legacy of Niels Henrik Abel, pp. 685–727 (2004) → MATCH |
| `manin2008` | reused: 06-law-instrument (manin2008) | arXiv:0809.1564 | https://arxiv.org/abs/0809.1564 | preprint (`type: article`, `container-title: arXiv`); family DOI 10.48550/arXiv.0809.1564 DROPPED: HTTP 404 in Crossref |
| `manin2013` | reused: 01-hilbert-polya (manin13) | 10.1134/S2070046613040055 | https://api.crossref.org/works/10.1134/S2070046613040055 | Crossref: Manin, “Numbers as functions”, p-Adic Numbers, Ultrametric Analysis and Applications 5(4) 313–325 (2013) → MATCH |
| `march1991` | authored | 10.1287/orsc.2.1.71 | https://api.crossref.org/works/10.1287/orsc.2.1.71 | DOI absent from the bibitem; found and verified in Crossref: March, “Exploration and Exploitation in Organizational Learning”, Organization Science 2(1) 71–87 (1991) → MATCH; added |
| `marolfmaxfield2020` | reused: 06-law-instrument (marolfmaxfield2020) | 10.1007/JHEP08(2020)044 | https://api.crossref.org/works/10.1007/JHEP08(2020)044 | Crossref: Marolf, Maxfield, JHEP 2020(08) 044 → MATCH |
| `mason2015` | reused: 06-law-instrument (neocopenhagen2015) | 10.1179/1572513814Y.0000000009 | https://api.crossref.org/works/10.1179/1572513814Y.0000000009 | Crossref: Mason, Journal of Critical Realism 14(2) 137–163 (2015) → MATCH |
| `meinelleifer2012` | authored | 10.1007/978-3-642-21643-5_1 | https://api.crossref.org/works/10.1007/978-3-642-21643-5_1 | Crossref: Meinel, Leifer, “Design Thinking Research”, in Design Thinking Research, pp. 1–11 → MATCH; Crossref deposit year 2011 vs bibitem 2012 recorded in `note` |
| `mermin1989` | authored | 10.1063/1.2810963 | https://api.crossref.org/works/10.1063/1.2810963 | DOI absent from the bibitem; a first candidate 10.1063/1.2811057 was REJECTED (Crossref: José, “One-Dimensional Conductors”, Phys. Today 42(6) 76–77 = wrong article); correct DOI found via Crossref bibliographic search and verified: Mermin, “What’s Wrong with this Pillow?”, Phys. Today 42(4) 9–11 (1989) → MATCH; added |
| `monge1799` | authored | — | — | 1799 Baudouin imprint, no DOI exists; Crossref’s Monge “Géométrie descriptive” records are the 1811 Klostermann edition (family record 01-hilbert-polya/monge1811geometrie), a different edition → not reused, no DOI |

#### Tally
- cite keys: 29 · authored: 12 · reused: 17
- DOIs carried by the records: 18 · verified against Crossref: 18 · unverifiable against Crossref: 0
- Wrong DOIs found and dropped: 2 — `julia1990` family DOI `10.1007/978-3-642-75405-0_3` (resolves to Ooguri’s chapter, pp. 33–43; corrected to verified `_30`), `manin2008` family DOI `10.48550/arXiv.0809.1564` (HTTP 404 in Crossref). One rejected candidate DOI (`mermin1989`) never entered a record.
- 11 keys carry no DOI (none in the bibitem, none invented): `harremadden1998`, `hauy1784`, `heydeman2016`, `hirst1993`, `krautli2016`, `lawsonB2005`, `maclane1971`, `mactutorargand`, `manin1995`, `manin2008`, `monge1799`.
- Reused sources (17): from 06-law-instrument — `gubser2017`, `happy2015`, `haraway1988`, `harremadden1998`, `houde1997`, `huggettwuthrich`, `julia1990`, `lim2008`, `luczak2017`, `maldacena1998`, `manin1995`, `manin2004`, `manin2008`, `marolfmaxfield2020`, `mason2015`; from 01-hilbert-polya — `mactutorargand`, `manin2013`.
- Crossref rate limiting (HTTP 429) required spaced retries; every DOI above eventually returned a matching Crossref record.
- No file inside `this repository` was written.

---

### Pass 6 — DOI gap check, the 15 records that carried no DOI

### Evidence table — worker 6 (DOI gap check, 15 records of `w6_doigap.md`)

- Records file: `doigap_w6.json` — JSON array of 7 CSL-JSON replacement records (every field of the current record kept, plus `DOI` and `URL` = `https://doi.org/<DOI>`).
- Method: Crossref REST search (`https://api.crossref.org/works?...`) and doi.org handle resolution (`https://doi.org/api/handles/<DOI>`), both through the donsetch MCP `web_search` / `web_fetch` tools; web searches used only to confirm the absence of a DOI.
- A DOI was accepted only when the authority metadata matched the record (same title, authors, venue, year/volume/pages). Candidates resolving to a different object were rejected (see notes on `farish1822` and `susskind2003`).
- `restored` verdict = the DOI was previously carried by this repository's own `citation.csl.json` and was lost: at the scaffold base (the donor's `06-law-instrument@c1cc39a` snapshot, 199 records) only `saad2019` among these 15 keys had a DOI (`10.48550/arXiv.1903.11115`); the current file (179 records) has none. No file inside `this repository` was written (read-only `git show` / file reads).
- Note: for the three arXiv records (`saad2019`, `witten2001`, `susskind2003`) the pre-existing `URL` field (arXiv abs link) is set to the required `https://doi.org/<DOI>` value; the arXiv identifier stays in `note` and `container-title`.

| key | verdict | DOI | authority URL that confirmed it |
|---|---|---|---|
| `ryu2006` | DOI added | 10.1103/PhysRevLett.96.181602 | https://api.crossref.org/works?filter=doi:10.1103/PhysRevLett.96.181602&select=DOI,title,author,volume,page,issued (Crossref: Ryu & Takayanagi, “Holographic Derivation of Entanglement Entropy from the anti–de Sitter Space/Conformal Field Theory Correspondence”, Phys. Rev. Lett. 96, 2006-05-09) + https://doi.org/api/handles/10.1103/PhysRevLett.96.181602 → https://link.aps.org/doi/10.1103/PhysRevLett.96.181602 |
| `brown2008` | no DOI exists | — | https://api.crossref.org/works?query.title=Design+thinking&query.author=Brown&query.container-title=Harvard+Business+Review&filter=from-pub-date:2007-01-01,until-pub-date:2009-12-31 (no HBR record; Crossref indexes no Harvard Business Review articles at all — https://api.crossref.org/works?query.container-title=Harvard+Business+Review) and web search found only https://hbr.org/2008/06/design-thinking, which carries no DOI |
| `schellekens2013` | DOI added | 10.1103/RevModPhys.85.1491 | https://api.crossref.org/works?filter=doi:10.1103/RevModPhys.85.1491&select=DOI,title,author,volume,page,issued (Crossref: A. N. Schellekens, same title, Rev. Mod. Phys. 85, 1491–1540, 2013-10-02) + https://doi.org/api/handles/10.1103/RevModPhys.85.1491 → https://link.aps.org/doi/10.1103/RevModPhys.85.1491 |
| `dorst2003` | no DOI exists | — | https://api.crossref.org/works?query.title=The+problem+of+design+problems&query.author=Dorst (58 hits, none is the 2003 DTRS-6 chapter; only the unrelated 2004 J. Design Research article 10.1504/jdr.2004.009841) + web search: https://research.tue.nl/en/publications/the-problem-of-design-problems and the DTRS-6 PDF at creativityandcognition.com — no DOI anywhere |
| `abernathy1978` | no DOI exists | — | https://api.crossref.org/works?query.bibliographic=Patterns+of+industrial+innovation+Abernathy+Utterback+Technology+Review+1978 (no record for the 1978 Technology Review article; only the 1975 Omega article 10.1016/0305-0483(75)90068-7) + web search (Google Scholar/Scholar citations list the article without any DOI) |
| `schubring2001` | no DOI exists | — | https://api.crossref.org/works?query.bibliographic=Argand+and+the+early+work+on+graphical+representation+Schubring+Lutzen+Matematisk-fysiske+Meddelelser (no match) + web search: Isis record https://stagingisis.isiscb.org/p/isis/citation/CBB000650832/ and WorldCat entry carry no DOI |
| `saad2019` | restored | 10.48550/arXiv.1903.11115 | https://doi.org/api/handles/10.48550/arXiv.1903.11115 → https://arxiv.org/abs/1903.11115 (exactly the record's own URL/title); DOI also carried by this repository's earlier `citation.csl.json` (the scaffold base) and by sibling verified records in 02-odd-zeta, 03-crystalline-worldsheet, 05-kk-golden-throat and 06-law-instrument |
| `wensveen2014` | DOI added | 10.4324/9781315758466-25 | https://api.crossref.org/works?filter=doi:10.4324/9781315758466-25&select=DOI,title,author,container-title,page,issued,publisher (Crossref: Stephan Wensveen, Ben Matthews, “Prototypes and prototyping in design research”, The Routledge Companion to Design Research, pp. 262–276, Routledge, 2014-10-17) + https://doi.org/api/handles/10.4324/9781315758466-25 → https://www.taylorfrancis.com/books/9781317636250/chapters/10.4324/9781315758466-25 |
| `murrayvonneumann1936` | DOI added | 10.2307/1968693 | https://api.crossref.org/works/10.2307/1968693/transform/application/x-bibtex (Crossref/JSTOR: “On Rings of Operators”, Murray & v. Neumann, The Annals of Mathematics 37(1), Jan 1936, p. 116 — the record's 37(1): 116–229) + https://doi.org/api/handles/10.2307/1968693 → https://www.jstor.org/stable/1968693?origin=crossref |
| `witten2001` | DOI added | 10.48550/arXiv.hep-th/0106109 | https://doi.org/api/handles/10.48550/arXiv.hep-th/0106109 → https://arxiv.org/abs/hep-th/0106109 (exactly the record's own URL/title); also carried by sibling verified records in 03-crystalline-worldsheet (Witten01dS) and 05-kk-golden-throat (Wit01) |
| `jaffewitten2006` | no DOI exists | — | https://api.crossref.org/works?query.title=Quantum+Yang-Mills+theory&query.author=Jaffe&filter=from-pub-date:2006-01-01,until-pub-date:2007-12-31 (no Jaffe–Witten chapter) and https://api.crossref.org/works?query.bibliographic=The+Millennium+Prize+Problems+Carlson+Jaffe+Wiles+American+Mathematical+Society (the AMS book and its chapters are not registered in Crossref); web search found only claymath.org PDFs, no DOI |
| `sayer1981` | no DOI exists | — | https://api.crossref.org/works?query.bibliographic=Abstraction+a+realist+interpretation+Sayer+Radical+Philosophy+1981 (no match) + web search: the Radical Philosophy archive https://www.radicalphilosophy.com/tag/abstraction (RP 028, Summer 1981) carries no DOI |
| `susskind2003` | DOI added | 10.48550/arXiv.hep-th/0302219 | https://doi.org/api/handles/10.48550/arXiv.hep-th/0302219 → https://arxiv.org/abs/hep-th/0302219 (exactly the record's own URL/title). REJECTED candidate: 10.1017/CBO9781107050990.018 (carried by sibling records 03-crystalline-worldsheet / 05-kk-golden-throat) — it resolves to the chapter in *Universe or Multiverse?*, Cambridge University Press 2007, pp. 247–266, i.e. a different venue and year from the 2003 arXiv preprint this record cites |
| `farish1822` | no DOI exists | — | https://api.crossref.org/works?query.bibliographic=On+isometrical+perspective+William+Farish+Transactions+Cambridge+Philosophical+Society (no record for the 1822 article). REJECTED candidate: 10.1163/9789004460409_mor2-b29501751 — Crossref metadata (https://api.crossref.org/works?filter=doi:10.1163/9789004460409_mor2-b29501751) shows type `dataset`, container “Mathematics General Collection”, publisher Walter de Gruyter/Brill, no year, no author — a database entry, not the 1822 *Transactions of the Cambridge Philosophical Society* 1: 1–19 article. Web search found no DOI for the original article |
| `brenner2016` | no DOI exists | — | https://api.crossref.org/works?query.container-title=Design+Thinking+for+Innovation&filter=prefix:10.1007,from-pub-date:2016-01-01,until-pub-date:2016-12-31 — the book 10.1007/978-3-319-26100-3 has chapters `_1`–`_14` (pp. 3–219) but no Foreword/front-matter chapter; https://api.crossref.org/works?query.title=Foreword&query.author=Brenner&filter=prefix:10.1007,from-pub-date:2016-01-01,until-pub-date:2016-12-31 returns 0 results |

#### Tally

- cite keys: 15 · **DOI added: 6** (`ryu2006`, `schellekens2013`, `wensveen2014`, `murrayvonneumann1936`, `witten2001`, `susskind2003`) · **restored: 1** (`saad2019`) · **no DOI exists: 8** (`brown2008`, `dorst2003`, `abernathy1978`, `schubring2001`, `jaffewitten2006`, `sayer1981`, `farish1822`, `brenner2016`).
- Records written to `doigap_w6.json`: **7** = 6 added + 1 restored; 7 + 8 = 15.
- No DOI was found that resolves to a different work and is kept; two candidates were explicitly rejected on that ground (`farish1822` Brill/De Gruyter dataset entry, `susskind2003` CUP 2007 chapter).
- Correction to the working assumption: `murrayvonneumann1936` was expected to predate DOIs, but JSTOR registered 10.2307/1968693 for exactly this article (Crossref metadata + doi.org resolution), so it gains a DOI. `abernathy1978` and `farish1822` genuinely have none.
- No file inside `this repository` was written.
