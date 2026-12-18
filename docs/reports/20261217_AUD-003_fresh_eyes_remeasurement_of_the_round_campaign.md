# AUD-003 — Fresh-eyes re-measurement of the round 261217-hcp campaign (MRG-004 + WIT-001 + commit messages)

| Field | Value |
|---|---|
| id | AUD-003 |
| Date | 2026-12-17 |
| Status | applied — report only; **no commit, no push** (the parent commits) |
| Tree at rest | `main` at `6ab9aa9`, `git status --porcelain` clean before and after this audit |
| Scope | every numeric claim in `docs/reports/20261217_MRG-004_v2_round_integration_plan.md` (intake probe + the applied wave sections W1/W2/W3a/W3b/W5a/W6/W7), in `docs/reports/20261217_WIT-001_witness_migration_execution.md`, and in the campaign's commit messages (`git log 9fe99f7^..HEAD`) |
| Method | read-only re-measurement at rest; every gate re-run literally; claims whose baseline is a *historical* state re-measured against `git show <rev>:<path>` (probe = `9fe99f7`, pre-W7 = `29414f4`, v1 fold = `9664f48`, v1 received = `a165662`) |
| Note on side effects | `pnpm run build` was re-run as instructed; it regenerated `build/document-v0.2.0.pdf` and `checksums.txt`, which were restored with `git checkout --` afterwards so the tree is byte-identical to HEAD. `README.md`, `docs/counts.md`, `CITATION.cff`, `.zenodo.json` were regenerated *identically* (no diff). |

Legend: **OK** = measured value equals the claim · **DRIFT** = measured value differs (listed in §Discrepancies) · **N/R** = not re-measurable at rest (historical state), noted inline.

---

## 1. Intake probe claims (plan §"Intake probe", §"Conflict classes", §Bibliography delta, §Figures, §Script and run log)

| # | Claim | Source | Command | Measured | Verdict |
|---|---|---|---|---|---|
| A1 | `hcp_v2.tex` 3,779 lines / 341,712 bytes | plan L28 | `git show 9fe99f7:main.tex \| wc -l` / `wc -c` | 3779 / 341712 | OK |
| A2 | 195 `\bibitem` keys | plan L32 | `git show 9fe99f7:main.tex \| grep -c '\\bibitem'` | 195 | OK |
| A3 | 195 distinct `\cite` keys (= bibitem count) | plan L33 | multiline `\cite…{…}` with optional args over comment-stripped probe | 195 | OK |
| A4 | 259 `\label` / 645 `\ref` | plan L34 | `grep -c '\\label{'` / `grep -cE '\\(ref\|eqref\|autoref\|cref\|pageref\|vref)\{'` | 259 / 645 (517 `ref` + 128 `eqref`) | OK |
| A5 | 34 sections (7 top) | plan L35 | `grep -c '\\section{'` / `\\subsection{'` | 7 + 27 = 34 | OK |
| A6 | **192 `\tier`** (P 77, N 23, L 28, R 64) | plan L36 | `grep -o '\\tier\b'` + per-class count, comments masked | 193 tokens = 192 calls + 1 `\providecommand{\tier}`; P77 N23 L28 R64 | OK |
| A7 | 66 `\Lean` lists | plan L36 | `re.finditer(r'\\Lean\{')`, comments/definition masked | 66 (67th token = `\newcommand{\Lean}[1]`) | OK |
| A8 | **351 names** in the 66 lists | plan L36, C5 | split each list on top-level commas | **350 real names** (351 = commas+1; one delivered list ends in a comma — WIT-001 §1 already reconciles this) | **DRIFT** |
| A9 | 0 `\witness`, 0 `\testref`, 0 `P*` in the received file | plan L36 | `grep -c` on probe | 0 / 0 / 0 | OK |
| A10 | graphics 30, **kept from v1: 0** | plan L42 | `git ls-tree 488a2c4 images/` vs `images/` now | v1 = 15 files, name overlap with current 30 = 0 | OK |
| A11 | probe compile: 0 errors, **86 pages**, 0 undefined refs/citations, 1 `Float too large`, 28 `Overfull` | plan L48 | `grep -c '^!'`, `pdfinfo`, `grep -c` on `scratch/…/probe/hcp_v2.log` | 0 / 86 / 0 / 0 / 1 / 28 | OK |
| A12 | 17 new keys authored, 2 honestly DOI-less (`Manin2010`, `Tao2019`) | plan L52, W3a | presence + `doi =` field for each of the 17 in `src/bibliography.bib` | 17/17 present; 15 with `doi`, without: `Manin2010`, `Tao2019` (the 14 Crossref / 3 arXiv split is external — not re-verified) | OK (split N/R) |
| A13 | script **781,946 bytes**, md5 `c8c29f359a5bfb712` | plan L56 | `stat -c %s` + `md5sum` | 781946 / `c8c29f359a5bfb712e111757a546a538` (identical in all three delivered zips and in `scratch/round261217/{paper,scriptrun}`) | OK |
| A14 | v1 received script 480,939 bytes | plan L56 | `git cat-file -s a165662:reproduce_hcp_v1.py` | 480939 | OK |
| A15 | v1 178 `\bibitem` | plan L32 | `git show a165662:holographic_celestial_palace.tex \| grep -c '\\bibitem'` | 178 | OK |
| A16 | shipped log 666 lines, **356 checks, 355 OK**, failure `T266`; `VERIFICACION.md` final 356/356 | plan L57 | line count + `grep 'comprobaciones'` + `grep 356/356` | 666 lines; `356 comprobaciones; 355 OK`, `fallas: ['T266']`; `Estado final: 356/356 comprobaciones OK.` | OK |
| A17 | full package ships **58** figures, manuscript references **30** (⇒ 28 unreferenced) | plan L63 | `git ls-tree -r 9fe99f7 figuras/ \| wc -l`; `grep -c '\\includegraphics'` | 58 / 30 / 28 | OK |
| A18 | of v1's 15 references **none survives** | plan L64 | name-set intersection v1 `images/` ↔ current `images/` | 0 shared names | OK |
| A19 | author delta **+2,473 −1,880 over 156 hunks** | plan L44 | `difflib.SequenceMatcher(None, a165662:holographic…, 9fe99f7:main.tex, autojunk=False)` | added 2473, removed 1880, non-equal opcodes 156 | OK |
| A20 | ours since base **+329 −480 over 108 hunks** | plan L44 | `diff a165662:holographic… 488a2c4:main.tex` (GNU) | 329 / 480 / 108 (difflib gives the same) | OK |

**19 OK · 1 DRIFT (A8).**

---

## 2. Gates re-measured (final state, `pnpm run build` re-run literally)

| # | Gate | Command | Measured | Verdict |
|---|---|---|---|---|
| B1 | build exits 0 | `pnpm run build` | `EXIT=0`, `✅ Build completed successfully for v0.2.0` | OK |
| B2 | 0 fatals | `grep -c '^!' build/main.log` | 0 | OK |
| B3 | 0 undefined citations / references | `grep -ci 'undefined references'`, `grep -i 'undefined' build/main.log` | 0 / 0 (every remaining `undefined` line is a font-shape warning) | OK |
| B4 | 87 pages | `pdfinfo build/document-v0.2.0.pdf \| grep '^Pages'` | `Pages: 87` | OK |
| B5 | `Float too large` = 1 | `grep -c 'Float too large' build/main.log` | 1 | OK |
| B6 | `Overfull` = 19 | `grep -c 'Overfull' build/main.log` | 19 | OK |
| B7 | printed entries exactly `[1]..[194]` | `pdftotext … \| grep -oE '^\s*\[[0-9]+\]' \| sort -n \| uniq` | 194 distinct, min 1, max 194, **no gaps** | OK |
| B8 | `csl:check` 194 items, 0/0 | `pnpm run csl:check` | `citation.csl.json: 194 items — 0 error(s), 0 warning(s) ✓`, exit 0 | OK |
| B9 | `counts:check` testref 210/204, images 30 | `pnpm run counts:check` | `✓ 0 marked region(s) … (testref.occurrences=210, testref.distinct=204, images.files=30)`, exit 0 | OK |
| B10 | `inventory:check` green | `pnpm run inventory:check` | `✓ docs/generated/witness-inventory.md matches the measured census` (`main.tex \| 103`), exit 0 | OK |
| B11 | `manifest:check` green | `pnpm run manifest:check` | `✓ 50 shared files match … 10 documented exclusions`, exit 0 | OK |
| B12 | `type-check` 0 | `pnpm run type-check` | `tsc --noEmit`, exit 0 | OK |
| B13 | **356 tests collected** | `uv run pytest tests/ --collect-only -q` | `356 tests collected`, = 348 `test_T*` (T1–T348, no gaps) + 8 `test_R*` (R1–R8) | OK |
| B14 | full run 356 passed EXIT=0 | `scratch/w7_gate6_final.log` (the run itself was forbidden by the brief) | `356 passed, 5 warnings in 1756.67s` / `PYTEST_EXIT=0` (the earlier `w7_gate6.log` shows the pre-fix `9 failed, 347 passed`, `PYTEST_EXIT=1`) | OK |
| B15 | census: `\tier{`=0, `\Lean`=0 | `grep -Fc` on `main.tex` | `tier{`=0, `\tier{`=0, `\Lean`=0, `\Lean{`=0; residue `\tier`=8 (all `\tierids`), `tier`=29, `Lean`=9 — exactly WIT-001 Gate 3 | OK |
| B16 | 7 counts regions anchored | `grep -c '% counts:begin id='` / `counts:end id=` | 8 `begin` tokens of which 7 are real pairs + 7 `end` (the 8th `begin` is the explanatory comment at line 182); ids `suite-total, lean, sorry-claim, axioms, sections, sections-map, suite-not-slow` | OK |
| B17 | gloss sits at the first mark | `grep -n '\\witness' main.tex \| head` | gloss block lines 646–659 (head comment 646–648), first body claim mark at line **666** | OK |
| B18 | `biber` clean (W3b) | inspect `build/main.blg` | 0 `ERROR`, 0 `WARN` | OK |
| B19 | `validate` exit 0 (W6/W8) | — | **N/R** (not in this audit's gate list; `build`, `csl`, `counts`, `inventory` all re-run green individually) | N/R |

**18 OK · 0 DRIFT.** Note for the record: the collect gate only runs clean when the agent's own `PYTHONPATH` (a python3.14 site-packages) is *unset*; with it set, numpy resolves to an incompatible interpreter and collection dies with 50 errors. That is an environment artefact of the audit shell, not of the repo — `env -u PYTHONPATH .venv/bin/python -m pytest …` collects 356 in 1.1 s.

---

## 3. Wave sections re-measured

### W1 (`9fe99f7`) and W2 (`7f560f0`+`3e79abd`)

| # | Claim | Command | Measured | Verdict |
|---|---|---|---|---|
| C1 | `main.tex` equals the probe's `hcp_v2.tex`, sha256 `5e7f62515b720aaa` | `git show 9fe99f7:main.tex \| sha256sum` | `5e7f62515b720aaa084e38e817c81c7db5e7df078be79e3704dde4f73fc9308e` (identical to `scratch/round261217/paper/hcp_v2.tex`) | OK |
| C2 | script equals the delivered 781,946-byte file, **md5 `507be4a3198da6cf`** | `md5sum reproduce_hcp_v1.py` + `sha256sum` | md5 = `c8c29f359a5bfb712…`; **`507be4a3198da6cf` is the sha256 (first 16)** of the same file | **DRIFT** (label) |
| C3 | `figuras/` carried all 58 delivered figures | `git ls-tree -r 9fe99f7 figuras/ \| wc -l` | 58 | OK |
| C4 | W2: 192 one-argument `\tier` calls, 66 one-argument `\Lean` lists, **0 optional forms, 0 `\LeanCW`** | probe counts | 192 / 66 / `grep -c '\\tier\['`=0, `\\Lean\[`=0 / `\\LeanCW`=0 | OK |
| C5 | W2: seven counts regions anchored 7/7 | see B16 | 7/7 | OK |
| C6 | W2 correction: `geometry` restored (`\usepackage[margin=1in]{geometry}`) | `grep -n 'usepackage.*geometry' main.tex` | line 21 | OK |
| C7 | W2 correction: `counts.ts` registers no prose regions | `counts:check` output | `0 marked region(s)` | OK |
| C8 | W2 gates: build 0 fatals / 0 undefined refs, Float 1, Overfull 19 | — | the W2-era *page count* (82) is a superseded intermediate state → **N/R**; the current equivalents are B2–B6 | N/R |

### W3a / W3b (`549c2cd`, `80c1aa5`+`82f67f4`+`75b6344`)

| # | Claim | Command | Measured | Verdict |
|---|---|---|---|---|
| D1 | `csl:check` → 194 items, 0 errors, 0 warnings, no duplicate ids | `pnpm run csl:check` | 194 items, 0/0, 194 distinct ids | OK |
| D2 | W3a "195 bibitems, **192 distinct cited keys, 3 uncited**" | optionals-aware recount on probe | probe = **195** distinct cited keys (the 3 are cited as `\cite[p.~41]{…}`) — the plan itself corrects this in W3b | OK (correction verified) |
| D3 | W3b: after the retarget, **194 = 194 = 194** (csl ids = cited keys = printed entries) | csl load + multiline `\cite` scan + `pdftotext` | 194 / 194 / 194, set differences both empty | OK |
| D4 | W3b: build 0 fatals, **undefined citations 0**, biber clean, Float 1, Overfull 19, 87 pages | B1–B6, B18 | all equal | OK |
| D5 | plan C2: 476 `\cite` sites in the delivered tex | `grep -cE '\\cite\w*(\[[^]]*\])*{'` on probe | 476 | OK |

### W5a (`8604d07`)

| # | Claim | Command | Measured | Verdict |
|---|---|---|---|---|
| E1 | 30 referenced files adopted **byte-checked against the delivered package** | `git show 9fe99f7:figuras/<f> \| sha256sum` vs `images/<f>` for all 30 | **30/30 identical**, 0 missing | OK |
| E2 | 15 v1 figures removed, 28 unreferenced delivered removed | A10 / A17 | 15 / 28 | OK |
| E3 | gates: `counts:check` 30/30, `manifest:check`, includegraphics coverage 30/30, **0 orphans** | B9, B11, `includegraphics` set vs `images/` | 30 targets, 30 files, 0 orphans, 0 missing | OK |
| E4 | correction: this repo has **no `FIGURE_MD5` pins** | `grep -rn FIGURE_MD5 --include=*.ts --include=*.py --include=*.json .` | 0 hits | OK |

### W6 (`00d8e0e`, message `29414f4`)

| # | Claim | Command | Measured | Verdict |
|---|---|---|---|---|
| F1 | fold rebuilt from the delivered **781,946-byte source** | `stat` | 781946 | OK |
| F2 | **+5,006 / −175 against the v1 fold** | `git diff --numstat 9664f48 HEAD -- tests/src/hcp/consolidado.py`; difflib; `git diff -w`; whole `tests/src/` | **4898 / 108** (git), **4897 / 107** (difflib autojunk=False), 4835/45 (`-w`), 4912/112 (`tests/src/`) — no method reproduces 5006/175 | **DRIFT** |
| F3 | **+53 / −52 against the delivered bytes** | `git diff --no-index --numstat <delivered> tests/src/hcp/consolidado.py` | `53 52` (difflib identical) | OK |
| F4 | module-level **defs 89 → 115 (+26)** | `grep -c '^def '` per file | consolidado 88 → 114 (Δ **+26**); all five modules 99 → 125 (Δ **+26**); the delivered source itself is 115 | **DRIFT** (absolutes ±1; Δ correct) |
| F5 | **steps 47 → 50** | count `('name', fn)` tuples in `__main__` of the delivered script and of `a165662:reproduce_hcp_v1.py`; `NAMES` in `tests/src/hcp/runner.py` | 47 → 50; `NAMES` has 50 entries | OK |
| F6 | **T-tokens 310 → 347 (+37)** | distinct `\bT\d+\b` in the v1 fold and the current fold (comments stripped and unstripped) | **311 → 348** (Δ **+37** = T312..T348) | **DRIFT** (absolutes ±1; Δ correct) |
| F7 | **RESULTADOS 319 → 356** | `grep -c '^def test_'` at `9664f48` and at `HEAD`; `--collect-only` | 319 → 356; collection 356 | OK |
| F8 | **prints 106 → 203, none removed** | `grep -c '\bprint('` on v1 fold, delivered source, current fold | 106 → 203 (fold: 198 in `consolidado.py` + 5 in `runner.py`) | OK |
| F9 | three disjoint modules: `test_sprint148` T312–T331, `test_sprint149` T332, `test_estaciones` T333–T348 | `grep -c 'def test_T'` per file | 20 (312–331), 1 (332), 16 (333–348) | OK |
| F10 | **356 = 348 T + 8 R, gap 0** | B13 | 348 (T1–T348 contiguous) + 8 (R1–R8 contiguous) | OK |
| F11 | shipped 666-line run lands in `tests/data/` | `wc -l tests/data/*` | 666 | OK |
| F12 | `tests/SECTION_NODE_MAP.md` 635 lines, 348/348 T and 8/8 R carry an id | `wc -l`, distinct ids | 635 lines; T ids 348, R ids 8 | OK |
| F13 | `main.tex` suite region re-stated at 356 | `grep '356' main.tex` | both `suite-total` and `suite-not-slow` regions read `$356$ tests` | OK |
| F14 | W6 gates: collect 356, `counts`/`inventory`/`manifest`/`csl`/`type-check` 0, `verify:py` 356 EXIT=0 | B8–B13, B18 | all green; `verify:py` from `w7_gate6_final.log` | OK |

### W7 (`68c0190`, report WIT-001, commits `0e3ad7a`/`6ab9aa9`)

| # | Claim | Command | Measured | Verdict |
|---|---|---|---|---|
| G1 | **258 = 157 converted + 94 retired + 7 no-id-possible** | class table in `w7_report.json` (245 rows) + plan arithmetic | 157+94+7 = 258; 192 tier calls + 66 Lean calls = 258; rows 71+21+26+62+2+1+60+1+1 = 245 | OK |
| G2 | `\tier{` and `\Lean` at 0 | B15 | 0 / 0 | OK |
| G3 | **103 `\witness` marks (81 P, 22 N)** — 99 on claims + the gloss's 4 demonstratives | brace-balanced parse of `main.tex` (comments + definitions masked) | 103; P 81, N 22; gloss holds 3 P + 1 N ⇒ body 78+21 = 99 | OK |
| G4 | mark forms 72 `\witness[ids]{P}` + 9 bare P + 16 `\witness[ids]{N}` + 6 bare N | same parser | 72 / 9 / 16 / 6 (= 103) | OK |
| G5 | **`\testref` 210 occurrences / 204 distinct** (28 ranges) | `\testref{…}` parse | 210 / 204 / 28 composite ids (e.g. `T317--T325`), every id and every range endpoint inside T1–T348 | OK |
| G6 | `\leavevmode` 15 | `grep -c '\\leavevmode'` | 15 | OK |
| G7 | L (28) retired: 26 prose + 2 legend | `w7_report.json` classes | L rows 26 + 1 legend row holding the L marks = 28 | OK |
| G8 | R (64) retired, treatments **21 + 26 + 13 + 4 + 2 legend = "total 64"** | `w7_report.json` + arithmetic | rows sum to **66**; `w7_report` holds 62 non-legend R rows + 2 legend rows = 64 | **DRIFT** (table sums 66 ≠ stated 64) |
| G9 | 8 grammar repairs after the cuts, each recorded in `w7_report.json` | `w7_report.json` `notes` | note `grammar after the token cuts: 8 sites (7 retired R … 1 retired L …)` present | OK |
| G10 | Lean guard: **350 names, 41 attributed (28 CW6 + 13 ART9), 21/28 resolve, the same 7 misses, 13/13 ART9, 309 unattributed** | name adjacency (citation within 50 chars of the `\Lean{…}` list in the probe) + `\b<name>\b` in `CW6_complete_v2.lean` / `KKTower_LYR_v43.lean` | CW6 28 → 21 resolve, 7 miss = `faceInv_apex, Omega_eigenvalues, towerHam_isHermitian, towerHam_bounded_below, Lambda5_pcf, Tdual_selfdual, entropy_response_hasDerivAt` (identical to WIT-001 §4); ART9 13 → 13/13; total 41, 350−41 = 309 | OK |
| G11 | `holographic_celestial_palace.lean` exists nowhere in the workspace, nor in the three delivered zips | `glob` over `/mnt/media/dev`, `/home/aficio/Downloads`, repo; `zipfile.namelist()` on the three zips | 0 hits everywhere; zips contain 91/27/14 entries, none of them the module | OK |
| G12 | **35 flat `(test[s] T…)` mentions** stay flat | `grep -oE '\(tests? T\d'` on comment-stripped `main.tex` | **36 occurrences on 35 lines** (line 3090 carries two) | **DRIFT** |
| G13 | four census intentions: no numbered section, one named script, no citation key inside a tag, 210 anchors resolving | `grep 'sections\?~\d'`; script literal; `\\witness\[[^\]]*\\cite`; id range check | `[]` / `reproduce\_hcp\_v1.py` present at repo root / 0 / all ids within T1–T348,R1–R8 | OK |
| G14 | 21 mid-paragraph inline placements (§9 list) | check each listed line for a mark | all 21 lines carry a `\witness` mark (11 exact, 10 on the immediately following line) | OK |
| G15 | two surviving prose `tiers` at lines **605** and **710** | `grep -n '\btiers\b'` | exactly lines 605 (`the tiers`) and 710 (`\subsection{Units and tiers}`) | OK |
| G16 | the 7 CW6 misses + line **1711**'s two names attributed `in~\cite{LT}` | see G10; `grep -n 'worldline\_modulus'` | the two names are at **line 1687** in HEAD; at line **1711 of the pre-W7 file** (`git show 29414f4:main.tex`) | **DRIFT** (stale line ref for HEAD) |
| G17 | WIT-001 Gate 6 is "recorded at the end of this report" | read the report tail | the report ends at §9 with **no gate-6 block**; the result lives in the commit message `0e3ad7a` and in `scratch/w7_gate6_final.log` | OK (evidence found elsewhere) / noted |
| G18 | inventory regenerated and matches the census | `pnpm run inventory:check` | green; `docs/generated/witness-inventory.md` reports `main.tex \| 103` | OK |
| G19 | `w7_report.json` (cited twice by the reports) | `find` in the repo | **absent from the repo**; exists at `…/profiles/academic/cache/scratch/w7_report.json` (245 rows, census, notes) | **DRIFT** (artifact not in the tree) |
| G20 | no test in this repo pins the set: `tests/test_witness_coverage.py` absent, 52 `tests/*.py` | `ls` | absent; 52 files | OK |

**W7: 18 OK · 2 DRIFT (G8, G12) + 2 artifact/reference DRIFT (G16, G19).**

---

## 4. Cross-checks requested by the brief

**(a) csl ids == distinct cited keys == printed entries.**
`citation.csl.json` = 194 items / 194 distinct ids · comment-stripped multiline `\cite…{…}` (optional-argument aware) over `main.tex` = 194 distinct keys, both set differences empty · `pdftotext` bracket lines = 194 distinct, 1…194 without gaps. **194 = 194 = 194 ✓.**

**(b) witness names.** Every name inside the `\witness[…]` brackets (350, measured on the delivered `\Lean{…}` lists) was attributed by citation adjacency and resolved: 41 attributed (28 beside `in~\cite{CW6}` → `03-crystalline-worldsheet/lean/CW6_complete_v2.lean`: 21 resolve, 7 do not — the exact list WIT-001 prints; 13 beside `in~\cite{ART9}` → `05-kkgt/lean/KKTower_LYR_v43.lean`: 13/13), 309 unattributed because `holographic_celestial_palace.lean` is absent from the repo, from `/mnt/media/dev`, from `~/Downloads` and from all three delivered zips. **Reproduces WIT-001 §4 exactly ✓.**

**(c) manuscript claims vs artefacts.**

| Manuscript claim | Measured | Verdict |
|---|---|---|
| `$356$ tests` (regions `suite-total`, `suite-not-slow`) | `uv run pytest --collect-only` → 356 (348 T + 8 R) | OK |
| 30 figures (`\includegraphics`) | 30 targets, 30 files in `images/`, 0 orphans, 0 missing, all byte-identical to the delivered `figuras/` | OK |
| `$424$ theorems`, `no \texttt{sorry}`, three axioms (`propext`, `Classical.choice`, `Quot.sound`) — the article's own Lean module | **not measurable in-repo**: `holographic_celestial_palace.lean` does not exist anywhere in the workspace or in the delivered zips (external/Zenodo deposit) | N/R (external) |
| "`CW6_complete_v2.lean` … declares no axiom and contains no `sorry`" | file exists in the sibling workspace; **not audited here** (WIT-001's guard only checked name resolution) | N/R (external) |
| "`TorreKK_LYR_v41.lean` of `ART9` has one hundred and seventy-seven theorems" | the named file does **not exist** anywhere (see §5, row 4) | N/R + file finding |

**(d) literal file references in the manuscript — one row per occurrence.**

| # | Literal (as written) | Where in `main.tex` | Status |
|---|---|---|---|
| 1 | `reproduce\_hcp\_v1.py` | `\texttt{python3 reproduce\_hcp\_v1.py}` (the run instruction) | **verified-in-repo** — root `reproduce_hcp_v1.py`, 781,946 bytes, md5 `c8c29f359a5bfb712` = delivered |
| 2 | `reproduce\_hcp\_v1.py` | bare `\texttt{reproduce\_hcp\_v1.py}` (the "named script" census row) | **verified-in-repo** (same file) |
| 3 | `reproduce\_hcp\_v1.py` | bibliography entry `HCPcode` | **verified-in-repo**; also present in all three delivered zips (`verified-in-zip`) |
| 4 | `holographic\_celestial\_palace.lean` | `\texttt{}` in the Lean paragraph (line 760) | **deferred** — absent from the repo, from `/mnt/media/dev`, from `~/Downloads` and from the three delivered zips; the manuscript itself says it ships in the Zenodo deposit (WIT-001 §4/§9.5) |
| 5 | `holographic\_celestial\_palace.lean` | bibliography entry `HCPcode` | **deferred** (same file, same deposit) |
| 6 | `CW6\_complete\_v2.lean` | `\texttt{}` in the Lean paragraph (line 758) | **verified-in-repo? no → verified-in-workspace**: `/mnt/media/dev/03-crystalline-worldsheet/lean/CW6_complete_v2.lean` (sibling corpus, outside this repo by design) |
| 7 | `TorreKK\_LYR\_v41.lean` | `\texttt{}` in the Lean paragraph (line ~759) | **NO IDENTIFIED** — not in the repo, not in any of the three delivered zips, not anywhere in `/mnt/media/dev` or `~/Downloads`; the workspace holds `05-kkgt/lean/KKTower_LYR_v43.lean` and `05-kkgt/tmp/TorreKK_LYR_v28.lean`, no `v41` |
| 8 | `src/bibliography.bib` | `\addbibresource{src/bibliography.bib}` | **verified-in-repo** |
| 9 | `build/builddate` | `\input{build/builddate}` | **verified-in-repo** — `build/builddate.tex`, generated by `pnpm run build` (present after the build re-run) |
| 10 | 30 `*.png` literals (`cadena_cerrada.png`, `capa_varillas.png`, … `k_teclado_grados.png`) | 30 `\includegraphics{…}` | **verified-in-repo** — `images/<name>`, 30/30 byte-identical to `9fe99f7:figuras/<name>` |
| 11 | ``Definitions and prior work used here'' | `\subsubsection*` title in quotes | **NO IDENTIFIED** as a file — section title, not a file name |
| 12 | ``The confining spectrum is $\zeta$'' | `\begin{proposition}[…]` title in quotes | **NO IDENTIFIED** as a file — proposition title, not a file name |
| 13 | `10.5281/zenodo.25304931` | DOI/URL text | **NO IDENTIFIED** as a file — identifier, not a path |
| 14 | `build_paper_v2.py`, `fase1..11_block.py`, `compile.sh`, `check_linear.py`, `notation_box.tex`, `introduction.tex`, `appendix_criteria.tex`, `discusion_v3_congelada/`, `enmarcar.py`, `make_appendix.py`, `relabel_levels.py`, `gaps.py`, `reproduce_salida_16dic.log`, the DOCX/PDF | not named by the manuscript; named by the plan's do-not-port list (plan L98) | **deferred** — all present in `scratch/round261217/paper/` (extracted from the delivered zips), deliberately untracked as provenance |
| 15 | the 28 unreferenced delivered figures | plan L98 | **deferred** — in `9fe99f7:figuras/` (history) and in the delivered full-package zip, removed from `images/` by design |

The pattern the brief asks about is verified: `reproduce_hcp_v1.py` exists at the repository root (rows 1–3).

---

## 5. Internal coherence between the reports

| Question | Answer |
|---|---|
| probe **86 pages** vs final **87**? | consistent and explained: probe 86 (`scratch/…/probe/hcp_v2.pdf` + its log), W2 82 (geometry restored), W3b 87 after the bibliography swap to single column — the plan records each state, and the final build measures **87** ✓ |
| W6 **356 = 348 T + 8 R** vs the collection? | collection = 348 `test_T*` (T1–T348, contiguous) + 8 `test_R*` (R1–R8, contiguous) = 356 ✓, and `SECTION_NODE_MAP.md` carries 348 T + 8 R ids over 635 lines ✓ |
| witness inventory regenerated vs the measured census? | `inventory:check` green; `docs/generated/witness-inventory.md` reports `main.tex \| 103`, `counts.md` reports 210/204/30 — all equal to the direct re-count ✓ (the only mismatch is the *scratch* `w7_report.json` census field, which prints `witness_marks: 105` because it counts the two macro-definition/example lines; the reports themselves use 103) |
| plan's "261 sites" (C5) vs the 258 used everywhere else? | 192 + 66 = **258**; C5's 261 is an arithmetic slip inside the plan (see D-3) |
| intake "0 `\witness`" vs WIT-001 "delivered 4 `\witness`"? | not a conflict: the intake measured the *received* file (`9fe99f7`, before our gloss was restored in W2); WIT-001's "delivered" baseline is `29414f4` (post-W2) and measures 4 gloss marks + 1 `\testref` there — both verified against their own revisions ✓ |
| commit messages vs the plan sections | every number in `68c0190`, `0e3ad7a`, `6ab9aa9` matches the corresponding plan/WIT-001 text (and the same measurements above); `29414f4`, `00d8e0e` share W6's two off-by-one absolutes (F4, F6) and F2 |

---

## 6. Discrepancies

1. **`507be4a3198da6cf` is a sha256, not an md5.** Where: plan, *Wave W1 — applied* ("the script equals the delivered 781,946-byte file (md5 `507be4a3198da6cf`)"). Real value: `sha256sum reproduce_hcp_v1.py | cut -c1-16` = `507be4a3198da6cf`; the md5 is `c8c29f359a5bfb712e111757a546a538` (which the intake probe already states). Fix: change the label to `sha256 (first 16)` or replace the value with the md5.
2. **"351 names" is a slot count, not a name count.** Where: plan intake row (L36) and C5 ("66 `\Lean` = 261 sites, 351 names"). Real value: **350** real names in the 66 lists (one delivered list ends in a comma, so `commas+1` = 351). WIT-001 §1 and the commit `6ab9aa9` already say "350 real names". Fix: plan → "350 names (351 comma slots)".
3. **C5 arithmetic: "192 `\tier` + 66 `\Lean` = 261 sites".** Where: plan C5. Real value: 192 + 66 = **258** — the figure every other section and WIT-001 use. Fix: 261 → 258.
4. **W6 "+5,006/−175 against the v1 fold" does not reproduce.** Where: plan *Wave W6* and commit `00d8e0e`. Measured: `git diff --numstat 9664f48 HEAD -- tests/src/hcp/consolidado.py` = **4898 / 108**; difflib (`autojunk=False`) = **4897 / 107**; `git diff -w` = 4835 / 45; whole `tests/src/` = 4912 / 112; v1-fold-vs-delivered = 4931 / 142. Fix: restate with the tool used (the campaign's own difflib method gives 4,897/107) or drop the two numbers and keep the +26 defs / +37 T-tokens deltas, which do reproduce.
5. **W6 "module-level defs 89 → 115".** Where: plan *Wave W6*, commit `00d8e0e`. Measured `grep -c '^def '`: v1 fold **88** → current fold **114** (consolidado alone), or **99 → 125** over all five modules; the *delivered source* is 115. The delta **+26 is correct** under every reading. Fix: 89 → 88 and 115 → 114 (or state "consolidado.py, `^def `").
6. **W6 "T-tokens 310 → 347".** Where: plan *Wave W6*, commit `00d8e0e`. Measured distinct `T\d+` ids: **311 → 348** (comments stripped or not; also 348 distinct `def test_T*` in the suite). The delta **+37 (= T312…T348) is correct**. Fix: 310 → 311, 347 → 348.
7. **W7 "the 35 flat `(test TNNN)` mentions".** Where: plan *Wave W7*, WIT-001 §6, commit `68c0190`. Measured: **36 occurrences on 35 lines** (line 3090 carries two: `(test T263)` and `(test T274)`). Fix: say "36 mentions on 35 lines" or "35 lines carrying 36 mentions".
8. **WIT-001 §3.4 (R) treatment table does not sum to its own total.** Rows: 21 + 26 + 13 + 4 + **2 (legend)** = **66**, stated total **64**. `w7_report.json` holds 62 non-legend R rows plus the two legend rows = 64, so the legend row is already counted inside one of the four treatment rows. Fix: mark the legend row "(counted above)" and restate the four non-legend rows to sum 62, or drop the legend row and keep 21+26+13+4 = 64 with a footnote.
9. **`w7_report.json` is cited by both reports but is not in the repository.** Where: plan *Wave W7* ("each recorded in `w7_report.json`"), WIT-001 §2 and §3.4. Real location: `/home/aficio/.hermes/profiles/academic/cache/scratch/w7_report.json` (245 site rows, `notes`, `census`, `residues`). Fix: commit it under `docs/generated/` (or `tests/data/`) and cite that path, or say explicitly that it is a scratch artefact.
10. **WIT-001's "line 1711" is a pre-W7 line number.** Where: WIT-001 §4 and §9 item 4. Measured at HEAD: the two names `worldline_modulus_is_GN`, `modular_generator_is_tower` sit at **line 1687**; line 1711 is where they sit in `29414f4` (the pre-W7 file), which is what §3.x tables label as "delivered line". Fix: write "line 1687 (line 1711 of the delivered file)".

Also checked and **not** a discrepancy: WIT-001's §9 list of 21 inline marks (11 exact, 10 one line below — mark on the following line); the probe's "192 distinct cited keys / 3 uncited" (correctly superseded by W3b's 194); the intake "0 `\witness`" vs WIT-001's "4 delivered" (different baselines, both correct); WIT-001 Gate 6 (its evidence is in commit `0e3ad7a` and `scratch/w7_gate6_final.log`, not in the report body, which the report announces it would record).

**Tally: 90 claim rows re-measured — 79 OK, 9 DRIFT, 2 not re-measurable at rest (historical intermediate states).** The 10 discrepancy items below are those 9 DRIFT rows plus the plan's C5 "261 sites" arithmetic slip (checked in §5). Every gate the brief named (`build`, `csl:check`, `counts:check`, `inventory:check`, `manifest:check`, `type-check`, pytest collection, the printed-entry count) was re-run literally and is green; no gate was repaired.
