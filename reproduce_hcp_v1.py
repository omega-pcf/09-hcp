#!/usr/bin/env python3
"""The round's reproduction script — the 319 checks, now a thin runner.

What this file is (SCF-001 §7.3's fold into ``tests/``): the delivered
script's computation — its sprints, its tolerances, its fifteen figures
— lives in ``tests/src/hcp/consolidado.py``; this file is the entry
point that still stands at the repository root under the name that
``main.tex``, ``README.md`` and ``docs/figures.md`` quote.  It runs the
forty-seven sprints in the delivered order, prints the delivered
summary and writes the figures next to ``main.tex``, which is what the
delivered script did.

The assertions are the suite's:

    uv run pytest tests/ -q     # 319 tests, one per check
    pnpm run verify:py          # the same, the gate's subset

Usage is unchanged:  python3 reproduce_hcp_v1.py [CW6.tex ART9.tex LT.tex]
(the optional arguments still run the sprint-61 word analysis).
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "src"))

from hcp.runner import main  # noqa: E402  (path set above)

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
