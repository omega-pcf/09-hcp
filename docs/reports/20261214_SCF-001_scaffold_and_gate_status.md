# SCF-001 — Scaffold of 09-hcp: donor, method, decisions, census, script runs and gate status

| Field | Value |
|---|---|
| **id** | `SCF-001` |
| **title** | Scaffold of 09-hcp: donor, method, decisions, census, script runs and gate status |
| **status** | applied |
| **date** | 2026-12-14 |
| **version** | 1.0 |

**Scope.** This report records the first scaffold of `09-hcp`: what
arrived from the operator, how the repository was built, the decisions the
scaffold took, the census of the delivered manuscript, the execution of
the round's script, and the measured state of every gate as of commit
`63437e7` (the ledgers). It deliberately does not touch the four waves of
the merge plan — the bibliography records, the `\witness` migration, the
Python suite fold and the class conversion — each of which is re-surfaced
under *Open, in order*.

## 1. What arrived

Four files, delivered by the operator in the 2026-12-14 round and
committed byte-exact under their delivery names in `chore: add manuscript
sources as received` (`a165662`, 17 files, +9477):

| file | bytes | local mtime | sha256 |
|---|---:|---|---|
| `holographic_celestial_palace.tex` | 260809 | 2026-12-14 17:37:20 -0600 | `358574d465b6c55757387835e45e334e7cf66e67d05585f8edcd12c6e49f9cf0` |
| `reproduce_hcp_v1.py` | 480939 | 2026-12-14 17:37:22 -0600 | `a9b43397b50da28e9d66a0484aadb5f50223ed167f847cacf43d490a0cce3016` |
| `LEEME.md` | 1895 | 2026-12-14 20:26:42 -0600 | `cbb0fcbb4a97db087e7486738ce969ed162ca36cb8fddbdb25cfa4e10351c1f9` |
| `figuras_hcp.zip` | 10901946 | 2026-12-14 20:26:44 -0600 | `40582b4539ce9c5509ce937a727fd79facbfd1f880e6750e47ddf41b294ba68f` |

The zip carries 19 entries (11482311 bytes uncompressed): the fifteen
figures under `figuras_hcp/figuras/`, the script and `LEEME.md`; its
newest internal entry is `reproduce_hcp_v1.py` at 2026-12-14 20:26.

The layout commit `ddf63ff` then promoted the content to the build path
— 16 rename entries, 0 content changes: `holographic_celestial_palace.tex`
→ `main.tex`, `figuras/` → `images/`. `reproduce_hcp_v1.py` stays at the
repository root under its delivery name until the fold. The round is
never edited in place: the two commits are its version handle.

## 2. Scaffold: method and donor

A depth-1 clone of `07-rep-wh` taken over the local file transport →
`09-hcp`, the shallow boundary converted to a parentless root before any
publish:
root `c1c12f4` (2026-12-13 16:33 -0600, the donor's tip timestamp),
remote stripped, `git fsck --full` clean, `git rev-list --count HEAD` = 8
commits over exactly one root, `git remote -v` empty. The repository is
local only: no remote, no tag, no release, no Zenodo record.

**Donor = `07-rep-wh` @ `5ba6165`.** Evidence: the pinned set (50 files
of `scripts/shared-files.json`) is byte-identical across every canonical
sibling — sha256 of all 50 files compared in `01`…`05-kkgt`, `06`, `07`,
`08`, 0 diffs — so the donor choice costs nothing family-wide; `07` is
the most recent scaffold before `08-sp-clock` (same day, from `06`); and
its shape matches this round: no Lean, no Python suite, and a figure
registry that this scaffold emptied to match a figures-as-assets round.

**Carried over:** the pipeline (`scripts/`), the tooling, the generic
docs, `LICENSE`, `.gitignore`, `uv.lock`, and `pnpm-lock.yaml` — the
lockfile is gitignored in the family, so it was copied from the donor
(family rule: copy, never re-resolve from the network); `pnpm install
--frozen-lockfile` exits 0 against it.

**Left behind** (`chore(scaffold): take the pipeline shell from
07-rep-wh by shallow clone`, `87acc24`, 25 files, +2 −10151): the
donor's manuscript, `citation.csl.json`, `src/bibliography.bib`,
`.zenodo.json`, `CHANGELOG.md`, `checksums.txt`, `build/`,
`docs/counts.md`, `docs/figures.md`, `docs/generated/witness-inventory.md`,
the eight donor reports with their index emptied, and the two figure
generators (`background`, `levels_clock`) with their registry imports.

**Name:** `09-hcp` — the operator's proposal: the family numbering
continues after `08-sp-clock`, slug is terse.

## 3. Decisions

| Question | Decision | Evidence |
|---|---|---|
| Scaffold method | Shallow `file://` clone, remote stripped, boundary converted to a parentless root *before* the first publish | fsck clean, one root `c1c12f4`, empty `git remote -v` (§2) |
| Donor | `07-rep-wh` @ `5ba6165` | pinned set byte-identical across all siblings (0 diffs); most recent scaffold; shape match (§2) |
| Title | As dictated by the principal author, applied in `0825cf9`: *holographic* (the manuscript's own spelling), the `: ` join, `$\F_1$` in tex / 𝔽₁ in metadata, *Programme* | the operator's directiva and the subsequent clarify answer fixing the British spelling; `package.json.description` carries it verbatim (identity-parity green) |
| Byline | The four authors in the manuscript's own order — González García (Jorge Armando), González García (Víctor Manuel), Dressler Pérez (Itzel Marion), García Ordóñez (Luz María); names, ORCIDs and affiliations verbatim from the family roster | field-by-field diff against `07-rep-wh/CITATION.cff`: identical values, order = the round's `\author` order. The delivered `\author` block prints one institution for all four authors, while the roster carries Dressler Pérez as *Independent Researcher*: the metadata follows the roster (family rule), the manuscript block stays as delivered, and the per-author `\address` blocks of the amsart conversion reconcile the two |
| Bibliography | The delivered `thebibliography` (178 `\bibitem`) is kept for this pass — explicit order of the operator: first pass hardcoded as delivered; the records migrate into `citation.csl.json` + `package.json` shell in the merge wave | the operator's instruction; `build` and `metadata` stay fatal today (`Missing source: citation.csl.json`) |
| Witness migration | Owed to the merge wave (after citations) | census: 137 `\tier`, 0 `\testref`, 0 `\witness` (§4); the operator's merge plan lists `\witness` after the records |
| Python suite | Deferred: `verify:py` and `test` absent from `package.json`; the round's script is executed at the scaffold (§5) but is not yet a suite; `sympy` and `cairocffi` are owed as declared dependencies | `pyproject.toml` keeps the donor's four dependencies — a dependency is never added just to make a script run; both packages were supplied ephemerally with `uv run --with` and measured (§5) |
| Figures | Fifteen delivered assets in `images/`, fifteen `\includegraphics` references, empty generator registry; `generate:figures` exits 0 with nothing to write | measured (§6); `\graphicspath{{images/}}` joined the frontmatter step in `fa1bd39` — a delivered article-class manuscript rarely carries it, and without it no figure resolves |
| Round placement | Four files committed byte-exact under delivery names, then promoted to build paths in a separate layout commit | `a165662` (+9477, no edits) → `ddf63ff` (renames only) |
| Script vs. the rename | As delivered the script opens `holographic_celestial_palace.tex` by name (two sites: the article-dir heuristic at line 30, `sprint85` at line 2979). Run 1 died there; run 2 bridges the rename with an untracked symlink that was removed afterwards | measured (§5); the fold wave repoints both sites at `main.tex` |
| Received date | December 14, 2026 — the round's own delivery date (tex mtime 17:37, zip mtime 20:26, newest internal entry 20:26) | family rule: the received date is the oldest record's publication_date; it is set canonically by the first deposit |
| Family text that names a count | `docs/witness-contract.md` (pinned) says "pinned in all seven repositories", and `scripts/shared-files.json` enumerates the family through `07-rep-wh`; both are family-wide work (port + manifest refresh in every repository), not local edits | editing the pinned contract here would break `manifest:check`; nine repositories exist from this scaffold |

## 4. The delivered manuscript, measured

Census of `main.tex` (the title, date, keyword and preamble edits of the
frontmatter step touch none of the counted structures; the file is 260809
bytes as received):

| Property | Value |
|---|---|
| Class | `article` (11pt) |
| Sections / subsections | 6 / 30 |
| `\label` anchors | 187 |
| Displayed equations (`equation`) | 81 |
| Inline math spans | 2142 |
| Figure environments / `\includegraphics` | 15 / 15 |
| Bibliography | 1 `thebibliography`, 178 `\bibitem`, 379 `\cite` in all forms |
| Distinct cited keys / cited without an entry / entries never cited | 178 / 0 / 0 |
| Witness marks | 137 `\tier`, 0 `\testref`, 0 `\witness` |
| `\Lean` occurrences | 6 |
| Table environments | 0 |
| Bytes (as received) | 260809 |

## 5. The delivered script, executed at the scaffold

Both runs used the repository's own environment: `uv run --with sympy
--with cairocffi python reproduce_hcp_v1.py` — the pyproject dependencies
resolve to numpy 2.4.4, scipy 1.17.1, matplotlib 3.11.2, mpmath; `sympy`
and `cairocffi` arrive ephemerally (owed with the suite), pillow 12.2.0
comes with matplotlib.

| run | bridge | result |
|---|---|---|
| 1 (as delivered) | none | **exit 1 after 237 s**: `FileNotFoundError` at line 2979 — `sprint85` opens `holographic_celestial_palace.tex`, renamed at layout; the log runs to T265, every printed line `OK` |
| 2 | `ln -sfn main.tex holographic_celestial_palace.tex` (untracked; removed after the run) | **exit 0 in 808 s**: `319 comprobaciones; 319 OK; fallas: ninguna`; all fifteen figures written |

### Regenerated vs delivered figures

The delivered assets in `images/` are canonical; the regenerated copies
were compared and then deleted (root outputs are not part of the tree).

- **Byte-identical: 0 of 15.**
- **PDFs (6):** same Creator/Producer (Matplotlib v3.11.2) and same page
  geometry on both sampled (`612 × 640.8 pts`, `1172.78 × 1443.24 pts`);
  the embedded `CreationDate` differs (delivered Dec 14, regenerated at
  run time) and the byte size runs ~2.5 % higher.
- **PNGs (9):** same DPI and same `Software` metadata (matplotlib
  3.11.2) on both sides. The tight-bbox canvas matches on 5 of 9
  (`ewald2d`, `ewald3d`, `smith`, `superspace`, `palace`) and differs on
  4 (`diamond` 967 vs 965 wide; `dof` 2344×1127 vs 2278×1141; `levels`
  3441×4126 vs 3429×4125; `reading` 2648×1033 vs 2574×1045). Where the
  canvas matches, the differing pixels run 0.06–1.62 % (palace 1.43 %,
  mean|Δ| ≤ 1.38).
- **Hypothesis (labeled):** the canvas and pixel differences track the
  numerical stack — the author's numpy/scipy versions are unrecorded, and
  tight-bbox canvases move with data-derived artist extents. Verifying
  needs the author's exact lock; it is an open item (§7), and until then
  the regenerated figures prove only that the script runs green here, not
  that it reproduces the shipped bytes.

## 6. Gate status (measured at `63437e7`)

| Gate | Result |
|---|---|
| `pnpm install --frozen-lockfile` | exit 0 against the copied donor lockfile |
| `pnpm run type-check` | exit 0 |
| `pnpm run test:build` (= `pnpm run verify`) | **34 of 34 pass**, 0 fail, 0 skip (dev-identifier, build-date, atomic-pdf-swap, preprint-notes, keywords-parity, identity-parity, release-config) |
| `pnpm run selfcitations:check` | exit 0 — README regions match the rendered output; clean `v0.1.0` token inside `\texttt{…}` |
| `pnpm exec tsx scripts/tasks/parity.ts` | exit 0 — SPEC-004 contract holds: script keys present, exactly one version marker pair, committed token = package.json's `v0.1.0` |
| `pnpm run counts:check` | exit 0 — testref.occurrences 0, testref.distinct 0, images.files 15 |
| `pnpm run inventory:check` | exit 0 — census matches (0 witness marks over one tracked source) |
| `pnpm run manifest:check` | **red, expected**: `.zenodo.json` documented as excluded but missing — 1 problem across 50 shared files and 10 exclusions; the file returns with the citation sync |
| `pnpm run csl:check` | explicit skip, exit 0 — no `citation.csl.json` |
| `pnpm run validate` | **red through `manifest:check`** — selfcitations:check, parity, counts:check and inventory:check green in the same run; `csl:check` and `verify` green standalone |
| `pnpm run build` | **fatal, expected**: `[Fatal] Sync failed: Missing source: citation.csl.json` |
| `pnpm run metadata` | same fatal — the hand-written `CITATION.cff` cannot yet be proven derived; that proof rides with the citation wave |
| `pnpm run generate:figures` | exit 0, nothing written; `--list` empty (no generator registered) |
| `reproduce_hcp_v1.py` | **319 of 319 OK**, 0 failures (run 2, bridged; §5) |

## 7. Open, in order

1. **Citations.** Author the records into `citation.csl.json` (jsoncsl
   origin, per the merge plan) with `package.json` as the shell; replace
   the `thebibliography` block with the family `\printbibliography`. The
   sync then regenerates `CITATION.cff` (proving the hand-written copy
   derived), `.zenodo.json` (closing `manifest:check`) and
   `src/bibliography.bib`. Closes `build`, `metadata`, `csl:check` and
   `manifest:check`.
2. **Witness migration.** The 137 `\tier` marks become `\witness` marks
   (operator's merge order); the census and
   `docs/generated/witness-inventory.md` fill with real rows.
3. **Verification suite.** Fold `reproduce_hcp_v1.py` into `tests/` as
   assertions over values (never on printed stdout), declare `sympy` and
   `cairocffi` in `pyproject.toml` with a pytest group, wire `verify:py`,
   and repoint the script's two `holographic_celestial_palace.tex` sites
   at `main.tex` (the bridge symlink of this scaffold then stays gone).
4. **Figure reproducibility.** Record the author's numpy/scipy lock or
   compare structurally: today the regenerated figures match the
   delivered assets in geometry and metadata but not in bytes (0 of 15);
   `images/` stays canonical until then.
5. **Class conversion.** `article` → `amsart` + biblatex with a written
   plan before `main.tex` is touched (the `MRG-001` pattern); the
   per-author `\address` blocks reconcile the delivered
   single-institution byline with the roster.
6. **Publishing.** Local only today: no remote, no tag, no release, no
   Zenodo record. The boundary is already parentless (root `c1c12f4`,
   `fsck` clean, 8 commits over one root, empty `git remote -v`), so the
   first push needs no rewrite; tags, `pnpm run release` and any deposit
   are separately ordered.

---

## Related documents

- `docs/witness-contract.md` §6 — the report convention this report instantiates (`docs/citations.md` §8 is only its index).
- `docs/reports/README.md` — naming, header and index of the reports of this repository.
