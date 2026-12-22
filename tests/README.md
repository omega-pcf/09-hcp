# Tests for the manuscript (package `hcp`)

The verification suite of this repository: the **334 checks** of round
261217-hcp — 326 of T1–T348 plus R1–R8 (the 22 checks whose numbers the
article never cites were removed on the operator's ownership ruling; the
delivered script still runs all 356) — as pytest tests that assert **values**
(the boolean each delivered check computed, with the sprint's own
tolerance inside it), never a printed line. The computation the tests
assert on is the delivered script itself, moved into
`tests/src/hcp/consolidado.py`; `reproduce_hcp_v1.py` at the
repository root is the delivered artifact (781,946 bytes, the file the
manuscript quotes by name) and stays there, so the suite, the script
and the figures share one copy of the round's code.

## The one command

```bash
pnpm run test        # = uv run pytest tests/ -q          (the whole suite)
pnpm run verify:py   # = uv run pytest tests/ -q -m 'not slow'   (the gate)
```

`package.json` keys, verbatim: `"test": "uv run pytest tests/ -q"` and
`"verify:py": "uv run pytest tests/ -q -m 'not slow'"`; `verify` is
`type-check && test:build && verify:py`, and `validate` already ends in
`verify`, so both gates carry the suite with no further edit.

The first test of a run performs the whole consolidation once (the
fifty steps of the delivered script in the delivered order, ~16
minutes); every other test reads that one result. The step headers go
to the real stderr while it runs, so the terminal shows progress
instead of sitting silent.

## Layout

```
tests/
├── README.md                     # this file
├── conftest.py                   # one setting: the figures a test run draws
│                                 #   go to a scratch directory (HCP_FIGURES_DIR)
├── data/
│   └── reproduce_salida_16dic.log  # the shipped run of the delivered script
│                                 #   (16 dec 2026, 356 comprobaciones), the
│                                 #   cross-check every printed value reads
├── src/hcp/
│   ├── __init__.py               # re-exports of the lookups and the run
│   ├── paths.py                  # REPO_ROOT, MAIN_TEX, dir_articulo(),
│   │                             #   dir_figuras(), SALIDA — no computation
│   ├── consolidado.py            # the delivered script, moved: the fifty steps,
│   │                             #   their tolerances, the thirty article figures
│   ├── runner.py                 # NAMES (the delivered order), run_all(),
│   │                             #   results(), print_summary(), main()
│   └── harness.py                # value()/statement()/tokens() — no asserts,
│                                 #   no prints
├── test_retro60.py               # R1 … R8                       (8 tests)
├── test_sprint57.py              # T1 … T18                      (18 tests)
├── test_sprint58.py              # T19 … T29                     (11 tests)
├── test_sprint59.py              # T30 … T37                     (8 tests)
├── …                             # one module per step, 50 in total
├── test_sprint148.py             # T312 … T331                   (20 tests)
├── test_sprint149.py             # T332 + the thirty figures      (1 test)
├── test_estaciones.py            # T333 … T348                   (16 tests)
└── test_sprint131.py             # T310 T311                      (2 tests)
```

The three modules of round 261217-hcp (`test_sprint148`,
`test_sprint149`, `test_estaciones`) are **new files** — the +37 of the
C4 delta, ported disjoint so they race on nothing the fold already
touches. On top of the value each of their tests carries the cross-checks
W6 asks for: the printed line is compared with `data/
reproduce_salida_16dic.log`, the number is recomputed from its own
closed form (never by calling the delivered code), and where `main.tex`
states the value the manuscript's own string is parsed and compared.

## How a T-number stays resolvable

Every check is one test function named after its token, so the id the
manuscript cites exists in four places at once:

| where | form |
|---|---|
| test id | `tests/test_sprint71.py::test_T147` |
| source | `def test_T147():` — greppable, `-k T147` selects it |
| manuscript | `\tier{N} (test T147)`, `tests T147`, `T317--T325` |
| the delivered summary | `T147:OK` (the runner still prints it) |

T266 — the coverage check that every check is cited in the article —
keeps reading both sides: the manuscript (`main.tex`, by name) and the
source that defines the checks, which is every `*.py` of
`tests/src/hcp/`. The shipped run printed `comprobaciones en el
consolidado: 347; citadas en el artículo: 317`; against the integrated
`main.tex` it returns `sin ubicar: []`.

## Counts (read from a run, never typed)

```
uv run pytest tests/ --collect-only -q            → 334 tests collected
uv run pytest tests/ -q                           → 334 passed
uv run pytest tests/ -q -m 'not slow'             → 334 passed
```

356 = 348 T-checks (T1–T348) + 8 R-checks (R1–R8) is the number
`suite-total` states in `main.tex` and the number the delivered script
printed, and the shipped log keeps them all. Since the operator's
ownership ruling (AUD-005) the pytest suite carries **334** of them: the
326 T-checks the article cites — 317 by the in-text patterns, 9 in prose
(T215–T222, T266) — plus R1–R8 (cited as a group in the reproduction
paragraph). The 22 checks whose numbers never appear in `main.tex`
(T36, T139–T146, T180–T189, T299, T302, T303) were removed from the
suite: a test the paper never cites is not a claim of the paper. The
suite adds no test of its own — it asserts what the delivered run
computed, for the claims that are in the text.

**Known stale claim, not fixed here:** the `suite-not-slow` region of
`main.tex` still says the repository's pytest suite collects `$319$
tests`. That number belonged to the v1 round; round 261217-hcp grew the
script to 356 checks, and the ownership ruling then sized the suite at
the 334 the article cites. `main.tex` is owned by the manuscript waves
and was not edited here, so the region is recorded as pending for the
wave that re-states it.

## Rules of the suite

* **Assertions over values, never over stdout.** `assert value("T147"),
  statement("T147")` — the value is what the sprint computed with its
  own tolerance, the statement (the check's enunciado) is the failure
  message. The sprints' printing is buffered, so a failure reports the
  check, not a thousand lines of progress.
* **One canonical run per process.** `sprint83` (T263) audits the 56
  requirements against the checks `RESULTADOS` already holds, so a step
  can only run after its predecessors; `hcp.runner.results()` runs the
  fifty in the delivered order once and every test reads it. Test order
  is therefore irrelevant.
* **Nothing numeric moved.** The delivered code was moved, not
  rewritten: no tolerance, seed, bound, assertion or printed figure
  changed. The fold's own diff against the 781,946-byte source is
  confined to the three path facts below and the removal of the
  `__main__` block.
* **The figures.** A check that draws asserts the size of the file it
  wrote (T280, T287, T289, T299, T301–T305, T310–T311, the four of
  sprint 105 and, from this round, the thirty of `sprint149`), so a run
  must write somewhere: `conftest.py` points it at a scratch directory,
  keeping the tree clean. Sprint 149's `figuras_v2/` lives under that
  same directory, because the article's figure functions write their
  bare file names into the working directory the sprint `chdir`s into.
  The runner, with the variable unset, writes them next to `main.tex`
  as delivered.
* **The three path facts of the fold** (nothing else moved): the
  manuscript is found by walking up to `main.tex` instead of by the
  delivery name; `salida_consolidado.txt` is read at the repository
  root; the figures are written to `dir_figuras()`.
* **Never bend a side.** A check that fails is reported as a failure
  with its statement; no tolerance is loosened, no check skipped, no
  value asserted from a print.

## The section → node-id map

`SECTION_NODE_MAP.md` is the deliverable W7 consumes: every section of
`main.tex`, the checks its statements cite, the pytest node id of each,
and the reason for every section that can carry none. An id is listed
only if a test of this suite actually runs — nothing is invented.

## Markers

| marker | meaning |
|---|---|
| `slow` | takes more than ~10 s; `verify:py` deselects it. No test carries it today, and it cannot help much: the consolidation runs once for the whole session, so `-m 'not slow'` costs the same as the full run and simply reports the same 356 |
