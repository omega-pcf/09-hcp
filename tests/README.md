# Tests for the manuscript (package `hcp`)

The verification suite of this repository: the **319 checks** of the
round — T1–T311 and R1–R8 — as pytest tests that assert **values**
(the boolean each delivered check computed, with the sprint's own
tolerance inside it), never a printed line. The computation the tests
assert on is the delivered script itself, moved into
`tests/src/hcp/consolidado.py`; `reproduce_hcp_v1.py` at the
repository root is now a thin runner over the same package, so the
suite, the script and the figures share one copy of the round's code.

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
forty-seven sprints in the delivered order, ~13 minutes); every other
test reads that one result. The sprint headers go to the real stderr
while it runs, so the terminal shows progress instead of sitting silent.

## Layout

```
tests/
├── README.md                     # this file
├── conftest.py                   # one setting: the figures a test run draws
│                                 #   go to a scratch directory (HCP_FIGURES_DIR)
├── src/hcp/
│   ├── __init__.py               # re-exports of the lookups and the run
│   ├── paths.py                  # REPO_ROOT, MAIN_TEX, dir_articulo(),
│   │                             #   dir_figuras(), SALIDA — no computation
│   ├── consolidado.py            # the delivered script, moved: the 47 sprints,
│   │                             #   their tolerances and the 15 figures
│   ├── runner.py                 # NAMES (the delivered order), run_all(),
│   │                             #   results(), print_summary(), main()
│   └── harness.py                # value()/statement()/tokens() — no asserts,
│                                 #   no prints
├── test_retro60.py               # R1 … R8                       (8 tests)
├── test_sprint57.py              # T1 … T18                      (18 tests)
├── test_sprint58.py              # T19 … T29                     (11 tests)
├── test_sprint59.py              # T30 … T37                      (8 tests)
├── …                             # one module per sprint, 47 in total
└── test_sprint131.py             # T310 T311                      (2 tests)
```

## How a T-number stays resolvable

Every check is one test function named after its token, so the id the
manuscript cites exists in four places at once:

| where | form |
|---|---|
| test id | `tests/test_sprint71.py::test_T147` |
| source | `def test_T147():` — greppable, `-k T147` selects it |
| manuscript | `tests T147`, `\testref{T147}` |
| the delivered summary | `T147:OK` (the runner still prints it) |

T266 — the coverage check that every check is cited in the article —
keeps reading both sides: the manuscript (`main.tex`, by name) and the
source that defines the checks, which is now every `*.py` of
`tests/src/hcp/`. The package yields the same 310 tokens the delivered
script's own enumeration yielded (T59 is written as the second half of
one dict literal, which that enumeration has never split off — the
delivered behaviour, kept).

## Counts (read from a run, never typed)

```
uv run pytest tests/ --collect-only -q            → 319 tests collected
uv run pytest tests/ -q                           → 319 passed
uv run pytest tests/ -q -m 'not slow'             → 319 passed
```

319 = 311 T-checks (T1–T311) + 8 R-checks (R1–R8), the number the
abstract of `main.tex` asserts. The suite adds no test of its own: a
320th would make the manuscript's "319 tests" false.

## Rules of the suite

* **Assertions over values, never over stdout.** `assert value("T147"),
  statement("T147")` — the value is what the sprint computed with its
  own tolerance, the statement (the check's enunciado) is the failure
  message. The sprints' printing is buffered, so a failure reports the
  check, not a thousand lines of progress.
* **One canonical run per process.** `sprint83` (T263) audits the 56
  requirements against the checks `RESULTADOS` already holds, so a
  sprint can only run after its predecessors; `hcp.runner.results()`
  runs the forty-seven in the delivered order once and every test reads
  it. Test order is therefore irrelevant.
* **Nothing numeric moved.** The delivered code was moved, not
  rewritten: no tolerance, seed, bound, assertion or printed figure
  changed, and the runner's stdout is byte-identical to the delivered
  script's (measured, `docs/reports/20261215_TST-001_…`).
* **The figures.** A check that draws asserts the size of the file it
  wrote (T280, T287, T289, T299, T301–T305, T310–T311 and the four of
  sprint 105), so a run must write somewhere: `conftest.py` points it at
  a scratch directory, keeping the tree clean. The runner, with the
  variable unset, writes them next to `main.tex` as delivered — the v1
  round's fifteen names, none of which `main.tex` references any more;
  the figures the manuscript uses now are the thirty adopted into
  `images/` (W5a, listed in `docs/figures.md`).
* **Never bend a side.** A check that fails is reported as a failure
  with its statement; no tolerance is loosened, no check skipped, no
  value asserted from a print.

## Markers

| marker | meaning |
|---|---|
| `slow` | takes more than ~10 s; `verify:py` deselects it. No test carries it today, and it cannot help much: the consolidation runs once for the whole session, so `-m 'not slow'` costs the same as the full run and simply reports the same 319 |
