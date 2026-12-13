# Scaffold of 07-rep-wh: donor, method, layout and gate status

| Field | Value |
|---|---|
| **id** | `SCF-001` |
| **title** | Scaffold of 07-rep-wh: donor, method, layout and gate status |
| **status** | applied |
| **date** | 2026-12-05 |
| **version** | 1.0 |

Scope: this repository from its first commit through the scaffold, the
identity, the frontmatter and the generated ledgers, built from the file
delivered as `articulo_presentacion_v1_en.tex` (172346 bytes, mtime
2026-12-05 14:26 CST, sha256
`96e3828042f0645fd844cbd113b66b133579ae5feae013dbf86127fded488dff`).
No remote is configured: nothing was pushed, no tag and no release exist,
and the repository has no Zenodo record.

## Decisions

| Question | Decision | Evidence |
|---|---|---|
| Scaffold method | `git clone --depth 1 file://…` of the newest sibling, with the remote removed immediately after the clone | the operator's ruling for this repository: the history begins at one commit instead of at the donor's full line, and no origin is inherited. The family's earlier scaffolds archived a pinned commit with `git archive`, which carries no history at all; the shallow clone is the variant ordered here. **Converted on publish:** a shallow boundary commit keeps its own parent line in the object, and a receiving repository cannot resolve a parent it never gets, so the push to GitHub was rejected (`did not receive expected object`). The boundary was rewritten into a parentless root — `4ddfe67`, the donor's `06-law-instrument@c1cc39a` snapshot with an import message — and the 42 commits above it replayed onto it with their author dates intact; the repository is no longer shallow and still carries none of the donor's history. |
| Donor | `06-law-instrument`, at `c1cc39a`, the tip of its `main` | the newest sibling by commit date (2026-12-05) |
| Carried over | pipeline, tooling, generic `docs/`, `LICENSE`, `pyproject`/`uv.lock` base, `pnpm-lock.yaml` | `pnpm-lock.yaml` is gitignored, so it was copied from the donor instead of resolved from the network (`references/first-round-scaffold.md` §4). Left behind: the donor's manuscript, `citation.csl.json`, `.zenodo.json`, `CHANGELOG.md`, `checksums.txt`, `build/`, `src/bibliography.bib`, its test suite, its figure inventory, its generated ledgers and its reports. |
| Repository name | `07-rep-wh` (local folder, `package.json`, `CITATION.cff`, `pyproject.toml`, repository URL) | the operator's proposal; the sequence continues the family numbering |
| Round placement | the delivered file is committed as received and then renamed to `main.tex`; no `rounds/` directory | the family rule is that a round is not kept in the tree: its content is promoted to the build path, and only its sha256 and its two commits (the `chore: add manuscript sources as received` receive and the `chore(layout): place received sources at their build paths` place) are recorded — here, in this report and in `README.md` |
| Page-1 date line | the family standard applied to the delivered date: received `December 4, 2026` (the manuscript's own date), `Last modified` printed from `\builddate`, version token `v0.1.0` between the selfcite markers and inside `\texttt{…}` | `parity` and `selfcitations:check` read that line; the delivered line carried the delivery date only |
| Keyword line | the delivered `\noindent\textbf{Keywords:} …` becomes a call to a `\keywords` macro defined in the preamble, with the same printed bytes | `scripts/tests/keywords-parity.test.ts` runs in `test:build` of every repository and reads `\keywords{…}`; the macro definition is dropped when the class conversion brings amsart's own |
| Python suite | none: `verify:py` and `test` are removed from `package.json`, the pytest group and its configuration from `pyproject.toml`, and the lock follows | the manuscript carries no proof and no numerical verification (operator's ruling), so the family contract gives it no `verify:py` — the same shape as a repository whose gates are `type-check` + `test:build` |
| Figures | no generator is registered; the figures are illustrative assets and none is generated | the operator's ruling: the figures carry no data |
| Citations | records are authored per `\\bibitem` and confirmed against Crossref through the donsetch MCP; the wave is the remaining step of this scaffold | see `CIT-001` when it lands |

## The delivered manuscript, measured

Measured on `main.tex` (the received bytes plus the frontmatter of this
repository's own layer):

| Property | Value |
|---|---|
| Sections / subsections / subsubsections | 10 / 8 / 3 |
| `\label` anchors | 23 |
| Displayed equations (`equation`, `gather`) | 5 + 1 `gather` block |
| Inline math spans (`$…$`) | 227 |
| Figure environments | 6 (3 of them TikZ, drawn in the document) |
| `\includegraphics` | 3 — `anamorfosis_cabezas_vector.pdf`, `fig_background.pdf`, `fig_levels_clock.pdf` |
| Tables | 1 `longtable` (the ten works of the program) |
| Bibliography | 179 `\bibitem`, 298 `\cite` in all forms, 179 distinct cited keys |
| Cited key without an entry | 0 |
| Entry never cited | 0 — the bibitem set and the distinct cite-key set are the same 179 keys |
| `\testref` / witness marks | 0 / 0 (no suite, no marks yet) |
| Pages | not measured: the round delivered the source only; the two PDFs in the operator's downloads are earlier versions (2026-11-02 and 2026-11-03) that predate the anamorphosis figure |

## Gate status

Run at the end of the scaffold on a clean tree:

| Gate | Result |
|---|---|
| `pnpm run validate` (selfcitations:check, parity, counts:check, inventory:check, manifest:check, csl:check, verify) | exit 0 — `csl:check` skips while `citation.csl.json` does not exist |
| `pnpm run verify` = `type-check` + `test:build` | exit 0 — 32 node:test cases |
| `pnpm run build` | **citation wave pending**: the citation sync refuses to run while `citation.csl.json` does not exist. The three `\includegraphics` targets now resolve: `fig_background.pdf` and `fig_levels_clock.pdf` — the figures of work 9, cited here as `art9` — were carried byte-identical from the sibling `05-kk-golden-throat/images/` (sha256 `faac0307…` and `44c77277…`), and `anamorfosis_cabezas_vector.pdf` was taken from the page the caption itself cites (`antiquus2026`, `anamorfosis-2.jpg`, 561×403, downloaded 2026-12-05) because the round shipped no figure file and no tree of the family carries it — a PROVISIONAL stand-in, to be replaced by the author's own file if he ships one, and low-resolution at `\textwidth` (~86 dpi). The preamble resolves all three through `\graphicspath{{images/}}`. |

## Open, in order

1. **Citations** — closed the same day: 179 records in
   `citation.csl.json`, green against the schema, the seven DOIs of the
   gap pass applied, and the whole verification recorded per row in
   [`CIT-001`](20261205_CIT-001_179_record_verification.md).
2. **Figure asset** — **Superseded (2026-12-05):** the complete
   provenance delivered all three figures, the plate from the cited page
   was replaced by the round's own vector plate, and the two figures
   carried from `05-kk-golden-throat` by this round's renders — see
   [`RND-001`](20261205_RND-001_complete_provenance_and_figure_assets.md).
3. **Class conversion** — **closed 2026-12-06:** `article` → amsart with
   biblatex and `\printbibliography`, the local `\keywords` macro retired
   with it — see [`MRG-001`](20261206_MRG-001_class_and_bibliography_conversion.md).
