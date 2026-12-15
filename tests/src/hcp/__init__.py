"""The ``hcp`` package of the suite (import root: ``tests/src``).

It holds the round's own computation, moved out of
``reproduce_hcp_v1.py`` so that the pytest suite and the thin runner at
the repository root share one copy of it:

* ``hcp.consolidado`` — the delivered script's sprints, checks and
  figure drawing, unchanged;
* ``hcp.paths`` — where the manuscript, the figures and
  ``salida_consolidado.txt`` live;
* ``hcp.runner`` — the canonical order of the sprints, the delivered
  summary, and the once-per-process run the suite reads;
* ``hcp.harness`` — the lookups a test uses (no asserts, no prints).

The tests under ``tests/test_*.py`` own the assertions.
"""
from __future__ import annotations

from hcp.harness import statement, tokens, value
from hcp.runner import NAMES, SPRINTS, results, run_all

__all__ = [
    "NAMES",
    "SPRINTS",
    "results",
    "run_all",
    "statement",
    "tokens",
    "value",
]
