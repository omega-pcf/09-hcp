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
| `SCF-001` | Scaffold of 09-hcp: donor, method, decisions, census, script runs and gate status | applied | 2026-12-14 | [20261214_SCF-001_scaffold_and_gate_status.md](20261214_SCF-001_scaffold_and_gate_status.md) |
| `FIG-001` | Reproducibility of the fifteen delivered figures | applied | 2026-12-15 | [20261215_FIG-001_figure_reproducibility.md](20261215_FIG-001_figure_reproducibility.md) |
| `MRG-001` | Plan for the class and bibliography conversion of `main.tex` | plan | 2026-12-15 | [20261215_MRG-001_class_and_bibliography_conversion_plan.md](20261215_MRG-001_class_and_bibliography_conversion_plan.md) |
| `CIT-001` | The citation source of this repository: 178 records hand-written from the bibitems, the merge audits, the family observations | applied | 2026-12-15 | [20261215_CIT-001_178_record_verification.md](20261215_CIT-001_178_record_verification.md) |
| `AUD-001` | The independent passes over the citation layer: re-check and correspondence, every row disposed, the unverifiable list | applied | 2026-12-15 | [20261215_AUD-001_three_pass_verification_of_the_citation_layer.md](20261215_AUD-001_three_pass_verification_of_the_citation_layer.md) |
| `DEC-001` | Three citation sites of `main.tex` awaiting the author's wording or his intended source | pending | 2026-12-15 | [20261215_DEC-001_open_decisions.md](20261215_DEC-001_open_decisions.md) |
| `MRG-002` | The amsart and biblatex conversion applied and measured: the gate table, the float attribution, the duplicate merge | applied | 2026-12-15 | [20261215_MRG-002_class_conversion_execution.md](20261215_MRG-002_class_conversion_execution.md) |
| `DEC-002` | The two floats exceeding the text block: shrink, trim or accept | pending | 2026-12-15 | [20261215_DEC-002_open_float_sizing.md](20261215_DEC-002_open_float_sizing.md) |
| `DEC-003` | What the 137 `\tier` marks become: the `L`/`R` retirement, the gloss block, the meaning of `P` | ruled | 2026-12-15 | [20261215_DEC-003_witness_migration_decisions.md](20261215_DEC-003_witness_migration_decisions.md) |
| `MRG-003` | The `\tier` → `\witness` migration executed: 67 marks retired to prose, 70 converted, the gloss rewritten | applied | 2026-12-15 | [20261215_MRG-003_witness_migration_execution.md](20261215_MRG-003_witness_migration_execution.md) |
| `TST-001` | The 319 checks folded into a pytest suite: structure, `T###` preservation, the thin runner, the gates | applied | 2026-12-15 | [20261215_TST-001_pytest_fold_of_the_reproduction_script.md](20261215_TST-001_pytest_fold_of_the_reproduction_script.md) |
| `AUD-002` | The owed browser-path pass over the 18 unverifiable rows: verdicts, 5 record enrichments, and the refutation that reverted `DEC-001` rows 2–3 | applied | 2026-12-15 | [20261215_AUD-002_unverifiable_rows_extra_pass.md](20261215_AUD-002_unverifiable_rows_extra_pass.md) |
| `CIT-002` | Source traces for the three open attributions: the Δ = 0 / Δ = −1 alternatives, the double copy and cohomology, Hodges | pending | 2026-12-15 | [20261215_CIT-002_source_traces_for_open_attributions.md](20261215_CIT-002_source_traces_for_open_attributions.md) |
| `MRG-004` | Plan for integrating author round 261217-hcp (manuscript v2): the rulings, the intake probe, the conflict classes, the wave plan, and the W8 close | applied | 2026-12-17 | [20261217_MRG-004_v2_round_integration_plan.md](20261217_MRG-004_v2_round_integration_plan.md) |
| `WIT-001` | The 258-site witness migration of round 261217-hcp: 157 converted, 94 retired, 7 no-id-possible, the guard over 350 names | applied | 2026-12-17 | [20261217_WIT-001_witness_migration_execution.md](20261217_WIT-001_witness_migration_execution.md) |
| `AUD-003` | Fresh-eyes remeasurement of the round campaign: 90 claims against the tree at rest, the literal-file audit, the 10 documentation discrepancies | applied | 2026-12-17 | [20261217_AUD-003_fresh_eyes_remeasurement_of_the_round_campaign.md](20261217_AUD-003_fresh_eyes_remeasurement_of_the_round_campaign.md) |
| `HAND-001` | The ART9 cosmological-constant note deposited as received (sha a279a9f3…), its coverage ruling, the traveling flags, the verifica_lambda.py decision | applied | 2026-12-18 | [20261215_handoff_art9_lambda.md](20261215_handoff_art9_lambda.md) |
| `AUD-004` | F1 of the bracket reconciliation: 53 documented rules against the live apparatus — 47 OK, 5 divergences, 1 deferred | applied | 2026-12-20 | [20261220_AUD-004_witness_rule_divergence_checklist.md](20261220_AUD-004_witness_rule_divergence_checklist.md) |
| `WIT-002a` | F2a: the mark-by-mark audit of lines 1-2100 — 58 rows, claim against check against declaration | applied | 2026-12-20 | [20261220_WIT-002a_mark_audit_lines_1_2100.md](20261220_WIT-002a_mark_audit_lines_1_2100.md) |
| `WIT-002b` | F2b: the mark-by-mark audit of lines 2101-end — 45 rows, the arithmetic closing at 103 with F2a | applied | 2026-12-20 | [20261220_WIT-002b_mark_audit_lines_2101_end.md](20261220_WIT-002b_mark_audit_lines_2101_end.md) |
| `WIT-003` | F3: the reconciliation proposals for the operator — mechanical, content and needs-author rows, nothing applied | pending | 2026-12-20 | [20261220_WIT-003_name_reconciliation_proposals.md](20261220_WIT-003_name_reconciliation_proposals.md) |
| `AUD-005` | Coverage and ownership survey of the suite: 356 tests classified (0 empty, 327 wrappers by design, 29 substantive), 317 cited ids with 0 gaps, 39 orphans, the provenance verdict with literal citations — resolved same day: 22 unowned removed, 17 cited kept, suite at 334 with `validate` green | applied | 2026-12-20 | [20261220_AUD-005_test_coverage_ownership_survey.md](20261220_AUD-005_test_coverage_ownership_survey.md) |
| `WIT-004` | Per-claim audit of the P/N classes against the gloss: 100 marks read in context — 0 class errors, 6 marks breaking the gloss's id promise, 9 grouped proposals for the operator | pending | 2026-12-20 | [20261220_WIT-004_pn_class_vs_assurance_audit.md](20261220_WIT-004_pn_class_vs_assurance_audit.md) |
| `CIT-003` | Registry verification of the 194 records: the propagation wave's live pass and its 56 findings | applied | 2026-12-20 | [20261220_CIT-003_registry_verification_propagation.md](20261220_CIT-003_registry_verification_propagation.md) |
