"""pytest configuration for the suite of the manuscript.

One thing lives here, and it is the figures: the delivered checks draw
them as a side effect of passing — the fifteen of the v1 round (T280,
T287, T289, T299, T301-T305, T310-T311 and the four of sprint 105) and,
from round 261217-hcp, the thirty of ``sprint149`` written under
``figuras_v2/`` — because a figure is asserted by the size of the file
it writes.  A test run therefore needs
a place to write, and it must not be the repository root — that is where
``reproduce_hcp_v1.py`` still writes them, and where they were never
part of the tree.  ``HCP_FIGURES_DIR`` points the run at a scratch
directory (``TMPDIR``, pruned after a day); with it unset the runner
falls back to the manuscript's directory, exactly as delivered.

Nothing else: no fixture, no hook, no assertion.  The shared run lives
in ``hcp.runner.results`` (called once per process by the first test),
the assertions in the test modules.
"""
from __future__ import annotations

import os
import tempfile

os.environ.setdefault("HCP_FIGURES_DIR", tempfile.mkdtemp(prefix="hcp-figs-"))
