# docs/reports/ — specific reports

| Field | Value |
|---|---|
| **Document** | `docs/reports/README.md` |
| **Status** | In force |
| **Version** | 1.0 (generic template + local index) |
| **Date** | 2026-11-17 |
| **Scope** | The reports convention of the family: what a report is, how it is named and headed, and the index of the reports of *this* repository |

Reports are the *specific* material of the documentation: per-site
inventories, decision logs, verdict tables, audits and incident records
tied to one repository state. The generic, portable documents live one
level up in `docs/` (`README.md`, `architecture.md`, `citations.md`,
`figures.md`, `installation.md`, `style-guide.md`, `usage.md`,
`witness-contract.md`, `style/grammar.md`); a report is what a generic
rule *refers to* for its concrete instances. Anything tied to one
repository state goes here — never to a document at the `docs/` root: the
applied inventory of the placement criterion, the counters, the verdicts
and the pending rows are archived here, and the documents at the `docs/`
root are rules and rationale only.

## Naming

`YYYYMMDD_<ID>_<slug>.md` — ISO date of the report, stable id, slug in
kebab-case. The id is `<AREA>-<NNN>` with a sequence number that never
reuses a retired number; the area names the concern, e.g. `DEC`
(decisions), `WIT` (witness), `FIG` (figures), `AUD` (audits), `CIT`
(citations), `MRG` (merges), `SEC` (sections). A proposal that changes
the pipeline or a shared artifact is not a report: it is a specification
under `docs/specs/`, same naming, `SPEC-NNN` id.

## Report header

Every report opens with its title and an ISO field table:

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <applied / report only / snapshot / pending — the honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |
```

A scope paragraph follows, naming the repository and, where relevant, the
commit the report was written from. Statuses are never optimistic: a
report that changed nothing says `report only`, and a row left to the
author says so.

## Index

The index of the reports of this repository is the table at the end of
this file, under *Reports of this repository*. Its columns are
`id · title · status · date · file`, one row per report, ordered by date.

## Snapshots

Reports are snapshots: their line numbers refer to the manuscript as
written and move with concurrent editing; the sentence tail (or the id)
identifies each site. A report is never edited to follow the manuscript —
a later state is a later report.

---

## Template for a new report

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |

**Scope.** <what this report holds, which repository, which commit if it
matters, and what it deliberately does not touch.>

<Body: the inventory, the table, the verdicts, the incident — with the
evidence and the method.>

---

## Related documents

- `docs/witness-contract.md` §6 — the generic rule this report instantiates (`docs/citations.md` §8 is only its index).
- `docs/witness-contract.md` — why the device exists.
```

---

## Reports of this repository

| id | title | status | date | file |
|---|---|---|---|---|
| `SCF-001` | Scaffold of 07-rep-wh: donor, method, layout and gate status | applied | 2026-12-05 | [20261205_SCF-001_scaffold_and_gate_status.md](20261205_SCF-001_scaffold_and_gate_status.md) |
| `CIT-001` | The 179 reference records of `citation.csl.json` and their per-row verification | applied | 2026-12-05 | [20261205_CIT-001_179_record_verification.md](20261205_CIT-001_179_record_verification.md) |
| `RND-001` | Receipt of the complete provenance (`build_articulo_presentacion_v1_en.zip`) and of the figure assets | applied | 2026-12-05 | [20261205_RND-001_complete_provenance_and_figure_assets.md](20261205_RND-001_complete_provenance_and_figure_assets.md) |
| `AUD-001` | The four-pass verification of the citation layer: missing DOIs, double-check of the changed records, citation-to-manuscript correspondence | applied | 2026-12-06 | [20261206_AUD-001_four_pass_verification_of_the_citation_layer.md](20261206_AUD-001_four_pass_verification_of_the_citation_layer.md) |
| `DEC-001` | Decisions that belong to the principal author: the citation provenance of one quotation and two DOI conflicts | all three rows resolved 2026-12-06 | 2026-12-06 | [20261206_DEC-001_open_decisions.md](20261206_DEC-001_open_decisions.md) |
| `MRG-001` | Conversion of the delivered `article` manuscript to the family's `amsart` and biblatex shape | applied | 2026-12-06 | [20261206_MRG-001_class_and_bibliography_conversion.md](20261206_MRG-001_class_and_bibliography_conversion.md) |
| `PEND-001` | Wave status of this repository: closed, open, blocked | live list | 2026-12-06 | [20261206_PEND-001_wave_status.md](20261206_PEND-001_wave_status.md) |
| `HAND-001` | Handoff: the real changes in the repository and the decisions still open for the principal author | current | 2026-12-06 | [20261206_HAND-001_handoff.md](20261206_HAND-001_handoff.md) |
