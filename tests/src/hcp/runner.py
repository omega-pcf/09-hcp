"""The canonical run of the round's checks — shared by both entry points.

The delivered script ran its fifty steps in one fixed order and
printed one summary; that order is ``NAMES`` below, read from the
delivered ``__main__`` block, and it is the only thing this module adds
to it.  The order is not cosmetic: ``sprint83`` (T263) audits the
requirements against the checks that ``RESULTADOS`` already holds, so a
sprint can only run after its predecessors — which is why the suite runs
the whole consolidation once and reads it, instead of calling sprints
individually.

Two ways to run it:

* ``run_all(echo=print)`` — the delivered behaviour, stdout and all:
  this is what ``reproduce_hcp_v1.py`` calls;
* ``results()`` — the same run, once per process, with the sprint
  headers on the real stderr and the sprints' own printing buffered, so
  a pytest run shows progress without a failure report carrying the
  whole log.

Neither returns anything but the values: the summary is printed by
``print_summary``, and no caller here asserts.
"""
from __future__ import annotations

import contextlib
import io
import sys

from hcp import consolidado
from hcp.consolidado import RESULTADOS, palabras61

__all__ = ["NAMES", "SPRINTS", "LOG", "main", "print_summary", "results", "run_all"]

#: The fifty steps of the delivered script, in the order it ran them.
#: ``estaciones`` is the delivered header of the last step: the function
#: is called ``estaciones_N``, so ``SPRINTS`` resolves it through
#: ``_ALIASES`` and the printed line stays the delivered one.
NAMES: tuple[str, ...] = (
    "sprint57", "sprint58", "sprint59", "retro60", "sprint60", "sprint62",
    "sprint63", "sprint63b", "sprint64", "sprint65", "sprint66", "sprint66b",
    "sprint66c", "sprint67", "sprint68", "sprint69", "sprint70", "sprint71",
    "sprint72", "sprint73", "sprint74", "sprint75", "sprint76", "sprint77",
    "sprint78", "sprint80", "sprint81", "sprint82", "sprint83", "sprint84",
    "sprint85", "sprint86", "sprint87", "sprint88", "sprint90", "sprint92",
    "sprint94", "sprint97", "sprint103", "sprint105", "sprint111", "sprint113",
    "sprint115", "sprint124", "sprint128", "sprint130", "sprint131",
    "sprint148", "sprint149", "estaciones",
)

#: Delivered header -> attribute of ``hcp.consolidado`` when they differ.
_ALIASES: dict[str, str] = {"estaciones": "estaciones_N"}

SPRINTS: list[tuple[str, object]] = [
    (name, getattr(consolidado, _ALIASES.get(name, name))) for name in NAMES
]

#: The buffer of the last ``results()`` run, kept for a debugging session.
LOG: io.StringIO | None = None

_RESULTS: dict[str, object] | None = None


def run_all(echo=print) -> dict[str, object]:
    """Run every step in the delivered order; return ``RESULTADOS``."""
    for nombre, fn in SPRINTS:
        echo("\n" + "=" * 20, nombre, "=" * 20)
        RESULTADOS.update(fn())
    return RESULTADOS


def results() -> dict[str, object]:
    """The checks of one canonical run, computed once per process.

    The sprint headers go to the real stderr (a pytest run would
    otherwise sit silent for the whole consolidation) and the sprints'
    own printing is buffered into ``LOG``, so a failing assertion
    reports its statement instead of a thousand lines of progress.
    """
    global _RESULTS, LOG
    if _RESULTS is None:
        LOG = io.StringIO()
        with contextlib.redirect_stdout(LOG):
            run_all(echo=lambda *a: print(*a, file=sys.__stderr__))
        _RESULTS = dict(RESULTADOS)
    return _RESULTS


def print_summary(resultados: dict[str, object] | None = None) -> None:
    """The three summary lines of the delivered script, verbatim."""
    res = RESULTADOS if resultados is None else resultados
    print("\n" + "=" * 20, "RESUMEN", "=" * 20)
    fallas = [k for k, v in res.items() if not v]
    print(" ".join(f"{k}:{'OK' if v else 'FALLA'}" for k, v in res.items()))
    print(f"\n{len(res)} comprobaciones; {len(res) - len(fallas)} OK; fallas: {fallas if fallas else 'ninguna'}")


def main(argv: list[str] | None = None) -> int:
    """Entry point of ``reproduce_hcp_v1.py``: run, summarise, exit 0.

    Exit status is the delivered one — the script reported its fallas on
    stdout and returned 0 — so a document quoting that status stays true.
    """
    args = sys.argv[1:] if argv is None else list(argv)
    run_all()
    print_summary()
    consolidado.indice_por_seccion(RESULTADOS)
    if args:
        print("\n" + "=" * 20, "sprint61: por palabras", "=" * 20)
        palabras61(args)
    return 0
