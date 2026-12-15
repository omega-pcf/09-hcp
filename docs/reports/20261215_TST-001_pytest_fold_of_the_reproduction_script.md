# The 319 checks folded into a pytest suite

| Field | Value |
|---|---|
| **id** | `TST-001` |
| **title** | The 319 checks of the round folded into a pytest suite |
| **status** | applied — the suite is green (319/319), the runner and the figures preserved, the gates measured |
| **date** | 2026-12-15 |
| **version** | 1.0 |

**Scope.** SCF-001 §7.3, item 3: fold `reproduce_hcp_v1.py` into
`tests/` as assertions over values, declare `sympy` and `cairocffi`,
wire `verify:py`, repoint the script's two
`holographic_celestial_palace.tex` sites at `main.tex`. This report
covers those, the evidence that nothing numeric moved, and the gate
results as measured. It does not touch `main.tex` or `docs/` — the
verification wave's manuscript worker owns both, and was landing its
`\testref` conversion while these gates ran (§6 records the hashes).

## 1. What exists now

| file | lines | what it is |
|---|---:|---|
| `tests/src/hcp/consolidado.py` | 6291 | the delivered script, moved: forty-seven sprints (T1–T311, R1–R8), their tolerances and seeds, the fifteen figure functions |
| `tests/src/hcp/paths.py` | 58 | `REPO_ROOT`, `MAIN_TEX`, `dir_articulo()`, `dir_figuras()`, `SALIDA` — no computation |
| `tests/src/hcp/runner.py` | 101 | `NAMES` (the delivered sprint order), `run_all()`, `results()`, `print_summary()`, `main()` |
| `tests/src/hcp/harness.py` | 49 | `value()` / `statement()` / `tokens()` — no asserts, no prints |
| `tests/src/hcp/__init__.py` | 30 | re-exports of the lookups and the run |
| `tests/conftest.py` | 22 | one setting: a test run's figures go to a scratch directory |
| `tests/README.md` | 116 | the command, the layout, the resolution table, the counts, the rules |
| `tests/test_*.py` | 47 modules | 319 tests, one per check, named `test_T147` / `test_R1` |
| `reproduce_hcp_v1.py` | 31 | the entry point, now a thin runner over the package (was 6291) |

Test modules map one to one onto sprints — `test_retro60.py` (R1–R8),
`test_sprint57.py` (T1–T18), … `test_sprint131.py` (T310–T311) — so a
check's module is the sprint that computes it.

## 2. The 319, and how a T-number resolves

```
uv run pytest tests/ --collect-only -q   → 319 tests collected in 1.30s
```

319 = 311 T-checks (T1–T311) + 8 R-checks (R1–R8): the number the
abstract of `main.tex` asserts, and the number the delivered script
printed. The suite adds no test of its own — a 320th would make
"319 tests" false — and dropped none.

Every check is one test function named after its token:

| where | form |
|---|---|
| test id | `tests/test_sprint71.py::test_T147` |
| source | `def test_T147():` — greppable, `-k T147` selects it |
| manuscript | `tests T147` (28 left), `\testref{T147}` / `\testref{T101--T103}` (191 occurrences, 185 distinct ids) |
| delivered summary | `T147:OK`, still printed by the runner |

Measured on the manuscript as the verification wave left it: **every
id inside a `\testref{…}` resolves to a test of this suite** — 260
distinct check tokens cited, 0 cited-but-absent. The 59 tokens not yet
`\testref`-cited break down exactly as T266 expects: the eight
R-checks (its enumeration is T-only, as delivered, so it never audited
them), its twenty *diferidas* (T36, T139–T146, T180–T189, T263) and
thirty-one T-checks still cited in the delivered old style — T215–T222,
T243, T266, T274, T276, T280, T287–T289, T294–T297, T299–T307,
T310, T311 — which the 28 remaining `test T…` / `tests T…` occurrences
cover.

T266 — the coverage check that every check is cited in the article —
keeps reading both sides: `main.tex` by name, and the source that
defines the checks, which is now every `*.py` of `tests/src/hcp/`. The
package yields the same 310 tokens the delivered script's own
enumeration yielded (T59 is written as the second half of one dict
literal, which that enumeration never split off — delivered behaviour,
kept).

## 3. The script and the figures

**`reproduce_hcp_v1.py` is a thin runner, not a retirement.** It keeps
the repository-root name that `README.md`, `docs/figures.md` and the
manuscript quote, runs the forty-seven sprints in the delivered order,
prints the delivered three-line summary, exits 0 as delivered, and
still takes the optional sprint-61 word-analysis arguments. The
computation moved into `tests/src/hcp/consolidado.py`, so the suite,
the runner and the figures share one copy — no second implementation
to drift.

**Figure regeneration is preserved and measured.** A runner invocation
wrote all fifteen figures next to `main.tex` (the delivered location;
`images/` stays canonical and untouched, `counts:check` still reports
`images.files=15`):

* regenerated vs delivered (`images/`): **0 of 15 byte-identical**;
  PNG canvas matches on 5 of 9 (`ewald2d`, `ewald3d`, `smith`,
  `superspace`, `palace`), differs on `diamond` 967 vs 965 px wide,
  `dof` 2344×1127 vs 2278×1141, `levels` 3441×4126 vs 3429×4125,
  `reading` 2648×1033 vs 2574×1045; differing pixels 0.06–1.62 %,
  mean |Δ| ≤ 1.380; PDFs +1.6 to +2.5 % in bytes — **the same numbers
  FIG-001 measured for the delivered script**, i.e. the refactor
  reproduces the delivered script's relationship to the shipped assets;
* run against run, across entry points (runner vs pytest): the nine
  PNGs are **byte-identical**, the six PDFs are byte-identical after
  normalising `/CreationDate` — the determinism FIG-001 established,
  now holding between the two ways of running the code.

During a test run the figures are written to a scratch directory
(`HCP_FIGURES_DIR`, set by `tests/conftest.py`) instead of the
repository root: a check that draws asserts the size of the file it
wrote (T280, T287, T289, T299, T301–T305, T310–T311 and sprint 105's
four), so a run must write somewhere, and the tree must stay clean.
With the variable unset — the runner — the location is the delivered
one.

**The two tex sites are repointed**: `_dir_articulo()` now finds the
manuscript by walking up to `main.tex` (SCF-001 §7.3's first site), and
`sprint85` opens `main.tex` instead of the delivery name (the second).
No `holographic_celestial_palace` reference survives in the package.

## 4. Dependencies and scripts

`pyproject.toml` keeps the four delivered dependencies and adds the
group `uv run` installs by default, following `08-sp-clock`:

```toml
[dependency-groups]
dev = ["pytest>=8.0", "cairocffi>=1.6.0", "sympy>=1.14.0"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["tests/src"]
addopts = "--tb=short -p no:cacheprovider"
markers = ["slow: marks tests that take >10 s (deselect with '-m \"not slow\"')"]
```

`uv lock` resolved pytest 9.2.0, sympy 1.14.0, cairocffi 1.7.1 (+ cffi,
pluggy, pycparser, pygments). **It also moved one pre-existing entry:
mpmath 1.4.1 → 1.3.0**, sympy's own upper bound — see §7.

`package.json` gained, in `08-sp-clock`'s order and wording:

```json
"verify": "pnpm run type-check && pnpm run test:build && pnpm run verify:py",
"verify:py": "uv run pytest tests/ -q -m 'not slow'",
"test": "uv run pytest tests/ -q",
```

so `verify` and, through it, `validate` now carry the suite.

## 5. Evidence that nothing numeric moved

The delivered script was executed first, unmodified, in an isolated
directory with the manuscript under its delivery name (SCF-001 §5's
bridge), and the new runner was executed after the fold:

| run | result |
|---|---|
| delivered script (pristine copy) | `319 comprobaciones; 319 OK; fallas: ninguna`, exit 0, 77 667 bytes of stdout |
| thin runner (this round) | `319 comprobaciones; 319 OK; fallas: ninguna`, exit 0, 77 667 bytes of stdout |
| `diff` of the two outputs | **empty** — byte-identical |

Every printed value, every OK/FALLA, the coverage counts of T266 and
the summary line are therefore unchanged; `main.tex` had the same
sha256 (`e378270f…`) at the start of both runs. The four gate runs of
§6 repeat 319/319 on top of that.

## 6. Gates, measured

Commands run in this repository, outputs quoted verbatim.

```
$ uv run pytest tests/ -q
319 passed, 1 warning in 848.46s (0:14:08)          exit 0

$ uv run pytest tests/ -q -m 'not slow'
319 passed, 1 warning in 850.07s (0:14:10)          exit 0

$ pnpm run type-check                                exit 0

$ pnpm run verify:py
319 passed, 1 warning in 863.90s (0:14:23)          exit 0

$ pnpm run validate
selfcitations:check ✓ · parity ✓ · counts:check ✓ (191/185/15) ·
inventory:check ✓ · manifest ✓ (50 files) · csl:check ✓ (177 items) ·
type-check · test:build 34 pass / 0 fail · verify:py 319 passed,
1 warning in 858.07s (0:14:18)                    exit 0
```

`validate` ran its own chain to green: `selfcitations:check ✓`,
`parity ✓`, `counts:check ✓` (`testref.occurrences=191`,
`testref.distinct=185`, `images.files=15`), `inventory:check ✓`,
`manifest ✓` (50 shared files), `csl:check ✓` (177 items, 0 errors),
then `verify` → `type-check`, `test:build` (34 TypeScript tests, 0
fail), `verify:py` (319 passed).

The single warning of every pytest run is a `UserWarning` from the
delivered drawing code, `consolidado.py:6237`
(`figura105`'s superspace scatter passes `c` and `facecolors`
together); the delivered script silenced it with
`warnings.filterwarnings('ignore')` at import, and pytest's own
filters re-enable it. It is reported, not fixed — changing it would
touch delivered figure code for a warning that changes no value.

**Manuscript under the runs.** The verification wave was converting
the manuscript's citations while these gates ran: `main.tex` was
`e378270f…` (the delivered form) during §5, `16e1ece3…` when the first
pair of gates started, and `ef4fbe9e…` from the middle of that pair
onwards, through the second pair. T266 is the only check that reads
`main.tex`; it was re-run against each state and returned
`{'T266': True}` with `sin ubicar: []` every time, including after the
conversion to `\testref`.

## 7. Discrepancies and open notes

1. **mpmath moved 1.4.1 → 1.3.0 in `uv.lock`** — not a change I chose:
   `sympy` declares an upper bound, so declaring it forces the
   resolution. The delivered evidence runs (SCF-001 §5, FIG-001)
   already ran with mpmath 1.3.0, because sympy arrived ephemerally
   and the resolution was taken whole; the project's own lock now says
   what those runs used. No value moved: §5's byte-identical stdout was
   produced under this exact resolution.
2. **T266's citation parsing was extended to `\testref{…}`** (it still
   keeps the delivered `tests T…` / `test T…` forms). Measured both
   ways, on the delivered manuscript and on the converted one, the
   result is identical (`sin ubicar: []`, T266 true), so today's pass
   does not depend on it; it exists so that converting the 28 old-style
   citations that remain cannot break the coverage check. The
   extension only ever *adds* to the cited set, so it can never turn a
   passing T266 into a failing one. Its numeric sub-checks
   (`Δh_+ = 1.92e-19`, `T = 68.18 keV`, Pisano `[3, 8, 20, 10]`) are
   untouched.
3. **One warning, none failed.** No check changed truth value: 319/319
   OK in the delivered run, in the runner and in all four gate runs.
   No tolerance, seed or bound was edited; no check was skipped or
   weakened.
4. **`README.md` and `docs/figures.md` still describe
   `reproduce_hcp_v1.py` as the monolith** ("the 319 checks … to be
   folded into `tests/` by the verification wave"). Those files belong
   to the parallel wave and were not touched here; the statement is
   now stale by one step — the fold is done, the name and the figure
   behaviour they document are unchanged.
5. **`docs/reports/README.md`'s index does not list this report** —
   the index lives in `docs/`, which the parallel wave owns.
6. **`slow` is declared but no test carries it.** The consolidation
   runs once per process (T263 depends on the sprints before it), so
   `-m 'not slow'` costs the same as the full run and reports the same
   319; marking tests would only shrink the reported count without
   saving a second. Recorded in `tests/README.md`.

## Related documents

- `docs/reports/20261214_SCF-001_scaffold_and_gate_status.md` §7 item 3 — the task this report closes, and §5 for the delivered script's own runs.
- `docs/reports/20261215_FIG-001_figure_reproducibility.md` — the figure measurements §5 reproduces.
- `tests/README.md` — the suite's own documentation: command, layout, resolution table, counts, rules.
